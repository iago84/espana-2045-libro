import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from eir_hydraulic_screen import calculate
from eir_structural_screen import tank_result
from eir_hourly_simulator import simulate, synthetic_profiles


class EIRFeedTests(unittest.TestCase):
    def test_hydraulic_mass_balance_and_n1(self):
        case = {
            "product_m3_day": 20000, "recovery_fraction": 0.45,
            "intake_branches": 4, "branch_diameter_m": 0.5,
            "branch_length_m": 500, "darcy_friction_factor": 0.02,
            "minor_loss_coefficient_total": 5, "static_head_m": 8,
            "pump_efficiency": 0.78, "water_density_kg_m3": 1025
        }
        result = calculate(case)
        self.assertAlmostEqual(result["feed_m3_s"], 20000 / 86400 / 0.45, places=8)
        self.assertAlmostEqual(result["brine_m3_s"], result["feed_m3_s"] - 20000/86400, places=8)
        self.assertAlmostEqual(result["n1_velocity_increase_percent"], 100/3, places=5)
        self.assertGreater(result["pump_electric_power_kw"], 0)

    def test_structural_c100_water_mass(self):
        result = tank_result({"name":"C-100","length_m":5,"width_m":5,"water_depth_m":4})
        self.assertEqual(result["gross_volume_m3"], 100)
        self.assertEqual(result["water_mass_t"], 100)
        self.assertAlmostEqual(result["bottom_pressure_kpa"], 39.24, places=2)

    def test_hourly_model_runs_8760(self):
        result = simulate()
        self.assertEqual(result["simulation_hours"], 8760)
        self.assertGreater(result["renewable_mwh"], 0)
        self.assertGreaterEqual(result["bess_soc_final_mwh"], 0)
        self.assertLessEqual(result["bess_soc_final_mwh"], 80)
        self.assertGreaterEqual(result["water_storage_final_m3"], 0)
        self.assertLessEqual(result["water_storage_final_m3"], 50000)

    def test_island_mode_has_no_grid_import(self):
        result = simulate(islanded=True)
        self.assertEqual(result["grid_import_mwh"], 0)

    def test_synthetic_profile_length(self):
        self.assertEqual(len(synthetic_profiles()), 8760)


if __name__ == "__main__":
    unittest.main()
