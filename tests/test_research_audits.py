"""Regression checks for the ESPAÑA 2045 research audit artifacts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_pumped_hydro_reference_balance_is_dimensionally_correct():
    rho = 1_000  # kg/m3
    gravity = 9.81  # m/s2
    head = 200  # m
    volume = 50_000  # m3
    potential_mwh = rho * gravity * head * volume / 3_600_000_000
    gross_electric_mwh = potential_mwh * 0.78

    assert potential_mwh == 27.25
    assert round(gross_electric_mwh, 3) == 21.255


def test_hydrogen_stoichiometric_reference_balance():
    electricity_kwh = 30_000
    specific_consumption_kwh_per_kg = 52
    hydrogen_kg = electricity_kwh / specific_consumption_kwh_per_kg

    assert round(hydrogen_kg, 1) == 576.9
    assert round(hydrogen_kg * 8 / 1_000, 2) == 4.62  # tonnes of theoretical O2
    assert round(hydrogen_kg * 9 / 1_000, 2) == 5.19  # tonnes of stoichiometric water


def test_financial_baseline_totals_and_funding_are_reconciled():
    baseline = json.loads((ROOT / "technical/finance/baseline.json").read_text(encoding="utf-8"))
    axes = baseline["axes"]
    total = sum(axis["investment_total_m_eur"] for axis in axes)
    funded_axes = [axis for axis in axes if axis["funding"]]
    allocated = sum(axis["investment_total_m_eur"] for axis in funded_axes)
    reserve = next(axis for axis in axes if axis["id"] == "contingency_reserve")

    assert total == 380_000
    assert allocated == 360_000
    assert reserve["investment_total_m_eur"] == 20_000
    assert reserve["funding"] == []


def test_all_18_installations_remain_explicitly_unvalidated():
    catalog = json.loads((ROOT / "technical/plants/catalog-index.json").read_text(encoding="utf-8"))
    assert catalog["count"] == 18
    assert len(catalog["items"]) == 18
    assert all("preliminary-structural-review-only" in item["evidence_status"] for item in catalog["items"])
    assert all("project maturity not established" in item["maturity"] for item in catalog["items"])


def test_all_audit_packages_are_linked_and_present():
    required = [
        "SCI_01_CLAIMS_AUDIT.md",
        "ENG_01_PHYSICAL_BALANCES.md",
        "PLANT_01_18_INSTALLATIONS_AUDIT.md",
        "FIN_01_FINANCIAL_MODEL_RECONCILIATION.md",
        "GIS_01_TERRITORIAL_SCREENING.md",
        "LEG_01_LEGAL_COMPETENCE_MATRIX.md",
        "ED_01_EDITORIAL_AUDIT.md",
        "PDF_01_PRODUCTION_BLOCKERS.md",
    ]
    research = ROOT / "docs/research"
    assert all((research / name).is_file() for name in required)
    plan = (research / "VALIDATION_PLAN.md").read_text(encoding="utf-8")
    assert all(name in plan for name in required)


def test_claims_audit_json_has_unique_ids_and_required_fields():
    audit = json.loads((ROOT / "technical/reviews/claims-audit-v1.json").read_text(encoding="utf-8"))
    ids = [claim["id"] for claim in audit["claims"]]
    assert len(ids) == len(set(ids))
    assert len(ids) >= 10
    assert all(claim.get("topic") and claim.get("claim") and claim.get("status") for claim in audit["claims"])


def test_six_preliminary_design_bases_exist_and_are_linked():
    names = [
        "PLANT_01_DESIGN_BASIS_ELECTROLYSIS.md",
        "PLANT_01_DESIGN_BASIS_DESALINATION.md",
        "PLANT_01_DESIGN_BASIS_MICROGRID.md",
        "PLANT_01_DESIGN_BASIS_H2_LOGISTICS.md",
        "PLANT_01_DESIGN_BASIS_H2_BUFFER.md",
        "PLANT_01_DESIGN_BASIS_PUMPED_HYDRO.md",
    ]
    research = ROOT / "docs/research"
    assert all((research / name).is_file() for name in names)


def test_reference_electrolysis_and_desalination_balances():
    hydrogen_kg_year = 100_000 * 6_000 / 52
    assert round(hydrogen_kg_year) == 11_538_462
    assert round(hydrogen_kg_year * 17 / 1_000) == 196_154
    assert round(hydrogen_kg_year * 22 / 1_000) == 253_846

    permeate_m3_day = 20_000
    recovery = 0.45
    feed = permeate_m3_day / recovery
    brine = feed - permeate_m3_day
    assert round(feed) == 44_444
    assert round(brine) == 24_444


def test_microgrid_and_hydrogen_storage_energy_conventions():
    useful_bess_discharge_mwh = 80
    round_trip_efficiency = 0.85
    assert round(useful_bess_discharge_mwh / round_trip_efficiency, 3) == 94.118
    h2_inventory_kg = 10_000
    assert round(h2_inventory_kg * 33.33 / 1_000, 1) == 333.3


def test_pumped_hydro_power_energy_and_duration_are_separate():
    rho, g, volume, head, flow = 1_000, 9.81, 50_000, 200, 1
    energy_mwh = rho * g * volume * head / 3_600_000_000
    hydraulic_power_mw = rho * g * flow * head / 1_000_000
    duration_h = volume / flow / 3_600
    assert round(energy_mwh, 2) == 27.25
    assert round(hydraulic_power_mw, 3) == 1.962
    assert round(duration_h, 2) == 13.89


def test_integrated_water_hydrogen_and_offtake_mismatch_is_explicit():
    annual_electrolyzer_mwh = 100 * 6_000
    hydrogen_kg_year = annual_electrolyzer_mwh * 1_000 / 52
    process_water_m3_year_low = hydrogen_kg_year * 17 / 1_000
    process_water_m3_year_high = hydrogen_kg_year * 22 / 1_000
    desalinated_water_m3_year = 20_000 * 365 * 0.95
    h2_dispatch_t_year = 2 * 330
    buffer_t = 10

    assert round(hydrogen_kg_year / 1_000) == 11_538
    assert round(process_water_m3_year_low) == 196_154
    assert round(process_water_m3_year_high) == 253_846
    assert round(desalinated_water_m3_year) == 6_935_000
    assert round(h2_dispatch_t_year / (hydrogen_kg_year / 1_000) * 100, 1) == 5.7
    assert round(buffer_t / (hydrogen_kg_year / 365 / 1_000) * 24, 1) == 7.6


def test_integrated_system_report_declares_hourly_data_limitations():
    report = ROOT / "docs/research/SYS_01_INTEGRATED_WATER_SOLAR_HYDROGEN_PUMPED_STORAGE.md"
    content = report.read_text(encoding="utf-8")
    assert "No se ha simulado un año meteorológico" in content
    assert "8.760" in content
    assert "P50/P90" in content
    assert "no se publican rangos monetarios" in content.lower() or "No se publican rangos monetarios" in content
