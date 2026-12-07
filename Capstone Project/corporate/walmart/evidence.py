"""Validate the standalone corporate evidence and calculate diagnostic WACC.

The archived valuation engine and Meridian do not consume these inputs.
"""

from __future__ import annotations

import argparse
from datetime import date
import json
from math import isclose, isfinite
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[2]
CORPORATE_CONFIG = ROOT / "config" / "corporate_finance.json"
VT_HOLDING = ROOT / "data" / "holdings" / "vt_wmt_2026-07-31.json"
USD_MILLION_FIELDS = (
    "cash_reported", "short_term_borrowings_carrying_approx_fair_value",
    "long_term_debt_carrying_including_current", "long_term_debt_fair_value_including_current",
    "finance_lease_current", "finance_lease_noncurrent", "noncontrolling_interest_book",
    "redeemable_noncontrolling_interest_book", "certain_investments_marked_fair_value",
    "fy2026_net_sales", "fy2026_membership_and_other_income", "fy2026_cost_of_sales",
    "fy2026_inventory", "fy2026_accounts_payable", "fy2026_receivables",
    "july_inventory", "july_accounts_payable", "july_receivables",
    "july_supplier_finance_obligations", "january_supplier_finance_obligations",
    "july_tariff_refunds_approx",
)


def _field(document, name):
    if not isinstance(document, dict) or name not in document:
        raise ValueError(f"Missing required input: {name}")
    return document[name]


def _date(value, name):
    try:
        parsed = date.fromisoformat(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{name} must be an ISO calendar date") from error
    if parsed.isoformat() != value:
        raise ValueError(f"{name} must be an ISO calendar date")
    return parsed


def _https_url(value, name):
    parsed = urlsplit(value) if isinstance(value, str) else None
    if not parsed or parsed.scheme != "https" or not parsed.hostname or parsed.username:
        raise ValueError(f"{name} must be a public HTTPS URL")


def _value(record, unit, name):
    if _field(record, "unit") != unit:
        raise ValueError(f"{name} must use {unit}")
    value = _field(record, "value")
    try:
        finite_number = type(value) in (int, float) and isfinite(value)
    except OverflowError:
        finite_number = False
    if not finite_number:
        raise ValueError(f"{name} must be a finite number")
    return value


def _source_dates(source, cutoff, name):
    observed = _date(_field(source, "observation_date"), f"{name} observation date")
    available = _field(source, "public_availability_date")
    if observed > cutoff:
        raise ValueError(f"{name} observation is after the decision cutoff")
    if available is None:
        return observed, None
    available = _date(available, f"{name} public availability date")
    if available < observed:
        raise ValueError(f"{name} availability precedes the observation")
    if available > cutoff:
        raise ValueError(f"{name} availability is after the decision cutoff")
    return observed, available


def calculate_wacc(
    risk_free_rate, equity_risk_premium, equity_beta, pretax_debt_cost,
    interest_tax_rate, equity_weight, debt_weight,
):
    """Return nominal CAPM and after-tax WACC components in decimal units."""
    rates = {
        "risk-free rate": risk_free_rate,
        "equity risk premium": equity_risk_premium,
        "pretax debt cost": pretax_debt_cost,
        "interest tax rate": interest_tax_rate,
    }
    for label, value in rates.items():
        if type(value) not in (int, float) or not 0 <= value < 1:
            raise ValueError(f"{label} must be a decimal in [0, 1)")
    if type(equity_beta) not in (int, float) or not isfinite(equity_beta):
        raise ValueError("equity beta must be a finite ratio")
    if (not all(type(weight) in (int, float) and 0 <= weight <= 1
                for weight in (equity_weight, debt_weight))
            or not isclose(equity_weight + debt_weight, 1.0, rel_tol=0, abs_tol=1e-12)):
        raise ValueError("capital structure weights must be decimals in [0, 1] and sum to 1")
    cost_of_equity = risk_free_rate + equity_beta * equity_risk_premium
    after_tax_cost_of_debt = pretax_debt_cost * (1 - interest_tax_rate)
    wacc = equity_weight * cost_of_equity + debt_weight * after_tax_cost_of_debt
    if not 0 < wacc < 1:
        raise ValueError("WACC must be positive and less than 1")
    return {
        "cost_of_equity": cost_of_equity,
        "pretax_cost_of_debt": pretax_debt_cost,
        "after_tax_cost_of_debt": after_tax_cost_of_debt,
        "equity_weight": equity_weight,
        "debt_weight": debt_weight,
        "wacc": wacc,
    }


def validate_discount_rates(wacc, terminal_growth):
    if not (type(wacc) in (int, float) and type(terminal_growth) in (int, float)
            and 0 <= terminal_growth < wacc < 1):
        raise ValueError("discount rates must satisfy 0 <= terminal growth < WACC < 1")


def validate_holding(snapshot, cutoff):
    """Reconcile the reported position weight and require known availability."""
    cutoff = _date(cutoff, "decision cutoff")
    identity = {
        "fund_series_id": "S000022482", "etf_class_id": "C000065038",
        "fund_ticker": "VT", "holding_ticker": "WMT",
    }
    for field, expected in identity.items():
        if _field(snapshot, field) != expected:
            raise ValueError(f"{field} must identify the historical VT/WMT snapshot")
    for name in ("source_url", "filing_index_url"):
        _https_url(_field(snapshot, name), name)
    _, available = _source_dates(snapshot, cutoff, "holdings")
    if available is None:
        raise ValueError("holdings public availability date is required")
    retrieved = _date(_field(snapshot, "retrieval_date"), "holdings retrieval date")
    if retrieved < available:
        raise ValueError("holdings retrieval precedes public availability")
    shares = _value(_field(snapshot, "holding_shares"), "shares", "holding shares")
    holding = _value(_field(snapshot, "holding_market_value"), "USD_thousands", "holding market value")
    assets = _value(_field(snapshot, "fund_net_assets"), "USD_thousands", "fund net assets")
    recorded = _value(_field(snapshot, "calculated_weight"), "decimal_weight", "holdings weight")
    if type(shares) is not int or shares <= 0 or not 0 < holding <= assets:
        raise ValueError("holding shares and market value must be positive; value cannot exceed fund net assets")
    computed = holding / assets
    if not isclose(recorded, computed, rel_tol=0, abs_tol=1e-12):
        raise ValueError("holdings weight does not reconcile to market value and net assets")
    return computed


def calculate_corporate_diagnostic(config):
    """Calculate the historical WACC illustration and an unapproved candidate."""
    cutoff = _date(_field(config, "decision_cutoff"), "decision cutoff")
    sources = _field(config, "sources")
    if not isinstance(sources, dict) or not sources:
        raise ValueError("sources must be a nonempty evidence registry")
    evidence = _field(config, "verified_source_data")
    source_dates = {}
    for name, source in sources.items():
        _https_url(_field(source, "url"), name)
        source_dates[name] = _source_dates(source, cutoff, name)

    def observed(name, unit):
        record = _field(evidence, name)
        value = _value(record, unit, name)
        source_observed, available = _field(source_dates, _field(record, "source"))
        if "observation_date_override" in record:
            observed_date = _date(record["observation_date_override"], f"{name} observation date")
            if observed_date > (available or source_observed):
                raise ValueError(f"{name} observation is after its source boundary")
        return value

    balance_values = {name: observed(name, "USD_millions") for name in USD_MILLION_FIELDS}
    if any(value < 0 for value in balance_values.values()):
        raise ValueError("reported corporate amounts must be nonnegative")
    observed("fy2026_weighted_average_diluted_shares", "millions_of_shares")
    observed("fy2026_reported_effective_tax", "percent")
    observed("note_2036_issue_ytm", "percent")

    historical = _field(config, "historical_model_assumptions")
    baseline_wacc = _value(_field(historical, "v3_wacc"), "decimal_rate", "historical WACC")
    baseline_growth = _value(_field(historical, "v3_terminal_growth"), "decimal_rate", "historical terminal growth")
    validate_discount_rates(baseline_wacc, baseline_growth)
    old = _field(historical, "illustrative_wacc_components")
    old_wacc = calculate_wacc(
        _value(_field(old, "risk_free_rate"), "decimal_rate", "historical risk-free rate"),
        _value(_field(old, "equity_risk_premium"), "decimal_rate", "historical ERP"),
        _value(_field(old, "equity_beta"), "ratio", "historical beta"),
        _value(_field(old, "pretax_debt_cost"), "decimal_rate", "historical debt cost"),
        _value(_field(old, "interest_tax_rate"), "decimal_rate", "historical tax rate"),
        _value(_field(old, "equity_weight"), "decimal_weight", "historical equity weight"),
        _value(_field(old, "debt_weight"), "decimal_weight", "historical debt weight"),
    )

    proposed = _field(config, "proposed_revised_assumptions")
    if _field(proposed, "approval_status") != "pending_student_approval":
        raise ValueError("This calculator accepts pending proposals for diagnostic use only")
    inputs = _field(proposed, "wacc")
    risk_free_key = _field(inputs, "risk_free_source_data")
    erp_key = _field(inputs, "erp_source_data")
    debt_treasury_key = _field(inputs, "debt_treasury_source_data")
    debt_spread_key = _field(inputs, "debt_spread_source_data")
    risk_free_rate = observed(risk_free_key, "percent") / 100
    erp = observed(erp_key, "percent") / 100
    risk_free_years = _field(_field(evidence, risk_free_key), "treasury_years")
    if risk_free_years != _field(_field(evidence, erp_key), "paired_treasury_years"):
        raise ValueError("Treasury maturity does not match the ERP convention")
    debt_cost = observed(debt_treasury_key, "percent") / 100 + observed(
        debt_spread_key, "basis_points") / 10_000
    beta = _value(_field(inputs, "equity_beta"), "ratio", "proposed beta")
    tax = _value(_field(inputs, "interest_tax_rate"), "decimal_rate", "proposed tax rate")

    quote = _field(inputs, "common_share_close")
    close = _value(quote, "USD_per_share", "share close")
    quote_source = _field(quote, "source")
    _field(source_dates, quote_source)
    shares = observed("basic_spot_shares", "shares")
    if close <= 0 or type(shares) is not int or shares <= 0:
        raise ValueError("capital structure requires a positive price and positive whole shares")
    equity = close * shares / 1_000_000
    leases = balance_values["finance_lease_current"] + balance_values["finance_lease_noncurrent"]
    borrowings = (
        balance_values["short_term_borrowings_carrying_approx_fair_value"]
        + balance_values["long_term_debt_fair_value_including_current"]
    )
    debt = borrowings + leases
    total = equity + debt
    candidate = calculate_wacc(
        risk_free_rate, erp, beta, debt_cost, tax, equity / total, debt / total,
    )

    grid = _field(proposed, "terminal_growth_sensitivity")
    if _field(grid, "unit") != "decimal_rate":
        raise ValueError("terminal growth sensitivity must use decimal_rate")
    growth_values = _field(grid, "values")
    if not isinstance(growth_values, list) or not growth_values:
        raise ValueError("terminal growth sensitivity requires a nonempty list")
    for growth in growth_values:
        validate_discount_rates(candidate["wacc"], growth)

    wacc_sources = {quote_source}
    for key in (
        risk_free_key, erp_key, debt_treasury_key, debt_spread_key, "basic_spot_shares",
        "short_term_borrowings_carrying_approx_fair_value", "long_term_debt_fair_value_including_current",
        "finance_lease_current", "finance_lease_noncurrent",
    ):
        wacc_sources.add(_field(_field(evidence, key), "source"))
    return {
        "decision_cutoff": cutoff.isoformat(),
        "measurement": "Conditional diagnostic only; no fair-value estimate or approved parameter change",
        "historical_v3_wacc": baseline_wacc,
        "historical_v3_terminal_growth": baseline_growth,
        "historical_component_calculation": old_wacc,
        "proposed_wacc_diagnostic": candidate,
        "proposed_wacc_inputs": {
            "risk_free_rate": risk_free_rate, "equity_risk_premium": erp,
            "equity_beta": beta, "interest_tax_rate": tax,
        },
        "approval_status": proposed["approval_status"],
        "wacc_sources_with_unverified_availability": sorted(
            name for name in wacc_sources if source_dates[name][1] is None
        ),
        "capital_structure_proxy_usd_millions": {"equity": equity, "debt_including_finance_leases": debt},
        "bridge_reference_usd_millions": {
            "reported_cash": balance_values["cash_reported"],
            "borrowing_value_proxy_excluding_finance_leases": borrowings,
            "finance_lease_liabilities": leases,
            "noncontrolling_interest_book": balance_values["noncontrolling_interest_book"],
            "redeemable_noncontrolling_interest_book": balance_values["redeemable_noncontrolling_interest_book"],
            "certain_investments_marked_fair_value": balance_values["certain_investments_marked_fair_value"],
        },
        "terminal_growth_sensitivity": growth_values,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=CORPORATE_CONFIG)
    parser.add_argument("--holdings", type=Path, default=VT_HOLDING)
    args = parser.parse_args()
    try:
        result = calculate_corporate_diagnostic(json.loads(args.config.read_text(encoding="utf-8")))
        holding = json.loads(args.holdings.read_text(encoding="utf-8"))
        result["historical_vt_wmt_weight"] = validate_holding(holding, result["decision_cutoff"])
    except (OSError, ValueError) as error:
        parser.exit(1, f"Input validation failed: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
