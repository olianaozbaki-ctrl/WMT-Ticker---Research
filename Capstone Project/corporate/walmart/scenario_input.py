"""Adapt the preserved V3 calculations to a dated corporate scenario input."""

from . import project1_fcff_v3 as dcf
from .evidence import calculate_corporate_diagnostic
from .walmart_project1_v3_final_scenarios import run_scenario


def build_scenario_input(config):
    diagnostic = calculate_corporate_diagnostic(config)
    if (diagnostic["historical_v3_wacc"], diagnostic["historical_v3_terminal_growth"]) != (
        dcf.WACC, dcf.TERMINAL_GROWTH,
    ):
        raise ValueError("Corporate evidence rates disagree with the historical V3 model")
    shares = config["verified_source_data"]["basic_spot_shares"]
    if shares["value"] / 1_000_000 != dcf.PROVISIONAL_BASIC_SHARES_M:
        raise ValueError("Corporate evidence shares disagree with the historical V3 model")
    sources = config["sources"]
    public_dates = []
    for field in (
        "fy2026_net_sales", "cash_reported", "basic_spot_shares",
        "short_term_borrowings_carrying_approx_fair_value",
        "long_term_debt_fair_value_including_current", "finance_lease_current",
        "finance_lease_noncurrent",
    ):
        source_id = config["verified_source_data"][field]["source"]
        available = sources[source_id]["public_availability_date"]
        if available is None:
            raise ValueError(f"Public availability is missing for historical corporate evidence: {field}")
        public_dates.append(available)

    candidate_wacc = diagnostic["proposed_wacc_diagnostic"]["wacc"]
    scenarios = {}
    for name in ("Base", "Downside", "Upside"):
        result = run_scenario(name)
        historical = result["valuation"]
        sensitivity = dcf.value(result["schedule"], wacc=candidate_wacc, g=dcf.TERMINAL_GROWTH)
        scenarios[name.lower()] = {
            "historical_per_share": historical["per_share"],
            "proposed_wacc_per_share": sensitivity["per_share"],
            "basic_shares_millions": historical["shares"],
            "accounting_pass": result["statement_checks"]["valid"],
            "dcf_pass": result["dcf_status"] == "PASS",
            "model_financing_feasible": result["feasible"],
        }
    return {
        "issuer": "WMT",
        "unit": "USD_per_basic_share",
        "decision_cutoff": diagnostic["decision_cutoff"],
        "historical_evidence_available_by": max(public_dates),
        "historical_wacc": dcf.WACC,
        "terminal_growth": dcf.TERMINAL_GROWTH,
        "proposed_wacc": candidate_wacc,
        "proposed_wacc_approval": diagnostic["approval_status"],
        "proposed_wacc_unknown_release_vintages": diagnostic["wacc_sources_with_unverified_availability"],
        "scenarios": scenarios,
    }
