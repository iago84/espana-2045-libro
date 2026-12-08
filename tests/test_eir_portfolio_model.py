import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from eir_portfolio_model import load_model, package_cost, scenario


class EIRPortfolioModelTests(unittest.TestCase):
    def test_reference_package_cost(self):
        self.assertEqual(package_cost(load_model()), (266_000_000, 342_000_000))

    def test_five_percent_allocation(self):
        result = scenario(load_model(), 5)
        self.assertEqual(result["budget_eur"], 19_000_000_000)
        self.assertEqual(result["package_count_min"], 55)
        self.assertEqual(result["package_count_max"], 71)
        self.assertEqual(result["electrolysis_gw_min"], 5.5)
        self.assertEqual(result["electrolysis_gw_max"], 7.1)
        self.assertFalse(result["renewables_and_grid_included"])

    def test_hydrogen_output_is_conditional_arithmetic(self):
        result = scenario(load_model(), 5)
        self.assertAlmostEqual(result["theoretical_h2_kt_year_min"], 634.6153846, places=5)
        self.assertAlmostEqual(result["theoretical_h2_kt_year_max"], 819.2307692, places=5)


if __name__ == "__main__":
    unittest.main()
