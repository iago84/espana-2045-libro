import sys
import unittest
from pathlib import Path
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from finance_baseline import calculate, load_model, validate


class FinancialBaselineTests(unittest.TestCase):
    def test_baseline_totals_and_period(self):
        model = load_model()
        result = calculate(model)
        self.assertEqual(result["period_years"], 20)
        self.assertEqual(result["investment_total_m_eur"], Decimal("380000"))
        self.assertEqual(result["annual_average_m_eur"], Decimal("19000"))
        self.assertEqual(validate(model, result), [])

    def test_reserve_is_not_falsely_funded(self):
        result = calculate(load_model())
        self.assertEqual(result["funding_allocated_m_eur"], Decimal("360000"))
        self.assertEqual(result["funding_unallocated_m_eur"], Decimal("20000"))

    def test_public_and_eu_allocations(self):
        result = calculate(load_model())
        sources = result["funding_by_source_m_eur"]
        self.assertEqual(sources["public_budget"] + sources["public_reallocation"], Decimal("106250"))
        self.assertEqual(
            sources["eu_funds_unspecified"] + sources["pac_feader"]
            + sources["horizon_europe"] + sources["feder_fse_plus"],
            Decimal("117750"),
        )


if __name__ == "__main__":
    unittest.main()
