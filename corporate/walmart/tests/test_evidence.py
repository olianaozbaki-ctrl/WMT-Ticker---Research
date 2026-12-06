"""Known-answer and invalid-input checks for Stage 3B evidence."""

from copy import deepcopy
from datetime import date
import json
import unittest

from corporate.walmart.evidence import (
    CORPORATE_CONFIG,
    VT_HOLDING,
    calculate_corporate_diagnostic,
    calculate_wacc,
    validate_discount_rates,
    validate_holding,
)


class WaccTests(unittest.TestCase):
    def test_hand_calculated_wacc(self):
        result = calculate_wacc(0.04, 0.05, 1.2, 0.06, 0.25, 0.8, 0.2)
        self.assertAlmostEqual(result["cost_of_equity"], 0.10)
        self.assertAlmostEqual(result["after_tax_cost_of_debt"], 0.045)
        self.assertAlmostEqual(result["wacc"], 0.089)

    def test_historical_components_known_answer(self):
        result = calculate_wacc(0.041, 0.05, 0.55, 0.045, 0.245, 0.95, 0.05)
        self.assertAlmostEqual(result["wacc"], 0.06677375)

    def test_bad_rates_and_weights(self):
        valid = [0.04, 0.05, 1.2, 0.06, 0.25, 0.8, 0.2]
        for index, invalid in ((0, 4.0), (1, -0.05), (2, float("inf")), (3, float("nan")),
                               (4, 1.0), (5, True), (6, 0.3)):
            with self.subTest(index=index, invalid=invalid):
                supplied = valid.copy()
                supplied[index] = invalid
                with self.assertRaises(ValueError):
                    calculate_wacc(*supplied)

    def test_zero_debt_is_supported(self):
        result = calculate_wacc(0.04, 0.05, 1.2, 0.06, 0.25, 1.0, 0.0)
        self.assertAlmostEqual(result["wacc"], 0.10)

    def test_discount_rate_boundary(self):
        validate_discount_rates(0.07, 0.025)
        for rate, growth in ((0.07, 0.07), (0.07, 0.08), (0.07, -0.01),
                             (float("nan"), 0.025), (7, 0.025), (0.07, True)):
            with self.subTest(rate=rate, growth=growth), self.assertRaises(ValueError):
                validate_discount_rates(rate, growth)


class CorporateConfigTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads(CORPORATE_CONFIG.read_text(encoding="utf-8"))

    def test_frozen_candidate_and_bridge(self):
        result = calculate_corporate_diagnostic(self.config)
        self.assertEqual(result["approval_status"], "pending_student_approval")
        self.assertEqual(result["historical_v3_wacc"], 0.07)
        self.assertEqual(result["historical_v3_terminal_growth"], 0.025)
        self.assertAlmostEqual(result["proposed_wacc_diagnostic"]["wacc"], 0.08167507147315616)
        self.assertAlmostEqual(result["proposed_wacc_diagnostic"]["pretax_cost_of_debt"], 0.0571)
        self.assertEqual(result["capital_structure_proxy_usd_millions"]["debt_including_finance_leases"], 54578)
        bridge = result["bridge_reference_usd_millions"]
        self.assertEqual(bridge["borrowing_value_proxy_excluding_finance_leases"], 47746)
        self.assertEqual(bridge["finance_lease_liabilities"], 6832)
        self.assertEqual(bridge["noncontrolling_interest_book"], 6268)
        self.assertEqual(result["wacc_sources_with_unverified_availability"], [
            "h15_dgs20", "wmt_oct5_close",
        ])

    def test_missing_input(self):
        del self.config["verified_source_data"]["basic_spot_shares"]
        with self.assertRaisesRegex(ValueError, "Missing required input: basic_spot_shares"):
            calculate_corporate_diagnostic(self.config)

    def test_inconsistent_source_units(self):
        for field, bad_unit in (("treasury_20y", "decimal_rate"),
                                ("note_2036_issue_spread", "percent"),
                                ("basic_spot_shares", "millions_of_shares"),
                                ("july_inventory", "USD_thousands")):
            with self.subTest(field=field):
                config = deepcopy(self.config)
                config["verified_source_data"][field]["unit"] = bad_unit
                with self.assertRaisesRegex(ValueError, field):
                    calculate_corporate_diagnostic(config)

    def test_known_post_cutoff_publication_blocks_calculation(self):
        self.config["sources"]["h15_dgs20"]["public_availability_date"] = "2026-10-06"
        with self.assertRaisesRegex(ValueError, "availability is after the decision cutoff"):
            calculate_corporate_diagnostic(self.config)

    def test_future_observation_with_unknown_availability_is_rejected(self):
        self.config["sources"]["wmt_oct5_close"]["observation_date"] = "2026-10-06"
        with self.assertRaisesRegex(ValueError, "observation is after the decision cutoff"):
            calculate_corporate_diagnostic(self.config)

    def test_kroll_treasury_maturity_pairing(self):
        self.config["proposed_revised_assumptions"]["wacc"]["risk_free_source_data"] = "treasury_10y"
        with self.assertRaisesRegex(ValueError, "Treasury maturity"):
            calculate_corporate_diagnostic(self.config)

    def test_proposal_cannot_be_labeled_approved(self):
        self.config["proposed_revised_assumptions"]["approval_status"] = "approved"
        with self.assertRaisesRegex(ValueError, "diagnostic use only"):
            calculate_corporate_diagnostic(self.config)


class HistoricalHoldingsTests(unittest.TestCase):
    def setUp(self):
        self.holding = json.loads(VT_HOLDING.read_text(encoding="utf-8"))
        self.cutoff = "2026-10-05"

    def test_filed_weight_reconciles(self):
        self.assertAlmostEqual(validate_holding(self.holding, self.cutoff), 0.004216447470384359)

    def test_cutoff_uses_availability_while_allowing_later_retrieval(self):
        with self.assertRaisesRegex(ValueError, "availability is after the decision cutoff"):
            validate_holding(self.holding, "2026-09-27")
        self.assertGreater(validate_holding(self.holding, "2026-09-28"), 0)
        self.assertGreater(date.fromisoformat(self.holding["retrieval_date"]),
                           date.fromisoformat(self.cutoff))

    def test_missing_availability_is_rejected(self):
        self.holding["public_availability_date"] = None
        with self.assertRaisesRegex(ValueError, "public availability date is required"):
            validate_holding(self.holding, self.cutoff)

    def test_missing_market_value_is_rejected(self):
        del self.holding["holding_market_value"]
        with self.assertRaisesRegex(ValueError, "Missing required input: holding_market_value"):
            validate_holding(self.holding, self.cutoff)

    def test_unit_mismatch_is_rejected(self):
        self.holding["fund_net_assets"]["unit"] = "USD_millions"
        with self.assertRaisesRegex(ValueError, "fund net assets must use USD_thousands"):
            validate_holding(self.holding, self.cutoff)

    def test_weight_must_reconcile(self):
        self.holding["calculated_weight"]["value"] = 0.01
        with self.assertRaisesRegex(ValueError, "does not reconcile"):
            validate_holding(self.holding, self.cutoff)

    def test_wrong_fund_is_rejected(self):
        self.holding["fund_ticker"] = "OTHER"
        with self.assertRaisesRegex(ValueError, "historical VT/WMT"):
            validate_holding(self.holding, self.cutoff)

    def test_retrieval_before_publication_is_rejected(self):
        self.holding["retrieval_date"] = "2026-09-27"
        with self.assertRaisesRegex(ValueError, "retrieval precedes"):
            validate_holding(self.holding, self.cutoff)


if __name__ == "__main__":
    unittest.main()
