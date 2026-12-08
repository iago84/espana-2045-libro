#!/usr/bin/env python3
"""Reproducible arithmetic audit of the ESPAÑA 2045 investment baseline.

This tool validates arithmetic and funding allocations only. It does not
estimate project feasibility, cash flows, returns, inflation, or debt effects.
"""
from __future__ import annotations

import json
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "technical/finance/baseline.json"


def load_model(path: Path = MODEL_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def calculate(model: dict) -> dict:
    start = int(model["period"]["start_year"])
    end = int(model["period"]["end_year"])
    years = end - start + 1
    axes = model["axes"]
    total = sum(Decimal(str(axis["investment_total_m_eur"])) for axis in axes)
    annual_average = total / Decimal(years)

    funding_by_source: dict[str, Decimal] = defaultdict(Decimal)
    allocated = Decimal("0")
    unallocated_reserve = Decimal("0")
    share_errors: list[str] = []
    reserve_amount = Decimal("0")

    for axis in axes:
        amount = Decimal(str(axis["investment_total_m_eur"]))
        funding = axis.get("funding", [])
        if axis.get("id") == "contingency_reserve":
            reserve_amount += amount
        if not funding:
            unallocated_reserve += amount
            continue
        share_total = sum(Decimal(str(item["share_pct"])) for item in funding)
        if share_total != Decimal("100"):
            share_errors.append(
                f'{axis["id"]}: funding shares sum to {share_total}%, not 100%'
            )
        for item in funding:
            allocation = amount * Decimal(str(item["share_pct"])) / Decimal("100")
            funding_by_source[item["source"]] += allocation
            allocated += allocation

    gdp = Decimal(str(model["reference_gdp"]["value_million_eur"]))
    annual_gdp_share = annual_average / gdp * Decimal("100")
    reserve_share = reserve_amount / total * Decimal("100") if total else Decimal("0")

    return {
        "period_years": years,
        "investment_total_m_eur": total,
        "annual_average_m_eur": annual_average,
        "funding_allocated_m_eur": allocated,
        "funding_unallocated_m_eur": unallocated_reserve,
        "funding_by_source_m_eur": dict(funding_by_source),
        "reserve_share_pct": reserve_share,
        "annual_average_as_pct_of_reference_gdp": annual_gdp_share,
        "funding_share_errors": share_errors,
    }


def validate(model: dict, result: dict) -> list[str]:
    errors: list[str] = []
    expected_total = Decimal("380000")
    if result["period_years"] != 20:
        errors.append("Expected a 20-year inclusive period (2026–2045)")
    if result["investment_total_m_eur"] != expected_total:
        errors.append("Axis totals do not add to the stated 380,000 M€")
    if result["annual_average_m_eur"] != Decimal("19000"):
        errors.append("Annual average does not equal 19,000 M€/year")
    errors.extend(result["funding_share_errors"])
    if result["funding_allocated_m_eur"] + result["funding_unallocated_m_eur"] != result["investment_total_m_eur"]:
        errors.append("Allocated plus unallocated funding does not reconcile to total investment")
    return errors


def main() -> int:
    model = load_model()
    result = calculate(model)
    errors = validate(model, result)

    print("ESPAÑA 2045 — FINANCIAL BASELINE ARITHMETIC")
    print(f'Period: {result["period_years"]} years')
    print(f'Total investment: {result["investment_total_m_eur"]:,.2f} M€')
    print(f'Annual average: {result["annual_average_m_eur"]:,.2f} M€/year')
    print(f'Allocated funding: {result["funding_allocated_m_eur"]:,.2f} M€')
    print(f'Unallocated reserve: {result["funding_unallocated_m_eur"]:,.2f} M€')
    print(f'Reserve share: {result["reserve_share_pct"]:.2f}%')
    print(
        "Annual average / 2025 reference GDP: "
        f'{result["annual_average_as_pct_of_reference_gdp"]:.3f}%'
    )
    print("Funding by source:")
    for source, amount in sorted(result["funding_by_source_m_eur"].items()):
        print(f"  - {source}: {amount:,.2f} M€")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("VALIDATION OK — arithmetic only")
    print("WARNING: ROI, project feasibility, cash flows, inflation and debt impact remain unverified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
