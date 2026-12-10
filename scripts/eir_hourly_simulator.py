#!/usr/bin/env python3
"""Deterministic hourly EIR dispatch model (screening level, not design software)."""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Iterable

HOURS = 8760
DEFAULT = {
    "pv_mw": 120.0, "wind_mw": 100.0, "other_load_mw": 8.0,
    "ro_capacity_m3_day": 20000.0, "ro_kwh_m3": 4.2,
    "water_storage_m3": 50000.0, "water_initial_fraction": 0.5,
    "water_demand_m3_day": 8000.0, "water_target_fraction": 0.5,
    "electrolyser_mw": 100.0, "electrolyser_kwh_kg": 52.0,
    "h2_storage_kg": 100000.0, "h2_initial_fraction": 0.5,
    "h2_demand_kg_day": 1000.0,
    "bess_mw": 20.0, "bess_mwh": 80.0, "bess_initial_fraction": 0.5,
    "bess_charge_efficiency": math.sqrt(0.85),
    "bess_discharge_efficiency": math.sqrt(0.85),
    "bess_min_soc_fraction": 0.0, "grid_import_limit_mw": 30.0,
}


def _validate_config(c: dict) -> None:
    positive = ("ro_capacity_m3_day", "ro_kwh_m3", "water_storage_m3",
                "electrolyser_kwh_kg", "h2_storage_kg", "bess_mwh")
    for key in positive:
        if float(c[key]) <= 0:
            raise ValueError(f"{key} must be > 0")
    for key in ("water_initial_fraction", "h2_initial_fraction",
                "bess_initial_fraction", "bess_min_soc_fraction",
                "water_target_fraction"):
        if not 0 <= float(c[key]) <= 1:
            raise ValueError(f"{key} must be within [0, 1]")
    for key in ("bess_charge_efficiency", "bess_discharge_efficiency"):
        if not 0 < float(c[key]) <= 1:
            raise ValueError(f"{key} must be within (0, 1]")
    if c["bess_min_soc_fraction"] > c["bess_initial_fraction"]:
        raise ValueError("Initial BESS SOC cannot be below minimum SOC")
    if min(float(c["pv_mw"]), float(c["wind_mw"]), float(c["electrolyser_mw"]),
           float(c["bess_mw"]), float(c["grid_import_limit_mw"]),
           float(c["other_load_mw"])) < 0:
        raise ValueError("Power limits and fixed load cannot be negative")


def synthetic_profiles(hours: int = HOURS) -> list[dict]:
    rows = []
    for h in range(hours):
        day, hour = h / 24, h % 24
        seasonal = 0.72 + 0.22 * math.sin(2 * math.pi * (day - 80) / 365)
        daylight = max(0.0, math.sin(math.pi * (hour - 6) / 12))
        pv = min(1.0, max(0.0, seasonal * daylight))
        wind = min(1.0, max(0.05, 0.42 + 0.18 * math.sin(2 * math.pi * day / 9)
                            + 0.12 * math.sin(2 * math.pi * h / 31)))
        rows.append({
            "hour": h, "pv_cf": pv, "wind_cf": wind,
            "water_demand_m3": DEFAULT["water_demand_m3_day"] / 24,
            "h2_demand_kg": DEFAULT["h2_demand_kg_day"] / 24,
            "other_load_mw": DEFAULT["other_load_mw"], "grid_available": 1,
        })
    return rows


def validate_profiles(rows: Iterable[dict], expected_hours: int | None = HOURS) -> list[dict]:
    rows = list(rows)
    if expected_hours is not None and len(rows) != expected_hours:
        raise ValueError(f"Expected {expected_hours} hourly rows, received {len(rows)}")
    required = {"pv_cf", "wind_cf", "water_demand_m3", "h2_demand_kg",
                "other_load_mw", "grid_available"}
    parsed = []
    for i, row in enumerate(rows):
        missing = required - set(row)
        if missing:
            raise ValueError(f"Missing columns at row {i}: {sorted(missing)}")
        item = {}
        for key in required:
            try:
                value = float(row[key])
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid numeric value for {key} at row {i}") from exc
            if not math.isfinite(value):
                raise ValueError(f"Non-finite value for {key} at row {i}")
            item[key] = value
        for key in ("pv_cf", "wind_cf", "grid_available"):
            if not 0 <= item[key] <= 1:
                raise ValueError(f"{key} outside [0,1] at row {i}")
        for key in ("water_demand_m3", "h2_demand_kg", "other_load_mw"):
            if item[key] < 0:
                raise ValueError(f"{key} cannot be negative at row {i}")
        parsed.append(item)
    return parsed


def load_profiles(path: str | Path, expected_hours: int = HOURS) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as handle:
        return validate_profiles(csv.DictReader(handle), expected_hours)


def simulate(config: dict | None = None, profiles: Iterable[dict] | None = None,
             islanded: bool = False) -> dict:
    c = {**DEFAULT, **(config or {})}
    _validate_config(c)
    p = validate_profiles(profiles if profiles is not None else synthetic_profiles(),
                          expected_hours=None if profiles is not None else HOURS)
    eta_c, eta_d = c["bess_charge_efficiency"], c["bess_discharge_efficiency"]
    soc = c["bess_mwh"] * c["bess_initial_fraction"]
    soc_min_allowed = c["bess_mwh"] * c["bess_min_soc_fraction"]
    water = c["water_storage_m3"] * c["water_initial_fraction"]
    h2 = c["h2_storage_kg"] * c["h2_initial_fraction"]
    water_max, h2_max = c["water_storage_m3"], c["h2_storage_kg"]
    totals = {k: 0.0 for k in (
        "renewable_mwh", "grid_import_mwh", "curtailed_mwh", "unserved_electric_mwh",
        "electric_load_mwh", "water_produced_m3", "water_demand_m3", "water_served_m3",
        "water_unserved_m3", "h2_produced_kg", "h2_demand_kg", "h2_delivered_kg",
        "h2_unserved_kg", "electrolyser_mwh", "ro_mwh", "bess_charge_mwh",
        "bess_discharge_mwh",
    )}
    traces = []
    el_hours = 0
    for hour, row in enumerate(p):
        renewable = c["pv_mw"] * row["pv_cf"] + c["wind_mw"] * row["wind_cf"]
        base = row["other_load_mw"]
        water_need, h2_need = row["water_demand_m3"], row["h2_demand_kg"]

        # First consume existing inventories; desalination/electrolysis replenish only
        # deficits and configured reserve, subject to physical/electrical availability.
        water_from_stock = min(water, water_need)
        water_after_stock = water - water_from_stock
        water_replenishment = max(0.0, water_need - water_from_stock)
        water_reserve = max(0.0, water_max * c["water_target_fraction"] - water_after_stock)
        water_to_make = min(water_max - water_after_stock,
                            water_replenishment + water_reserve)
        ro_requested = min(c["ro_capacity_m3_day"] / 24,
                           water_to_make) * c["ro_kwh_m3"] / 1000

        grid_ok = bool(row["grid_available"]) and not islanded
        grid = min(c["grid_import_limit_mw"], max(0.0, base + ro_requested - renewable)) if grid_ok else 0.0
        available = renewable + grid
        fixed_requested = base + ro_requested
        deficit = max(0.0, fixed_requested - available)
        discharge = 0.0
        if deficit:
            deliverable_soc = max(0.0, soc - soc_min_allowed) * eta_d
            discharge = min(c["bess_mw"], deliverable_soc, deficit)
            soc -= discharge / eta_d
            available += discharge
            deficit = max(0.0, fixed_requested - available)
        fixed_served = fixed_requested - deficit
        base_served = min(base, fixed_served)
        ro_served_mw = min(ro_requested, max(0.0, fixed_served - base_served))
        ro_water = min(ro_served_mw * 1000 / c["ro_kwh_m3"],
                       c["ro_capacity_m3_day"] / 24, water_max - water_after_stock)
        water += ro_water
        water_served = water_from_stock + min(water_need - water_from_stock, max(0.0, water + ro_water - water_after_stock))
        # Inventory equation: add production, then serve remaining demand.
        water = min(water_max, water_after_stock + ro_water)
        water_extra_served = min(water, water_need - water_from_stock)
        water -= water_extra_served
        water_served = water_from_stock + water_extra_served

        # Electrolysis is a flexible renewable-surplus load; grid import is not
        # silently used to force hydrogen production in this screening dispatch.
        surplus = max(0.0, renewable - base - ro_served_mw)
        h2_from_stock = min(h2, h2_need)
        h2_after_stock = h2 - h2_from_stock
        h2_replenishment = max(0.0, h2_need - h2_from_stock)
        h2_space = max(0.0, h2_max - h2_after_stock)
        h2_make = min(h2_space, h2_replenishment,
                      c["electrolyser_mw"] * 1000 / c["electrolyser_kwh_kg"],
                      surplus * 1000 / c["electrolyser_kwh_kg"])
        el_mw = h2_make * c["electrolyser_kwh_kg"] / 1000
        h2 = h2_after_stock + h2_make
        h2_delivered = h2_from_stock + min(h2_replenishment, h2_make)
        h2 -= min(h2_replenishment, h2_make)

        # Charge only from renewable surplus after fixed loads and electrolysis.
        remaining_renewable = max(0.0, renewable - base - ro_served_mw - el_mw)
        charge = min(c["bess_mw"], max(0.0, (c["bess_mwh"] - soc) / eta_c),
                     remaining_renewable)
        soc += charge * eta_c
        # Grid energy serves fixed loads only. Remaining renewable is curtailed
        # after optional electrolysis and BESS charging.
        curtailed = max(0.0, renewable - base - ro_served_mw - el_mw - charge)
        unserved_electric = deficit
        electric_load = base_served + ro_served_mw + el_mw + charge
        totals["renewable_mwh"] += renewable
        totals["grid_import_mwh"] += grid
        totals["curtailed_mwh"] += curtailed
        totals["unserved_electric_mwh"] += unserved_electric
        totals["electric_load_mwh"] += electric_load
        totals["water_produced_m3"] += ro_water
        totals["water_demand_m3"] += water_need
        totals["water_served_m3"] += water_served
        totals["water_unserved_m3"] += water_need - water_served
        totals["h2_produced_kg"] += h2_make
        totals["h2_demand_kg"] += h2_need
        totals["h2_delivered_kg"] += h2_delivered
        totals["h2_unserved_kg"] += h2_need - h2_delivered
        totals["electrolyser_mwh"] += el_mw
        totals["ro_mwh"] += ro_served_mw
        totals["bess_charge_mwh"] += charge
        totals["bess_discharge_mwh"] += discharge
        if el_mw > 1e-9:
            el_hours += 1
        if not (0 - 1e-8 <= soc <= c["bess_mwh"] + 1e-8):
            raise AssertionError("BESS SOC invariant violated")
        if not (0 - 1e-8 <= water <= water_max + 1e-8):
            raise AssertionError("Water inventory invariant violated")
        if not (0 - 1e-8 <= h2 <= h2_max + 1e-8):
            raise AssertionError("Hydrogen inventory invariant violated")
        traces.append({
            "hour": hour, "renewable_mw": renewable, "grid_import_mw": grid,
            "base_load_mw": base_served, "ro_mw": ro_served_mw,
            "electrolyser_mw": el_mw, "bess_charge_mw": charge,
            "bess_discharge_mw": discharge, "curtailed_mw": curtailed,
            "unserved_electric_mw": unserved_electric, "bess_soc_mwh": soc,
            "water_produced_m3": ro_water, "water_inventory_m3": water,
            "h2_produced_kg": h2_make, "h2_inventory_kg": h2,
        })

    result = dict(totals)
    result.update({
        "simulation_hours": len(p), "profile_type": "synthetic" if profiles is None else "user",
        "islanded": islanded, "bess_soc_min_mwh": min(t["bess_soc_mwh"] for t in traces),
        "bess_soc_final_mwh": soc, "water_storage_final_m3": water,
        "h2_storage_final_kg": h2, "electrolyser_operating_hours": el_hours,
        "electrolyser_utilisation": (totals["electrolyser_mwh"] /
            (c["electrolyser_mw"] * len(p)) if c["electrolyser_mw"] else 0.0),
        "water_service_rate": (totals["water_served_m3"] / totals["water_demand_m3"]
            if totals["water_demand_m3"] else 1.0),
        "h2_service_rate": (totals["h2_delivered_kg"] / totals["h2_demand_kg"]
            if totals["h2_demand_kg"] else 1.0),
        "warning": "Screening-level deterministic heuristic; not optimized or certified engineering design.",
        "trace": traces,
    })
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", help="CSV with hourly EIR profile columns")
    parser.add_argument("--islanded", action="store_true")
    parser.add_argument("--output", help="Output JSON path")
    parser.add_argument("--no-trace", action="store_true", help="Omit hourly trace from JSON")
    args = parser.parse_args()
    profiles = load_profiles(args.profiles) if args.profiles else None
    result = simulate(profiles=profiles, islanded=args.islanded)
    if args.no_trace:
        result.pop("trace", None)
    output = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(output + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
