"""Run the corporate-to-portfolio paper review alongside the frozen Meridian analysis."""

from __future__ import annotations

from datetime import date
import json
from math import isclose, isfinite
from pathlib import Path

from corporate.walmart.evidence import validate_discount_rates, validate_holding
from corporate.walmart.scenario_input import build_scenario_input

from .config import load_mandate
from .decision_support import integrated_review_decision
from .phase2 import TICKERS, run_phase2
from .stress import equity_stress_contributions


LIMITATIONS = (
    "The broad shock, review trigger, and maximum age are provisional analytical assumptions, outside Meridian's mandate.",
    "Walmart scenario values are comparative DCF diagnostics in USD per basic share. "
    "The proposed WACC changes discounting only and its market-vintage and economic assumptions remain unresolved.",
    "The historical VT weight uses the shared fund's reported common-equity position. "
    "It omits changes after the observation date, derivative look-through, and exposure through other ETFs.",
    "This is an instantaneous, equity-only scenario. BIL, IEF and LQD have zero scenario price shock. "
    "It does not estimate probability, annual loss, transaction costs or correlations under stress.",
    "Meridian's archived adjusted prices were retrieved after the committee cutoff. "
    "The exercise does not establish full mandate compliance, realized return, liquidity, or a funded allocation range.",
)


def _number(value, label):
    try:
        valid = type(value) in (int, float) and isfinite(value)
    except OverflowError:
        valid = False
    if not valid:
        raise ValueError(f"{label} must be a finite number")
    return value


def _policy(policy, phase):
    if policy.get("approval_status") != "provisional_unapproved":
        raise ValueError("integrated policy must be labeled provisional_unapproved")
    cutoff = date.fromisoformat(policy["decision_cutoff"])
    if cutoff.isoformat() != policy["decision_cutoff"]:
        raise ValueError("integrated cutoff must use YYYY-MM-DD")
    if policy["decision_cutoff"] != phase["stress_matrix"]["decision_date"]:
        raise ValueError("integrated cutoff disagrees with the frozen Meridian decision date")
    if date.fromisoformat(phase["market_data_as_of"]) > cutoff:
        raise ValueError("Meridian market observations extend beyond the cutoff")
    for key in ("broad_equity_shock", "paper_review_trigger"):
        if not -1 <= _number(policy[key], key) < 0:
            raise ValueError(f"{key} must be a negative decimal return between -1 and 0")
    age_limit = policy["max_holdings_age_days"]
    if type(age_limit) is not int or age_limit < 0:
        raise ValueError("maximum holdings age must be a nonnegative number of whole days")
    return cutoff


def _corporate_shock(corporate, cutoff):
    if corporate["decision_cutoff"] != cutoff.isoformat():
        raise ValueError("Walmart and Meridian decision cutoffs disagree")
    available = date.fromisoformat(corporate["historical_evidence_available_by"])
    if available > cutoff:
        raise ValueError("historical Walmart evidence is available after the cutoff")
    if corporate["issuer"] != "WMT" or corporate["unit"] != "USD_per_basic_share":
        raise ValueError("valuation must identify WMT and use USD per basic share")
    if corporate["proposed_wacc_approval"] != "pending_student_approval":
        raise ValueError("the proposed WACC must remain pending student approval")
    vintages = corporate["proposed_wacc_unknown_release_vintages"]
    if not isinstance(vintages, list) or not all(isinstance(item, str) for item in vintages):
        raise ValueError("proposed WACC source vintage gaps must be listed")
    validate_discount_rates(corporate["historical_wacc"], corporate["terminal_growth"])
    validate_discount_rates(corporate["proposed_wacc"], corporate["terminal_growth"])
    values = {}
    shares = set()
    for name in ("base", "downside", "upside"):
        scenario = corporate["scenarios"][name]
        if not all(scenario[key] is True for key in ("accounting_pass", "dcf_pass", "model_financing_feasible")):
            raise ValueError(f"Walmart {name} did not pass accounting, DCF and modeled financing controls")
        historical = _number(scenario["historical_per_share"], f"Walmart {name} historical value")
        sensitivity = _number(scenario["proposed_wacc_per_share"], f"Walmart {name} sensitivity value")
        count = _number(scenario["basic_shares_millions"], f"Walmart {name} share count")
        if min(historical, sensitivity, count) <= 0:
            raise ValueError(f"Walmart {name} requires positive per-share values and basic shares")
        values[name] = historical
        shares.add(count)
    if len(shares) != 1:
        raise ValueError("Walmart scenarios use inconsistent basic share counts")
    if not values["downside"] <= values["base"] <= values["upside"]:
        raise ValueError("Walmart scenario values must satisfy downside <= base <= upside")
    return values["downside"] / values["base"] - 1


def _portfolio_inputs(phase, mandate):
    value_usd = _number(mandate["portfolio_size_usd_millions"], "case portfolio size") * 1_000_000
    if value_usd <= 0 or not isfinite(value_usd):
        raise ValueError("case portfolio size must be positive in USD millions")
    portfolios = phase["portfolios"]
    if not portfolios:
        raise ValueError("no Meridian portfolio weights are available")
    for portfolio in portfolios:
        weights = portfolio["weights"]
        if set(weights) != set(TICKERS):
            raise ValueError("portfolio weights must have exactly the four Meridian ETFs")
        if any(not 0 <= _number(value, "portfolio weight") <= 1 for value in weights.values()):
            raise ValueError("portfolio weights must be long-only decimal weights")
        if not isclose(sum(weights.values()), 1, rel_tol=0, abs_tol=1e-9):
            raise ValueError("portfolio weights must sum to 1")
    return portfolios, value_usd


def build_integrated_review(phase, mandate, policy, corporate, holding, load_issues=()):
    """Return a single JSON-compatible object for rendering and exporting."""
    issues = list(load_issues)
    valid_policy = valid_corporate = valid_holding = None
    shock = weight = age = portfolio_usd = None
    rows = []
    modeled = None
    try:
        cutoff = _policy(policy, phase) if policy is not None else None
        if cutoff is not None:
            valid_policy = policy
    except (KeyError, TypeError, ValueError) as error:
        issues.append(f"Scenario policy: {error}")

    if valid_policy is not None and corporate is not None:
        try:
            shock = _corporate_shock(corporate, cutoff)
            valid_corporate = corporate
        except (KeyError, TypeError, ValueError) as error:
            issues.append(f"Corporate evidence: {error}")
    elif corporate is None:
        issues.append("Corporate scenario evidence is unavailable.")

    if valid_policy is not None and holding is not None:
        try:
            verified_weight = validate_holding(holding, cutoff.isoformat())
            age = (cutoff - date.fromisoformat(holding["observation_date"])).days
            if age > policy["max_holdings_age_days"]:
                raise ValueError(f"holdings are {age} days old, exceeding the provisional age limit")
            weight = verified_weight
            valid_holding = holding
        except (KeyError, TypeError, ValueError) as error:
            issues.append(f"VT holdings: {error}")
    elif holding is None:
        issues.append("Historical VT holdings are unavailable.")

    try:
        portfolios, portfolio_usd = _portfolio_inputs(phase, mandate)
        for portfolio in portfolios:
            row = {key: portfolio[key] for key in ("name", "kind", "weights")}
            if valid_policy is not None:
                vt_weight = row["weights"]["VT"]
                broad = valid_policy["broad_equity_shock"]
                row["broad_equity_return"] = vt_weight * broad
                if weight is not None and shock is not None:
                    row.update(equity_stress_contributions(vt_weight, broad, weight, shock, portfolio_usd))
            rows.append(row)
            if row["kind"] == "provisional_model_portfolio":
                modeled = row
        if modeled is None:
            issues.append("Meridian did not produce a feasible modeled candidate for review.")
    except (KeyError, TypeError, ValueError) as error:
        issues.append(f"Portfolio inputs: {error}")
        rows = []
        modeled = None
    if policy is None:
        issues.append("Provisional scenario assumptions are unavailable.")
    if not phase["decision_support"]["point_in_time_cpi"]["admissible_for_stress_decision"]:
        issues.append("Meridian's CPI evidence is not admissible for the decision date.")
    decision = integrated_review_decision(
        issues, modeled, valid_policy["paper_review_trigger"] if valid_policy else None,
        phase["decision_support"]["candidate_disposition_for_student_review"],
    )
    return {
        "assumptions": valid_policy,
        "corporate": valid_corporate,
        "walmart_repricing": shock,
        "holdings": valid_holding,
        "holdings_age_days": age,
        "portfolio_case_value_usd": portfolio_usd,
        "portfolios": rows,
        "evidence_issues": issues,
        "limitations": list(LIMITATIONS),
        **decision,
    }


def run_integrated_application(root: Path):
    """Run the same portfolio, corporate and review path for the UI and CLI."""
    root = Path(root)
    phase = run_phase2(root)
    mandate = load_mandate(root / "config" / "mandate.json")
    issues = []

    def load(relative_path, label):
        try:
            value = json.loads((root / relative_path).read_text(encoding="utf-8"))
            if not isinstance(value, dict):
                raise ValueError("expected a JSON object")
            return value
        except (OSError, ValueError) as error:
            issues.append(f"{label}: {error.strerror if isinstance(error, OSError) else error}")
            return None

    policy = load("config/integrated_risk.json", "Provisional scenario assumptions")
    config = load("config/corporate_finance.json", "Corporate configuration")
    holding = load("data/holdings/vt_wmt_2026-07-31.json", "Historical VT holdings")
    corporate = None
    if config is not None:
        try:
            corporate = build_scenario_input(config)
        except (AssertionError, ArithmeticError, KeyError, TypeError, ValueError) as error:
            issues.append(f"Corporate model: {error}")
    review = build_integrated_review(phase, mandate, policy, corporate, holding, issues)
    return phase, review


def export_review(review):
    return json.dumps(review, indent=2, allow_nan=False) + "\n"
