# Capstone validation index

All paths are relative to the nested `Capstone Project/` directory on the course review branch.

| Check | Exact entry point | Evidence |
|---|---|---|
| Purdue GenAI component for the manifest | [`evidence_review.py`](../src/project2_engine/evidence_review.py), `request_purdue_review()`; manual fallback `record_manual_review()`; guard `validate_review_response()`; UI `render_evidence_review()` in [`evidence_review_ui.py`](../src/project2_engine/evidence_review_ui.py). | [Stage 5A report](../CAPSTONE_STAGE5A_REPORT.md), [actual accepted manual response and dispositions](evidence/stage5a/live-2026-12-07/purdue-manual-validated.json), and [software test cases](../tests/test_evidence_review.py). The actual record is from the manual route. The failure-path software tests use mocks. |
| Cross-component failure | [`test_integrated_review.py`](../tests/test_integrated_review.py), `IntegratedReviewTests.test_post_cutoff_or_unknown_holdings_availability_blocks_review`. Valid corporate input plus unavailable or post-cutoff holdings blocks the integrated combined result, retaining the broad-only diagnostic. | [Stage 3C report](../CAPSTONE_STAGE3C_REPORT.md), [Stage 6B regression log](evidence/stage6b/app-regression.log). |
| Locked Changed-Input Record | `config/integrated_risk.json` only, `broad_equity_shock` from −0.25 to −0.35 in the disposable case. | [Published lock](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/blob/32d677179edb84bc1be93c8e240bff57d75784b0/Capstone%20Project/docs/validation-and-ai-use.md) · [Post-run results](validation-and-ai-use.md#post-run-results) · [Exact diff](evidence/stage5b/changed-input.diff) · [Executed changed case](evidence/stage5b/changed-review.json) · [Hashes and validation](../CAPSTONE_STAGE5B_REPORT.md). |
| Deterministic default export | [`integrated.py`](../src/project2_engine/integrated.py), `run_integrated_application()` and `export_review()`; [CLI exporter](../scripts/generate_integrated_review.py). | [Frozen baseline](../outputs/integrated_review.json) · [Stage 6B byte comparison](evidence/stage6b/baseline-comparison.log). |
| Personal source verification of Purdue Finding 3 | `HOLDINGS` and `RISK`. Student calculated the reported common-stock look-through and recorded `corrected_open`, with derivative scope and policy interpretation still open. | [Separate Stage 8B source record](finding-3-source-verification.md) · [Original Purdue record](evidence/stage5a/live-2026-12-07/purdue-manual-validated.json). |
| Fresh install and Chrome check | Student ran a fresh ordinary-Terminal install and opened the revised app at `http://127.0.0.1:8503` on December 7, 2026. The dashboard, valuation basis, stress comparison and browser JSON download were confirmed. | [Stage 8A report](../CAPSTONE_STAGE8A_REPORT.md) · [Independent download byte and hash check](evidence/stage8a/browser-download-verification.log). Automated control tests are listed separately below. |
| Stage 9B pinned clean checkout | Student reported a fresh GitHub checkout at `185a656`, clean dependencies, a byte-identical CLI export and passing automated holdings-availability failure test on December 8. All tabs, scenario filtering, browser download and incognito GitHub access were student-observed. | [Stage 9B verification](../CAPSTONE_STAGE8A_REPORT.md#stage-9b-fresh-checkout-verification) |
| Corporate and application regressions | [`test_app.py`](../tests/test_app.py), `StreamlitAppTests.test_app_executes_and_dashboard_controls_are_usable`; [corporate tests](../corporate/walmart/tests/test_evidence.py); [archived Walmart harness](../corporate/walmart/walmart_project1_cold_run.py). | [App and engine](evidence/stage6b/app-regression.log) · [Corporate evidence](evidence/stage6b/corporate-regression.log) · [Legacy Walmart](evidence/stage6b/walmart-legacy.log). The archived harness is prior Project 1 validation. |

## What each check supports

| Evidence type | Exact check | Decision implication |
|---|---|---|
| Known answers | `test_hand_calculated_wacc` and `test_filed_weight_reconciles`; `test_v3_to_meridian_known_answer_and_shared_export` and `test_broad_shock_is_not_applied_twice`. [Corporate tests](../corporate/walmart/tests/test_evidence.py) · [Integrated tests](../tests/test_integrated_review.py) | Reconciles the WACC arithmetic and issuer overlay with the inputs and avoids charging the same loss twice. Financial approval still depends on the inputs. |
| Sensitivity | Historical vs. proposed WACC, 36-month window, and archived −25% to −35% broad shock. [Baseline](../outputs/integrated_review.json) · [Meridian windows](../outputs/phase4a_decision_support.md) · [Locked record](../CAPSTONE_STAGE5B_REPORT.md) | Valuations, modeled weights and losses depend on the assumption or window being varied. The locked case keeps both recommendations unchanged. |
| Failure | `test_post_cutoff_or_unknown_holdings_availability_blocks_review`, `test_nonpositive_or_inconsistent_valuation_blocks_review` and `test_within_trigger_does_not_authorize_funding`. [Integrated tests](../tests/test_integrated_review.py) | Withhold the dependent combined result on bad inputs. Staying inside a provisional trigger does not confer investment authority. |
| AI safeguards | `test_unknown_repeated_and_missing_evidence_ids_are_rejected`, `test_json_escaped_credential_is_discarded_before_export` and `test_unreviewed_open_material_and_correction_gate`. [AI tests](../tests/test_evidence_review.py) · [Actual Purdue review](evidence/stage5a/live-2026-12-07/purdue-manual-validated.json) | Validation and disposition affect readiness. The archived genuine review had unresolved material findings. The mock tests establish software behavior and the separate Finding 3 check establishes the student's source work. |
| Cold run | Archived Walmart commands, Stage 6B tests, isolated Stage 8A AppTest, and student Chrome download matching the frozen baseline. [Stage 6B](../CAPSTONE_STAGE6B_REPORT.md) · [Stage 8A and pinned recording preflight](../CAPSTONE_STAGE8A_REPORT.md#clean-installation-and-browser-launch) | Reproducibility is supported by retained execution evidence. The student subsequently reported a successful fresh checkout at the pinned revision. Browser interactions beyond the reported checks remain unverified. |

The AI-off exception remains student-reported. Preserve the original prediction and result together with the scope and authorship disclosures. [Locked record](validation-and-ai-use.md#locked-changed-input-record)

From the nested directory with requirements installed:

```sh
PYTHONPATH=src .venv/bin/python -B -m unittest discover -s tests -p 'test*.py' -v
.venv/bin/python -B -m unittest discover -s corporate/walmart/tests -p 'test*.py' -v
PYTHONPATH=src .venv/bin/python -B -m unittest discover -s tests -p test_integrated_review.py -k post_cutoff -v
```

The last command demonstrates the existing cross-component test. It does not execute the locked changed-input scenario.
