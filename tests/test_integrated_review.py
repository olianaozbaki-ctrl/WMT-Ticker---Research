"""Known-answer arithmetic and cross-component evidence failures."""

from copy import deepcopy
import json
from pathlib import Path
import unittest

from corporate.walmart.scenario_input import build_scenario_input
from project2_engine.integrated import build_integrated_review, export_review
from project2_engine.stress import equity_stress_contributions


ROOT = Path(__file__).resolve().parents[1]


def load(relative_path):
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


class EquityStressKnownAnswerTests(unittest.TestCase):
    def test_broad_shock_is_not_applied_twice(self):
        result = equity_stress_contributions(0.4, -0.25, 0.1, -0.5, 100_000_000)
        self.assertAlmostEqual(result["walmart_exposure"], 0.04)
        self.assertAlmostEqual(result["isolated_walmart_return"], -0.02)
        self.assertAlmostEqual(result["isolated_walmart_loss_usd"], 2_000_000)
        self.assertAlmostEqual(result["broad_equity_return"], -0.10)
        self.assertAlmostEqual(result["incremental_walmart_return"], -0.015)
        self.assertAlmostEqual(result["incremental_walmart_loss_usd"], 1_500_000)
        self.assertAlmostEqual(result["combined_return"], -0.115)
        # Independent reconstruction from actual position values after each shock.
        after = 60_000_000 + 36_000_000 * 0.75 + 4_000_000 * 0.75 * 0.5
        self.assertAlmostEqual(result["combined_loss_usd"], 100_000_000 - after)

    def test_zero_exposure(self):
        for vt_weight, holding_weight in ((0, 0.1), (0.4, 0)):
            with self.subTest(vt_weight=vt_weight, holding_weight=holding_weight):
                result = equity_stress_contributions(vt_weight, -0.25, holding_weight, -0.5, 100)
                self.assertEqual(result["walmart_exposure"], 0)
                self.assertEqual(result["isolated_walmart_return"], 0)
                self.assertEqual(result["incremental_walmart_return"], 0)
                self.assertAlmostEqual(result["combined_return"], vt_weight * -0.25)


class IntegratedReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scenarios = build_scenario_input(load("config/corporate_finance.json"))

    def setUp(self):
        self.policy = load("config/integrated_risk.json")
        self.holding = load("data/holdings/vt_wmt_2026-07-31.json")
        self.corporate = deepcopy(self.scenarios)
        self.mandate = {"portfolio_size_usd_millions": 100}
        self.phase = {
            "stress_matrix": {"decision_date": "2026-10-05"},
            "market_data_as_of": "2026-09-30",
            "portfolios": [{
                "name": "Constrained minimum volatility",
                "kind": "provisional_model_portfolio",
                "weights": {"BIL": 0.48, "IEF": 0, "LQD": 0, "VT": 0.52},
            }],
            "decision_support": {
                "point_in_time_cpi": {"admissible_for_stress_decision": True},
                "candidate_disposition_for_student_review": "HOLD",
            },
        }

    def review(self):
        return build_integrated_review(
            self.phase, self.mandate, self.policy, self.corporate, self.holding,
        )

    def test_v3_to_meridian_known_answer_and_shared_export(self):
        result = self.review()
        self.assertEqual(result["evidence_issues"], [])
        self.assertEqual(result["risk_review_status"], "REVIEW_REQUIRED")
        self.assertEqual(result["holdings_age_days"], 66)
        self.assertEqual(result["financial_recommendation"], "HOLD funded deployment")
        self.assertEqual(result["system_use_recommendation"], "REVISE before decision-use approval")
        self.assertEqual(result["corporate"]["historical_wacc"], 0.07)
        self.assertAlmostEqual(result["corporate"]["proposed_wacc"], 0.08167507147315616)
        self.assertAlmostEqual(result["corporate"]["scenarios"]["base"]["historical_per_share"], 36.780427283)
        self.assertAlmostEqual(result["corporate"]["scenarios"]["base"]["proposed_wacc_per_share"], 27.954632110)
        self.assertAlmostEqual(result["walmart_repricing"], -0.119210, places=5)
        row = result["portfolios"][0]
        self.assertAlmostEqual(row["walmart_exposure"], 0.002192552685)
        self.assertAlmostEqual(row["isolated_walmart_return"] * 10_000, -2.61, places=2)
        self.assertAlmostEqual(row["combined_return"], -0.130196, places=6)
        self.assertEqual(json.loads(export_review(result)), result)

    def assert_blocked_with_broad_only(self, result, message):
        self.assertEqual(result["risk_review_status"], "BLOCKED_EVIDENCE")
        self.assertTrue(any(message in item for item in result["evidence_issues"]))
        self.assertNotIn("combined_return", result["portfolios"][0])
        self.assertAlmostEqual(result["portfolios"][0]["broad_equity_return"], -0.13)

    def test_missing_corporate_or_holdings_blocks_review(self):
        self.corporate = None
        self.assert_blocked_with_broad_only(self.review(), "Corporate scenario")
        self.corporate = deepcopy(self.scenarios)
        self.holding = None
        self.assert_blocked_with_broad_only(self.review(), "Historical VT holdings")

    def test_nonpositive_or_inconsistent_valuation_blocks_review(self):
        for bad_base in (0, -1, float("nan"), 1):
            with self.subTest(bad_base=bad_base):
                self.corporate = deepcopy(self.scenarios)
                self.corporate["scenarios"]["base"]["historical_per_share"] = bad_base
                result = self.review()
                self.assert_blocked_with_broad_only(result, "Corporate evidence")
                self.assertIsNone(result["corporate"])
                self.assertIsNone(result["walmart_repricing"])
                self.assertEqual(json.loads(export_review(result)), result)

    def test_failed_corporate_financing_control_blocks_review(self):
        self.corporate["scenarios"]["downside"]["model_financing_feasible"] = False
        self.assert_blocked_with_broad_only(self.review(), "financing controls")

    def test_corporate_cutoff_and_units_must_match(self):
        for field, bad in (("decision_cutoff", "2026-10-04"),
                           ("historical_evidence_available_by", "2026-10-06"),
                           ("unit", "USD_millions")):
            with self.subTest(field=field):
                self.corporate = deepcopy(self.scenarios)
                self.corporate[field] = bad
                self.assert_blocked_with_broad_only(self.review(), "Corporate evidence")

    def test_post_cutoff_or_unknown_holdings_availability_blocks_review(self):
        for availability in ("2026-10-06", None):
            with self.subTest(availability=availability):
                self.holding["public_availability_date"] = availability
                self.assert_blocked_with_broad_only(self.review(), "availability")

    def test_holdings_age_limit_includes_boundary(self):
        self.policy["max_holdings_age_days"] = 66
        self.assertEqual(self.review()["risk_review_status"], "REVIEW_REQUIRED")
        self.policy["max_holdings_age_days"] = 65
        self.assert_blocked_with_broad_only(self.review(), "exceeding the provisional age limit")

    def test_inconsistent_portfolio_date_or_fund_weights_prevents_clearance(self):
        self.phase["market_data_as_of"] = "2026-10-06"
        self.assertEqual(self.review()["risk_review_status"], "BLOCKED_EVIDENCE")
        self.phase["market_data_as_of"] = "2026-09-30"
        self.phase["portfolios"][0]["weights"]["WMT"] = 0
        self.assertEqual(self.review()["risk_review_status"], "BLOCKED_EVIDENCE")

    def test_within_trigger_does_not_authorize_funding(self):
        self.phase["portfolios"][0]["weights"] = {"BIL": 1, "IEF": 0, "LQD": 0, "VT": 0}
        result = self.review()
        self.assertEqual(result["risk_review_status"], "WITHIN_PROVISIONAL_TRIGGER")
        self.assertEqual(result["financial_recommendation"], "HOLD funded deployment")
        self.assertEqual(result["portfolios"][0]["combined_return"], 0)


if __name__ == "__main__":
    unittest.main()
