#!/usr/bin/env python3
"""Transparent 8760-hour EIR dispatch prototype using synthetic or supplied CSV profiles."""
import argparse, csv, json, math
from pathlib import Path

HOURS = 8760
DEFAULT = {
    "pv_mw": 120, "wind_mw": 100, "other_load_mw": 8,
    "ro_capacity_m3_day": 20000, "ro_kwh_m3": 4.2,
    "water_storage_m3": 50000, "water_initial_fraction": 0.5,
    "water_demand_m3_day": 8000,
    "electrolyser_mw": 100, "electrolyser_kwh_kg": 52,
    "h2_storage_kg": 100000, "h2_initial_fraction": 0.5,
    "h2_demand_kg_day": 1000,
    "bess_mw": 20, "bess_mwh": 80, "bess_initial_fraction": 0.5,
    "bess_round_trip_efficiency": 0.85, "grid_import_limit_mw": 30
}


def synthetic_profiles():
    rows = []
    for h in range(HOURS):
        day = h / 24
        hour = h % 24
        seasonal = 0.72 + 0.22 * math.sin(2 * math.pi * (day - 80) / 365)
        daylight = max(0.0, math.sin(math.pi * (hour - 6) / 12))
        pv = min(1.0, max(0.0, seasonal * daylight))
        wind = min(1.0, max(0.05, 0.42 + 0.18 * math.sin(2 * math.pi * day / 9)
                            + 0.12 * math.sin(2 * math.pi * h / 31)))
        water_factor = 1.0 + 0.15 * math.sin(2 * math.pi * (hour - 14) / 24)
        h2_factor = 1.0
        rows.append({"hour": h, "pv_cf": pv, "wind_cf": wind,
                     "water_demand_m3": DEFAULT["water_demand_m3_day"] / 24 * water_factor,
                     "h2_demand_kg": DEFAULT["h2_demand_kg_day"] / 24 * h2_factor,
                     "other_load_mw": DEFAULT["other_load_mw"], "grid_available": 1})
    return rows


def load_profiles(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != HOURS:
        raise ValueError(f"Expected {HOURS} hourly rows, received {len(rows)}")
    parsed = []
    required = {"pv_cf", "wind_cf", "water_demand_m3", "h2_demand_kg", "other_load_mw", "grid_available"}
    for i, row in enumerate(rows):
        if not required.issubset(row):
            raise ValueError(f"Missing columns: {sorted(required - set(row))}")
        item = {k: float(row[k]) for k in required}
        if not (0 <= item["pv_cf"] <= 1 and 0 <= item["wind_cf"] <= 1):
            raise ValueError(f"Capacity factor outside [0,1] at row {i}")
        parsed.append(item)
    return parsed


def simulate(config=None, profiles=None, islanded=False):
    c = {**DEFAULT, **(config or {})}
    p = profiles if profiles is not None else synthetic_profiles()
    if len(p) != HOURS:
        raise ValueError(f"Expected {HOURS} hours, got {len(p)}")
    soc = c["bess_mwh"] * c["bess_initial_fraction"]
    water = c["water_storage_m3"] * c["water_initial_fraction"]
    h2 = c["h2_storage_kg"] * c["h2_initial_fraction"]
    eta_rt = c["bess_round_trip_efficiency"]
    eta_c = math.sqrt(eta_rt)
    eta_d = math.sqrt(eta_rt)
    totals = {k: 0.0 for k in ["renewable_mwh", "grid_import_mwh", "curtailed_mwh",
              "unserved_electric_mwh", "water_produced_m3", "water_demand_m3",
              "water_unserved_m3", "h2_produced_kg", "h2_demand_kg", "h2_unserved_kg",
              "electrolyser_mwh", "ro_mwh", "bess_charge_mwh", "bess_discharge_mwh"]}
    soc_min = soc
    electrolyser_hours = 0
    for row in p:
        renewable = c["pv_mw"] * row["pv_cf"] + c["wind_mw"] * row["wind_cf"]
        base_load = max(0, row["other_load_mw"])
        water_need = max(0, row["water_demand_m3"])
        h2_need = max(0, row["h2_demand_kg"])
        water_gap = max(0, c["water_storage_m3"] - water)
        water_target = min(water_gap, max(0, water_need + c["water_storage_m3"] * 0.01))
        ro_power = min(c["ro_capacity_m3_day"] / 24 * c["ro_kwh_m3"] / 1000,
                       water_target * c["ro_kwh_m3"] / 1000)
        # Renewable supply is allocated to critical/base loads and RO first.
        demand_fixed = base_load + ro_power
        available = renewable
        grid_ok = bool(row.get("grid_available", 1)) and not islanded
        grid = 0.0
        if available < demand_fixed and grid_ok:
            grid = min(c["grid_import_limit_mw"], demand_fixed - available)
        supply = available + grid
        deficit = max(0.0, demand_fixed - supply)
        if deficit:
            discharge = min(c["bess_mw"], soc * eta_d, deficit)
            soc -= discharge / eta_d
            totals["bess_discharge_mwh"] += discharge
            supply += discharge
            deficit = max(0.0, demand_fixed - supply)
        unserved = deficit
        # Run flexible electrolyser only from remaining power; do not use grid to force it.
        surplus = max(0.0, supply - demand_fixed)
        el_power = min(c["electrolyser_mw"], surplus)
        h2_prod = el_power * 1000 / c["electrolyser_kwh_kg"]
        h2_room = max(0.0, c["h2_storage_kg"] - h2)
        h2_prod = min(h2_prod, h2_room + h2_need)
        el_power = h2_prod * c["electrolyser_kwh_kg"] / 1000
        surplus -= el_power
        # Charge BESS with remaining surplus.
        charge = min(c["bess_mw"], max(0.0, (c["bess_mwh"] - soc) / eta_c), surplus)
        soc += charge * eta_c
        totals["bess_charge_mwh"] += charge
        surplus -= charge
        # RO output/inventory accounting; production serves current demand and storage.
        water_prod = ro_power * 1000 / c["ro_kwh_m3"]
        water += water_prod
        water_served = min(water, water_need)
        water -= water_served
        h2 += h2_prod
        h2_served = min(h2, h2_need)
        h2 -= h2_served
        totals["renewable_mwh"] += renewable
        totals["grid_import_mwh"] += grid
        totals["curtailed_mwh"] += surplus
        totals["unserved_electric_mwh"] += unserved
        totals["water_produced_m3"] += water_prod
        totals["water_demand_m3"] += water_need
        totals["water_unserved_m3"] += water_need - water_served
        totals["h2_produced_kg"] += h2_prod
        totals["h2_demand_kg"] += h2_need
        totals["h2_unserved_kg"] += h2_need - h2_served
        totals["electrolyser_mwh"] += el_power
        totals["ro_mwh"] += ro_power
        totals["bess_charge_mwh"] += 0 # charge already accounted above
        soc_min = min(soc_min, soc)
        if el_power > 0.01:
            electrolyser_hours += 1
    totals["bess_soc_min_mwh"] = soc_min
    totals["bess_soc_final_mwh"] = soc
    totals["water_storage_final_m3"] = water
    totals["h2_storage_final_kg"] = h2
    totals["electrolyser_operating_hours"] = electrolyser_hours
    totals["electrolyser_utilisation"] = totals["electrolyser_mwh"] / (c["electrolyser_mw"] * HOURS)
    totals["simulation_hours"] = len(p)
    totals["profile_type"] = "synthetic" if profiles is None else "user_csv"
    totals["islanded"] = islanded
    totals["warning"] = "First-order heuristic. Not an optimized or validated engineering simulation."
    return totals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profiles", help="CSV with 8760 hourly rows")
    parser.add_argument("--islanded", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args()
    result = simulate(profiles=load_profiles(args.profiles) if args.profiles else None,
                      islanded=args.islanded)
    output = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(output + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
