import math
import pytest

from scripts.eir_hourly_simulator import DEFAULT, simulate, validate_profiles


def profile(**overrides):
    row = {
        "pv_cf": 0.0, "wind_cf": 0.0, "water_demand_m3": 0.0,
        "h2_demand_kg": 0.0, "other_load_mw": 0.0, "grid_available": 0.0,
    }
    row.update(overrides)
    return [row]


def config(**overrides):
    values = {
        "pv_mw": 0.0, "wind_mw": 0.0, "other_load_mw": 0.0,
        "ro_capacity_m3_day": 24.0, "ro_kwh_m3": 1000.0,
        "water_storage_m3": 100.0, "water_initial_fraction": 0.0,
        "water_target_fraction": 0.0, "electrolyser_mw": 0.0,
        "electrolyser_kwh_kg": 1000.0, "h2_storage_kg": 100.0,
        "h2_initial_fraction": 0.0, "bess_mw": 0.0, "bess_mwh": 1.0,
        "bess_initial_fraction": 0.0, "bess_min_soc_fraction": 0.0,
        "bess_charge_efficiency": 1.0, "bess_discharge_efficiency": 1.0,
        "grid_import_limit_mw": 0.0,
    }
    values.update(overrides)
    return values


def test_ro_production_is_zero_when_energy_is_unavailable():
    result = simulate(config=config(), profiles=profile(water_demand_m3=10))
    assert result["water_produced_m3"] == 0
    assert result["water_unserved_m3"] == 10


def test_ro_production_is_limited_by_power_and_capacity():
    result = simulate(
        config=config(pv_mw=2, ro_capacity_m3_day=240),
        profiles=profile(pv_cf=1, water_demand_m3=10),
    )
    assert result["water_produced_m3"] == pytest.approx(2)
    assert result["water_served_m3"] == pytest.approx(2)
    assert result["water_storage_final_m3"] == pytest.approx(0)


def test_water_inventory_never_exceeds_capacity():
    result = simulate(
        config=config(pv_mw=10, ro_capacity_m3_day=24,
                      water_storage_m3=5, water_target_fraction=1),
        profiles=profile(pv_cf=1),
    )
    assert result["water_storage_final_m3"] <= 5
    assert result["water_produced_m3"] <= 5


def test_hydrogen_production_requires_renewable_surplus():
    result = simulate(
        config=config(electrolyser_mw=10, h2_storage_kg=100),
        profiles=profile(h2_demand_kg=5),
    )
    assert result["h2_produced_kg"] == 0
    assert result["h2_unserved_kg"] == 5


def test_hydrogen_production_is_bounded_by_electrolyser_power():
    result = simulate(
        config=config(pv_mw=2, electrolyser_mw=1, h2_storage_kg=100),
        profiles=profile(pv_cf=1, h2_demand_kg=0),
    )
    assert result["h2_produced_kg"] == pytest.approx(1)
    assert result["electrolyser_mwh"] == pytest.approx(1)


def test_grid_outage_and_empty_battery_create_unserved_electricity():
    result = simulate(
        config=config(other_load_mw=3),
        profiles=profile(other_load_mw=3, grid_available=0),
    )
    assert result["unserved_electric_mwh"] == pytest.approx(3)


def test_battery_discharge_respects_efficiency_and_soc():
    result = simulate(
        config=config(other_load_mw=0, bess_mw=2, bess_mwh=4,
                      bess_initial_fraction=0.75,
                      bess_discharge_efficiency=0.8),
        profiles=profile(other_load_mw=2),
    )
    assert result["bess_discharge_mwh"] == pytest.approx(2)
    assert result["bess_soc_final_mwh"] == pytest.approx(0.5)
    assert result["unserved_electric_mwh"] == pytest.approx(0)


def test_profile_validation_rejects_nan_and_invalid_capacity_factor():
    with pytest.raises(ValueError):
        validate_profiles(profile(pv_cf=float("nan")), expected_hours=1)
    with pytest.raises(ValueError):
        validate_profiles(profile(wind_cf=1.2), expected_hours=1)


def test_profile_validation_rejects_negative_demands():
    with pytest.raises(ValueError):
        validate_profiles(profile(water_demand_m3=-1), expected_hours=1)


def test_existing_hydrogen_inventory_serves_demand_before_electrolysis():
    result = simulate(
        config=config(h2_storage_kg=100, h2_initial_fraction=0.5,
                      pv_mw=10, electrolyser_mw=10),
        profiles=profile(pv_cf=1, h2_demand_kg=10),
    )
    assert result["h2_produced_kg"] == 0
    assert result["h2_delivered_kg"] == 10
    assert result["h2_storage_final_kg"] == 40
