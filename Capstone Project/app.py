"""Streamlit interface for the integrated Walmart and Meridian committee review."""

from pathlib import Path

import altair as alt
import streamlit as st

from project2_engine.config import load_mandate
from project2_engine.evidence_review_ui import render_evidence_review
from project2_engine.integrated import export_review, run_integrated_application
from project2_engine.labels import cpi_objective_label
from project2_engine.phase2 import TICKERS


PROJECT_ROOT = Path(__file__).resolve().parent
APP_TITLE = "Walmart Valuation and Meridian Portfolio Risk"


def pct(value: float) -> str:
    return f"{value:.2%}"


def analysis() -> tuple[dict, dict]:
    return run_integrated_application(PROJECT_ROOT)


def portfolio_label(name: str) -> str:
    labels = {
        "Equal weight": "Equal Weight",
        "60/40 benchmark": "60/40 Benchmark",
        "Constrained minimum volatility": "Optimized",
    }
    return labels.get(name, name)


def format_weights(weights: dict[str, float] | None) -> str:
    if weights is None:
        return "STOP — infeasible"
    return " · ".join(f"{ticker} {weights[ticker]:.1%}" for ticker in TICKERS)


def format_rule_verdicts(verdicts: dict[str, str]) -> str:
    if not verdicts:
        return "Not available — infeasible"
    return "; ".join(f"{rule}: {status}" for rule, status in verdicts.items())


def percent_or_dash(value: float | None) -> str:
    return "—" if value is None else f"{value:.2%}"


def usd_or_dash(value: float | None) -> str:
    return "—" if value is None else f"${value:,.0f}"


def render_committee_summary(review: dict, mandate: dict) -> None:
    modeled = next(
        (row for row in review["portfolios"] if row["kind"] == "provisional_model_portfolio"),
        {},
    )
    with st.container(border=True):
        st.header("Committee decision")
        action, readiness = st.columns(2)
        action.markdown(f"**Financial recommendation**  \n{review['financial_recommendation']}")
        readiness.markdown(f"**System-use recommendation**  \n{review['system_use_recommendation']}")
        st.markdown(f"**Risk-review status:** {review['risk_review_status']}")
        st.caption(review["risk_review_rationale"])
        allocation, combined, overlay = st.columns([2, 1, 1])
        allocation.markdown("**Modeled portfolio allocation**")
        weights = modeled.get("weights")
        allocation.write(format_weights(weights) if weights is not None else "Unavailable")
        combined.metric("Combined stress loss", usd_or_dash(modeled.get("combined_loss_usd")))
        combined.caption(f"Portfolio return in scenario: {percent_or_dash(modeled.get('combined_return'))}")
        overlay.metric("Incremental Walmart loss", usd_or_dash(modeled.get("incremental_walmart_loss_usd")))
        overlay.caption("Walmart contribution within the combined stress.")
        st.caption(
            f"{mandate['decision_context']['intended_user']} · "
            f"{mandate['horizon_years']}-year horizon · annual rebalancing · "
            "Paper review only. Full mandate compliance has not been established."
        )
        st.caption(review["financial_rationale"])


def render_integrated_review(review: dict) -> None:
    st.header("Walmart look-through stress")
    st.write(
        "Walmart's downside-to-base DCF ratio supplies the stock shock. Meridian applies it to "
        "Walmart's historical share of VT after the broad equity move. This adds issuer-level "
        "attribution and an evidence check to the portfolio review. The broad equity shock drives "
        "most of the illustrated loss, and Meridian's optimizer sets the weights independently."
    )
    if review["evidence_issues"]:
        st.error(" · ".join(review["evidence_issues"]))
    assumptions = review["assumptions"]
    if assumptions:
        st.caption(
            f"Provisional assumptions · cutoff {assumptions['decision_cutoff']} end of day Eastern · "
            f"broad equity shock {assumptions['broad_equity_shock']:.0%} · "
            f"paper-review loss trigger {assumptions['paper_review_trigger']:.0%} · "
            f"maximum holdings age {assumptions['max_holdings_age_days']} days"
        )
    st.subheader("Valuation basis")
    corporate = review["corporate"]
    if corporate:
        historical, proposed, terminal = st.columns(3)
        historical.metric("Historical WACC", f"{corporate['historical_wacc']:.2%}")
        proposed.metric("Proposed WACC sensitivity", f"{corporate['proposed_wacc']:.4%}")
        terminal.metric("Terminal growth", f"{corporate['terminal_growth']:.2%}")
        st.caption(
            "The overlay uses the historical WACC cases. The proposed WACC is an unapproved "
            "discount-only sensitivity. Both valuation sets are conditional estimates."
        )
        st.dataframe([
            {
                "Scenario": name.title(),
                "Historical WACC value": case["historical_per_share"],
                "Proposed WACC value": case["proposed_wacc_per_share"],
                "Modeled controls passed": case["model_financing_feasible"],
            }
            for name, case in corporate["scenarios"].items()
        ], column_config={
            "Historical WACC value": st.column_config.NumberColumn(
                "Historical WACC · USD/basic share", format="$%.2f"
            ),
            "Proposed WACC value": st.column_config.NumberColumn(
                "Proposed WACC · USD/basic share", format="$%.2f"
            ),
        }, hide_index=True, use_container_width=True)
        st.write(f"Hypothetical Walmart repricing: **{review['walmart_repricing']:.4%}**")
        vintages = corporate["proposed_wacc_unknown_release_vintages"]
        if vintages:
            st.caption("Proposed sensitivity inputs with unverified release vintages: " + ", ".join(vintages))
    else:
        st.info("Corporate valuation evidence is unavailable for this review.")
    holding = review["holdings"]
    if holding:
        with st.expander("Verified historical holdings evidence"):
            st.markdown(
                f"**Walmart in VT:** {holding['calculated_weight']['value']:.6%} of fund net assets. "
                f"Reported Walmart holding value: ${holding['holding_market_value']['value']:,} thousand. "
                f"Reported fund net assets: ${holding['fund_net_assets']['value']:,} thousand."
            )
            st.write(
                f"Observed {holding['observation_date']} ({review['holdings_age_days']} days old at cutoff) · "
                f"public {holding['public_availability_date']} · retrieved {holding['retrieval_date']} UTC"
            )
            st.markdown(f"[SEC holdings schedule]({holding['source_url']})")
    if review["portfolios"]:
        st.subheader("Portfolio stress comparison")
        st.caption(f"Dollar impacts use the {usd_or_dash(review['portfolio_case_value_usd'])} case portfolio.")
        st.dataframe([
            {
                "Portfolio": portfolio_label(row["name"]),
                "Broad equity": percent_or_dash(row.get("broad_equity_return")),
                "Combined return": percent_or_dash(row.get("combined_return")),
                "Combined loss": usd_or_dash(row.get("combined_loss_usd")),
                "Walmart overlay loss": usd_or_dash(row.get("incremental_walmart_loss_usd")),
            }
            for row in review["portfolios"]
        ], hide_index=True, use_container_width=True)
        with st.expander("Allocations, look-through exposure and isolated Walmart loss"):
            st.dataframe([
                {
                    "Portfolio": portfolio_label(row["name"]),
                    "Allocation": format_weights(row["weights"]),
                    "Walmart exposure": f"{row['walmart_exposure']:.4%}" if "walmart_exposure" in row else "—",
                    "Isolated Walmart (bp)": f"{row['isolated_walmart_return'] * 10000:.2f}"
                    if "isolated_walmart_return" in row else "—",
                    "Isolated Walmart loss": usd_or_dash(row.get("isolated_walmart_loss_usd")),
                }
                for row in review["portfolios"]
            ], hide_index=True, use_container_width=True)
    with st.expander("Integrated review limitations"):
        for note in review["limitations"]:
            st.write(f"- {note}")
    st.download_button(
        "Download integrated review JSON", data=export_review(review),
        file_name="integrated_review.json", mime="application/json",
    )


def render_meridian_review(result: dict, mandate: dict) -> None:
    objective_label = cpi_objective_label(mandate["objective"]["real_return_spread"])
    st.header("Meridian mandate and portfolio comparisons")
    st.write(
        "Meridian seeks CPI + 4% annually after costs over rolling five-year periods. "
        f"The configured {objective_label} expected-return hurdle is a model feasibility proxy."
    )
    output_path = PROJECT_ROOT / "outputs" / "phase2_results.md"
    if output_path.exists():
        st.download_button(
            "Download archived Meridian portfolio results",
            data=output_path.read_text(encoding="utf-8"),
            file_name="phase2_results.md",
            mime="text/markdown",
        )

    st.subheader("Decision-date data and provenance")
    signal = result["dgs10_signal"]
    st.subheader("DGS10 point-in-time signal")
    if signal["available"]:
        st.metric("10-year Treasury yield", f"{signal['value_percent']:.2f}%")
        st.write(f"Observation: {signal['observation_date']} · Available: {signal['availability_date']} · Decision date: {signal['decision_date']}")
        st.write(signal["interpretation"])
        st.caption(signal["action"])
    else:
        st.warning(signal["interpretation"])
    cards = st.columns(4)
    cards[0].metric("Market data as of", result["market_data_as_of"])
    cards[1].metric("Monthly return observations", result["monthly_return_observations"])
    cards[2].metric("CPI-U inflation (BLS)", f"{result['cpi_yoy']:.4%}")
    cards[3].metric(f"{objective_label} target", f"{result['provisional_after_cost_hurdle']:.4%}")
    cpi = result["stress_matrix"]["return_hurdle_cpi"]
    st.write(
        "**Prices:** Yahoo Finance daily adjusted close (USD, split- and distribution-adjusted), "
        "transformed to aligned calendar-month-end observations. **Window:** 2021-10-29 through "
        f"{result['market_data_as_of']} ({result['monthly_return_observations']} monthly returns). "
        "**Aligned price-panel missing values:** 0."
    )
    st.info(
        f"**CPI input:** BLS archived August 2026 CPI-U release, not seasonally adjusted. "
        f"{cpi['prior_observation_date']} = {cpi['prior_year_value']:.3f}; "
        f"{cpi['current_observation_date']} = {cpi['current_value']:.3f}. The release was "
        f"available {cpi['current_availability_date']}, before the {cpi['decision_date']} "
        "decision boundary. This is verified BLS release evidence, not an ALFRED API vintage. "
        f"Source: {cpi['source_url']}"
    )

    st.subheader("Portfolio comparison")
    rows = []
    allocation_rows = []
    gross_risk_rows = []
    net_risk_rows = []
    optimization = result["optimization"]
    for portfolio in result["portfolios"]:
        label = portfolio_label(portfolio["name"])
        allocation_rows.extend(
            {"Portfolio": label, "Asset": ticker, "Weight": portfolio["weights"][ticker]}
            for ticker in TICKERS
        )
        gross_risk_rows.append({
            "Portfolio": label,
            "Annualized volatility": portfolio["annual_volatility"],
            "Annualized expected return": portfolio["annual_expected_return"],
        })
        net_risk_rows.append({
            "Portfolio": label,
            "Annualized volatility": portfolio["annual_volatility"],
            "Annualized expected return": portfolio["illustrative_net_expected_return"],
        })
        model_status = (
            "Provisionally feasible (optimizer)"
            if portfolio["kind"] == "provisional_model_portfolio" and optimization["provisional_feasible_on_supported_model_inputs"]
            else "Reference portfolio"
        )
        rows.append(
            {
                "Portfolio": label,
                **{ticker: pct(portfolio["weights"][ticker]) for ticker in TICKERS},
                "Gross expected return": pct(portfolio["annual_expected_return"]),
                "Illustrative after-cost expected return": pct(portfolio["illustrative_net_expected_return"]),
                "Annualized volatility": pct(portfolio["annual_volatility"]),
                "Reserve": pct(portfolio["reserve_allocation"]),
                "Illustrative turnover": pct(
                    portfolio["illustrative_turnover_from_equal_weight"]
                ),
                "Illustrative cost": pct(portfolio["illustrative_transaction_cost_rate"]),
                "Liquidity": portfolio["liquidity_status"],
                "Modeled construction status": model_status,
                "Full mandate compliance verified": portfolio["verified_mandate_feasible"],
            }
        )
    st.dataframe(rows, use_container_width=True, hide_index=True)
    st.caption("Gross expected returns are annualized arithmetic historical estimates. The after-cost figure deducts one illustrative rebalance cost from a hypothetical equal-weight starting portfolio; it is not an observed or recurring Meridian cost estimate.")
    chart_left, chart_right = st.columns(2)
    with chart_left:
        st.markdown("**Asset allocation by portfolio**")
        allocation_chart = (
            alt.Chart(alt.Data(values=allocation_rows))
            .mark_bar()
            .encode(
                x=alt.X("Portfolio:N", sort=["Equal Weight", "60/40 Benchmark", "Optimized"], title=None),
                y=alt.Y("Weight:Q", stack="zero", axis=alt.Axis(format=".0%", title="Allocation")),
                color=alt.Color("Asset:N", title="Asset"),
                tooltip=[
                    alt.Tooltip("Portfolio:N"),
                    alt.Tooltip("Asset:N"),
                    alt.Tooltip("Weight:Q", format=".1%"),
                ],
            )
        )
        st.altair_chart(allocation_chart, use_container_width=True)
    with chart_right:
        st.markdown("**Gross risk-return comparison**")
        gross_chart = (
            alt.Chart(alt.Data(values=gross_risk_rows))
            .mark_circle(size=130)
            .encode(
                x=alt.X("Annualized volatility:Q", axis=alt.Axis(format=".0%", title="Annualized volatility")),
                y=alt.Y("Annualized expected return:Q", axis=alt.Axis(format=".0%", title="Gross expected return")),
                color=alt.Color("Portfolio:N", sort=["Equal Weight", "60/40 Benchmark", "Optimized"]),
                tooltip=["Portfolio:N", alt.Tooltip("Annualized volatility:Q", format=".2%"), alt.Tooltip("Annualized expected return:Q", format=".2%")],
            )
        )
        st.altair_chart(gross_chart, use_container_width=True)
    st.markdown("**Illustrative after-cost risk-return comparison**")
    net_points = (
        alt.Chart(alt.Data(values=net_risk_rows))
        .mark_circle(size=130)
        .encode(
            x=alt.X("Annualized volatility:Q", axis=alt.Axis(format=".0%", title="Annualized volatility")),
            y=alt.Y("Annualized expected return:Q", axis=alt.Axis(format=".0%", title="Illustrative after-cost expected return")),
            color=alt.Color("Portfolio:N", sort=["Equal Weight", "60/40 Benchmark", "Optimized"]),
            tooltip=["Portfolio:N", alt.Tooltip("Annualized volatility:Q", format=".2%"), alt.Tooltip("Annualized expected return:Q", format=".2%")],
        )
    )
    target_value = result["provisional_after_cost_hurdle"]
    target_data = [{"target": target_value, "label": f"{objective_label} return target ({target_value:.2%})"}]
    target_rule = alt.Chart(alt.Data(values=target_data)).mark_rule(color="#a33", strokeDash=[6, 4]).encode(
        y=alt.Y("target:Q", axis=alt.Axis(format=".0%"))
    )
    target_label = alt.Chart(alt.Data(values=target_data)).mark_text(
        align="left", baseline="bottom", dx=8, dy=-5, color="#a33"
    ).encode(y="target:Q", x=alt.value(8), text="label:N")
    st.altair_chart(net_points + target_rule + target_label, use_container_width=True)
    st.caption(f"Dashed reference line: {objective_label} expected-return target = {target_value:.4%}.")

    st.subheader("Rule-by-rule mandate assessment")
    st.caption("A feasible model portfolio is not the same as verified full mandate compliance. Unknown or unverified evidence remains NOT_TESTABLE or UNRESOLVED in the rule results below.")
    portfolio_options = {
        portfolio_label(item["name"]): item["name"] for item in result["portfolios"]
    }
    selected_label = st.selectbox("Portfolio", list(portfolio_options))
    selected = portfolio_options[selected_label]
    portfolio = next(item for item in result["portfolios"] if item["name"] == selected)
    verdict_rows = [
        {
            "Rule": rule["label"],
            "Verdict": rule["status"],
            "Measured": rule["measured_value"],
            "Limit": rule["limit_value"],
            "Units": rule["units"],
            "Explanation": rule["explanation"],
        }
        for rule in portfolio["rules"]
    ]
    st.dataframe(verdict_rows, use_container_width=True, hide_index=True)

    st.subheader("Modeled feasibility and evidence status")
    if optimization["provisional_feasible_on_supported_model_inputs"]:
        st.success(
            f"The constrained optimizer is feasible on supported model inputs: a 1% grid portfolio was found after evaluating "
            f"{optimization['combinations_evaluated']:,} long-only combinations."
        )
    else:
        st.error(f"No feasible portfolio: {optimization['reason']}")
    st.write("**Enforced:** " + "; ".join(optimization["constraints_enforced"]))
    st.write(
        "**Not claimed as verified:** "
        + "; ".join(optimization["constraints_not_claimed_as_verified"])
    )
    st.error("Verified full mandate compliance: NO. Model feasibility does not establish actual turnover, five-day liquidity, issuer treatment/exposure, actual transaction costs, or S9 compliance.")
    stop = optimization["hypothetical_turnover_cap_stop_condition"]
    st.subheader("Hypothetical turnover-cap stop condition")
    st.write(f"**Starting holdings:** {stop['starting_holdings']}")
    if stop["feasible"]:
        st.success("The hypothetical starting portfolio can meet the modeled constraints.")
    else:
        st.error(
            f"No portfolio meets both the {stop['maximum_turnover']:.0%} hypothetical turnover "
            f"cap and the {stop['return_hurdle']:.2%} provisional hurdle. The best net return "
            f"is {stop['maximum_net_expected_return']:.2%}, a {stop['return_shortfall']:.2%} shortfall."
        )
    st.caption(
        "This is a sensitivity using hypothetical equal-weight holdings, not evidence about "
        "actual Meridian turnover. Actual holdings remain unavailable."
    )

    st.subheader("Remaining limitations")
    for limitation in result["limitations"]:
        st.write(f"- {limitation}")

    st.subheader("Stress-test scenario analysis")
    st.caption(
        f"Stress calculations use market observations through "
        f"{result['stress_matrix']['market_data_as_of']} ({result['stress_matrix']['market_return_observations']} monthly returns), "
        f"under the historical decision cutoff {result['stress_matrix']['decision_date']}. "
        "The DGS10 row is historical validation evidence, not a current quote."
    )
    stress_rows = result["stress_matrix"]["scenarios"]
    selected_stress = st.multiselect("Scenarios", [row["scenario"] for row in stress_rows], default=[row["scenario"] for row in stress_rows])
    stress_table_rows = [
        {
            "Scenario": row["scenario"],
            "Type": row["category"],
            "Estimation window": row["window"],
            "Status": row["status"],
            "Weights": format_weights(row["weights"]),
            "Gross return": percent_or_dash(row["annual_expected_return"]),
            "Net return": percent_or_dash(row["net_expected_return"]),
            "Volatility": percent_or_dash(row["annual_volatility"]),
            "Turnover": percent_or_dash(row["turnover"]),
            "Cost": percent_or_dash(row["cost_rate"]),
            "Modeled feasible": row["feasible"],
            "Rule verdicts": format_rule_verdicts(row["mandate_verdicts"]),
        }
        for row in stress_rows
        if row["scenario"] in selected_stress
    ]
    st.dataframe(stress_table_rows, use_container_width=True, hide_index=True)
    comparison_rows = []
    for scenario in stress_rows:
        if scenario["scenario"] not in selected_stress:
            continue
        for item in scenario["portfolio_comparisons"]:
            comparison_rows.append({
                "Scenario": scenario["scenario"],
                "Portfolio": portfolio_label(item["portfolio"]),
                "Weights": format_weights(item["weights"]),
                "Gross return": percent_or_dash(item["annual_expected_return"]),
                "Net return": percent_or_dash(item["net_expected_return"]),
                "Volatility": percent_or_dash(item["annual_volatility"]),
                "Turnover from hypothetical equal weight": percent_or_dash(item["turnover_from_hypothetical_equal_weight"]),
                "Cost": percent_or_dash(item["cost_rate"]),
                "Modeled feasible": item["optimizer_feasible"],
                "Mandate verdicts": format_rule_verdicts(item["mandate_verdicts"]),
            })
    st.dataframe(comparison_rows, use_container_width=True, hide_index=True)

    st.subheader("Investment decision framework")
    decision = result["decision_support"]
    decision_output_path = PROJECT_ROOT / "outputs" / "phase4a_decision_support.md"
    if decision_output_path.exists():
        st.download_button(
            "Download archived Meridian decision-support report",
            data=decision_output_path.read_text(encoding="utf-8"),
            file_name="phase4a_decision_support.md",
            mime="text/markdown",
        )
    st.caption(f"Archived standalone Meridian disposition: {decision['candidate_disposition_for_student_review']}.")
    cpi_status = decision["point_in_time_cpi"]
    if cpi_status["admissible_for_stress_decision"]:
        st.info(
            f"{objective_label} objective inputs are point-in-time admissible for {cpi_status['decision_date']}: "
            f"August 2025/2026 CPI-U observations were both available {cpi_status['current_cpi_availability_date']}. "
            f"Inflation: {cpi_status['inflation_rate']:.4%}; modeled target: {cpi_status['modeled_hurdle_used']:.4%}. "
            "BLS release evidence is used; no ALFRED API vintage is claimed."
        )
    else:
        st.error(
            f"STOP: CPI inputs are not point-in-time admissible for {cpi_status['decision_date']}. "
            "Do not interpret scenario feasibility as decision-date feasibility."
        )
    st.write("**Full window versus 36 months:**")
    window_rows = []
    for group in decision["portfolio_comparisons"]:
        for item in group["portfolios"]:
            window_rows.append({"Estimation window": group["scenario"], "Portfolio": portfolio_label(item["portfolio"]), "Weights": format_weights(item["weights"]), "Gross expected return": percent_or_dash(item["annual_expected_return"]), "Illustrative after-cost expected return": percent_or_dash(item["net_expected_return"]), "Volatility": percent_or_dash(item["annual_volatility"]), "Mandate verdicts": format_rule_verdicts(item["mandate_verdicts"])})
    st.dataframe(window_rows, use_container_width=True, hide_index=True)
    st.write("**Model-feasible stress envelope (diagnostic only):**")
    envelope = decision["modeled_feasible_stress_envelope"]
    st.dataframe([{"Ticker": ticker, "Minimum allocation": percent_or_dash(bounds["minimum"]), "Maximum allocation": percent_or_dash(bounds["maximum"])} for ticker,bounds in envelope["weights_by_ticker"].items()], use_container_width=True, hide_index=True)
    st.caption("Not an authorization range. Full-window versus 36-month estimates change the BIL allocation materially, and critical mandate evidence remains incomplete.")
    with st.expander("Decision rules and evidence requirements"):
        st.dataframe([{"Outcome": row["outcome"], "Decision rule": row["rule"]} for row in decision["decision_framework"]], use_container_width=True, hide_index=True)
        st.dataframe([{"Requirement": row["requirement"], "Status": row["status"], "Evidence and next requirement": row["available_evidence"] + " Needed: " + row["needed"], "Sources": ", ".join(source["title"] + ": " + source.get("url", source.get("repository_path", "")) for source in row["sources"])} for row in decision["evidence_requirements"]], use_container_width=True, hide_index=True)
    st.write("**Monitoring triggers and stop conditions**")
    st.dataframe([{"Trigger": row["trigger"], "Response": row["response"]} for row in decision["monitoring_triggers_and_stop_conditions"]], use_container_width=True, hide_index=True)
    st.write("**Decisions requiring your or the committee's approval**")
    for item in decision["committee_decisions_requested"]:
        st.write(f"- {item}")
    st.write("**Conditions that would change the current disposition**")
    st.dataframe([{"Current outcome": row["current_outcome"], "Change to": row["change_to"], "Condition": row["condition"]} for row in decision["reversal_conditions"]], use_container_width=True, hide_index=True)


def main() -> None:
    st.set_page_config(page_title=APP_TITLE, layout="wide")
    result, integrated_review = analysis()
    st.title(APP_TITLE)
    st.caption(
        "OpenAI Codex assisted with the build. Purdue GenAI Studio assists with evidence review. "
        "The student owns the analysis and decision. Educational use only. This is not investment advice."
    )
    mandate = load_mandate(PROJECT_ROOT / "config" / "mandate.json")
    render_committee_summary(integrated_review, mandate)
    integrated, meridian, evidence = st.tabs(
        ["Integrated stress", "Meridian portfolio and mandate", "AI evidence review"]
    )
    with integrated:
        render_integrated_review(integrated_review)
    with meridian:
        render_meridian_review(result, mandate)
    with evidence:
        render_evidence_review(integrated_review, mandate)


if __name__ == "__main__":
    main()
