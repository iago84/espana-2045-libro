#!/usr/bin/env python3
"""Reproducible EIR portfolio screening arithmetic; not a bankable cost model."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "technical" / "finance" / "eir_portfolio_scenarios.json"


def load_model():
    return json.loads(MODEL.read_text(encoding="utf-8"))


def package_cost(model):
    p = model["reference_package"]["capex_eur"]
    low = sum(v["low"] for v in p.values())
    high = sum(v["high"] for v in p.values())
    return low, high


def scenario(model, allocation_percent):
    total = model["program_envelope_eur"] * allocation_percent / 100
    low, high = package_cost(model)
    count_min = int(total // high)
    count_max = int(total // low)
    units = model["reference_package"]["units"]
    h2_per_package_t = (
        units["electrolyser_mw"] * 1000
        * model["production_assumptions"]["electrolyser_hours_per_year"]
        / model["production_assumptions"]["specific_electricity_kwh_per_kg_h2"]
        / 1000
    )
    return {
        "allocation_percent": allocation_percent,
        "budget_eur": total,
        "package_cost_low_eur": low,
        "package_cost_high_eur": high,
        "package_count_min": count_min,
        "package_count_max": count_max,
        "electrolysis_gw_min": count_min * units["electrolyser_mw"] / 1000,
        "electrolysis_gw_max": count_max * units["electrolyser_mw"] / 1000,
        "theoretical_h2_kt_year_min": count_min * h2_per_package_t / 1000,
        "theoretical_h2_kt_year_max": count_max * h2_per_package_t / 1000,
        "renewables_and_grid_included": False,
    }


def main():
    model = load_model()
    print(json.dumps({
        "warning": model["warning"],
        "scenarios": [scenario(model, x["allocation_percent"])
                      for x in model["allocation_scenarios"]],
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
