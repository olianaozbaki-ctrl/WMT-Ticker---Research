# Reuse register

The copied files below matched their sources byte-for-byte at setup. Original paths are relative to the Capstone workspace. The source tree is kept locally under the ignored `Reference/` directory. Planned changes are proposals, with no changes to financial assumptions in Stage 3A.

| Capstone path | Original source | Purpose | Future work |
|---|---|---|---|
| `app.py` | `Reference/Project 2/app.py` | Streamlit entry point and portfolio review UI. | Add a separately labeled integrated risk review when approved. |
| `config/mandate.json` | `Reference/Project 2/config/mandate.json` | Frozen case policy, illustrative costs and model assumptions. | Record approved interpretations, evidence and committee decisions in the capstone. |
| `corporate/walmart/project1_fcff_v2.py` | `Reference/Project 1/project1_fcff_v2.py` | Dependency of V3 and historical FCFF regression. | Retain as a historical baseline and add new validation separately. |
| `corporate/walmart/project1_fcff_v3.py` | `Reference/Project 1/project1_fcff_v3.py` | V3 FCFF, DCF, equity bridge and V2-to-V3 reconciliation. | Expose a validated scenario result to Meridian after financial decisions are approved. |
| `corporate/walmart/walmart_project1_cold_run.py` | `Reference/Project 1/walmart_project1_cold_run.py` | Existing subprocess regression harness for an independent copy. | Preserve the archival harness. Add any capstone regressions outside this suite. |
| `corporate/walmart/walmart_project1_comparables_v3.py` | `Reference/Project 1/walmart_project1_comparables_v3.py` | Peer valuation cross-check. | Retain as a historical baseline and add new validation separately. |
| `corporate/walmart/walmart_project1_equity_bridge_validation.py` | `Reference/Project 1/walmart_project1_equity_bridge_validation.py` | Independent bridge arithmetic and known-answer checks. | Retain as a historical baseline and add new validation separately. |
| `corporate/walmart/walmart_project1_proforma_v2.py` | `Reference/Project 1/walmart_project1_proforma_v2.py` | V2 pro forma required by the V3 reconciliation. | Retain as a historical baseline and add new validation separately. |
| `corporate/walmart/walmart_project1_proforma_v3.py` | `Reference/Project 1/walmart_project1_proforma_v3.py` | V3 statement forecasts, working capital and accounting checks. | Retain as a historical baseline and add new validation separately. |
| `corporate/walmart/walmart_project1_revenue_growth_changed_input_test.py` | `Reference/Project 1/walmart_project1_revenue_growth_changed_input_test.py` | Existing V2 growth regression for baseline reproduction. | Retain as a historical baseline and add new validation separately. |
| `corporate/walmart/walmart_project1_reverse_dcf_v3.py` | `Reference/Project 1/walmart_project1_reverse_dcf_v3.py` | Reverse DCF growth and efficiency sensitivity. | Retain as a historical baseline and add new validation separately. |
| `corporate/walmart/walmart_project1_v3_final_scenarios.py` | `Reference/Project 1/walmart_project1_v3_final_scenarios.py` | Causal V3 downside, base and upside scenario inputs and feasibility checks. | Retain as a historical baseline and add new validation separately. |
| `data/README.md` | `Reference/Project 2/data/README.md` | Data definitions and historical provenance notes. | Preserve the frozen snapshot and record any later approved data as a separate version. |
| `data/cpi_pit_2026-10-05.csv` | `Reference/Project 2/data/cpi_pit_2026-10-05.csv` | Point-in-time BLS CPI values used by the baseline. | Preserve the frozen snapshot and record any later approved data as a separate version. |
| `data/cpi_pit_2026-10-05.json` | `Reference/Project 2/data/cpi_pit_2026-10-05.json` | CPI evidence and availability metadata used by tests. | Preserve the frozen snapshot and record any later approved data as a separate version. |
| `data/cpi_snapshot.csv` | `Reference/Project 2/data/cpi_snapshot.csv` | Legacy CPI snapshot kept for look-ahead regression coverage. | Preserve the frozen snapshot and record any later approved data as a separate version. |
| `data/dgs10_pit.csv` | `Reference/Project 2/data/dgs10_pit.csv` | Frozen DGS10 signal input. | Preserve the frozen snapshot and record any later approved data as a separate version. |
| `data/market_data_provenance.json` | `Reference/Project 2/data/market_data_provenance.json` | Market snapshot source and transformation record. | Preserve the frozen snapshot and record any later approved data as a separate version. |
| `data/prices_monthly.csv` | `Reference/Project 2/data/prices_monthly.csv` | Frozen monthly adjusted-close price panel. | Preserve the frozen snapshot and record any later approved data as a separate version. |
| `data/raw/yahoo_BIL.json` | `Reference/Project 2/data/raw/yahoo_BIL.json` | Archived raw BIL source response for provenance. | Retain archived data. |
| `data/raw/yahoo_IEF.json` | `Reference/Project 2/data/raw/yahoo_IEF.json` | Archived raw IEF source response for provenance. | Retain archived data. |
| `data/raw/yahoo_LQD.json` | `Reference/Project 2/data/raw/yahoo_LQD.json` | Archived raw LQD source response for provenance. | Retain archived data. |
| `data/raw/yahoo_VT.json` | `Reference/Project 2/data/raw/yahoo_VT.json` | Archived raw VT source response for provenance. | Retain archived data. |
| `outputs/phase2_results.json` | `Reference/Project 2/outputs/phase2_results.json` | Frozen output used for downloads or baseline regression evidence. | Preserve as a baseline when adding date-labeled capstone output. |
| `outputs/phase2_results.md` | `Reference/Project 2/outputs/phase2_results.md` | Frozen output used for downloads or baseline regression evidence. | Preserve as a baseline when adding date-labeled capstone output. |
| `outputs/phase4a_decision_support.json` | `Reference/Project 2/outputs/phase4a_decision_support.json` | Frozen output used for downloads or baseline regression evidence. | Preserve as a baseline when adding date-labeled capstone output. |
| `outputs/phase4a_decision_support.md` | `Reference/Project 2/outputs/phase4a_decision_support.md` | Frozen output used for downloads or baseline regression evidence. | Preserve as a baseline when adding date-labeled capstone output. |
| `pyproject.toml` | `Reference/Project 2/pyproject.toml` | Local package metadata and runtime requirements. | Update package metadata if the distribution scope expands. |
| `requirements.txt` | `Reference/Project 2/requirements.txt` | Pinned Streamlit, NumPy and SciPy requirements. | Reconfirm a clean install and capture resolved dependencies. |
| `scripts/fetch_market_data.py` | `Reference/Project 2/scripts/fetch_market_data.py` | Original refresh utility whose source is checked by the data regression suite. | Keep explicit refresh separate from frozen baseline execution. |
| `scripts/generate_phase2_results.py` | `Reference/Project 2/scripts/generate_phase2_results.py` | Regenerates the independent reports and precision evidence. | Add a separate integrated report path after integration is approved. |
| `src/project2_engine/__init__.py` | `Reference/Project 2/src/project2_engine/__init__.py` | Exports Meridian engine interfaces. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/calculations.py` | `Reference/Project 2/src/project2_engine/calculations.py` | Portfolio return, volatility, covariance, turnover and cost formulas. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/config.py` | `Reference/Project 2/src/project2_engine/config.py` | Mandate load and validation. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/data.py` | `Reference/Project 2/src/project2_engine/data.py` | Frozen market and CPI data loaders and date filtering. | Add holdings availability checks once the integrated input is approved. |
| `src/project2_engine/decision_support.py` | `Reference/Project 2/src/project2_engine/decision_support.py` | Evidence gates and Markdown decision report. | Consume valid joint scenario results and analyst-reviewed evidence. |
| `src/project2_engine/labels.py` | `Reference/Project 2/src/project2_engine/labels.py` | Formats objective and rate labels. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/mandate.py` | `Reference/Project 2/src/project2_engine/mandate.py` | Policy rule verdicts and model feasibility. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/models.py` | `Reference/Project 2/src/project2_engine/models.py` | Shared asset and rule result types. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/optimizer.py` | `Reference/Project 2/src/project2_engine/optimizer.py` | Constrained minimum-volatility and maximum-return searches. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/phase2.py` | `Reference/Project 2/src/project2_engine/phase2.py` | Orchestrates the frozen portfolio baseline. | Pass a shared decision date and integrate the approved portfolio stress path. |
| `src/project2_engine/precision.py` | `Reference/Project 2/src/project2_engine/precision.py` | Grid and continuous optimization comparison. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/signals.py` | `Reference/Project 2/src/project2_engine/signals.py` | Point-in-time DGS10 review signal. | Retain as a baseline unless an approved change requires it. |
| `src/project2_engine/stress.py` | `Reference/Project 2/src/project2_engine/stress.py` | Existing independent portfolio stress families. | Add the approved Walmart overlay and broad equity scenario. |
| `tests/test_app.py` | `Reference/Project 2/tests/test_app.py` | In-process Streamlit rendering, navigation controls and report downloads. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_calculations.py` | `Reference/Project 2/tests/test_calculations.py` | Known-answer return, risk, turnover and cost checks. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_config.py` | `Reference/Project 2/tests/test_config.py` | Mandate configuration and assumptions. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_data.py` | `Reference/Project 2/tests/test_data.py` | Frozen source, vintage and look-ahead controls. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_decision_support.py` | `Reference/Project 2/tests/test_decision_support.py` | Model dispositions, evidence status and report consistency. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_labels.py` | `Reference/Project 2/tests/test_labels.py` | Formatting and configurable objective labels. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_mandate.py` | `Reference/Project 2/tests/test_mandate.py` | Constraints, unknown evidence and rule verdicts. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_optimizer.py` | `Reference/Project 2/tests/test_optimizer.py` | Feasible and infeasible portfolios and turnover constraints. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_phase2.py` | `Reference/Project 2/tests/test_phase2.py` | Portfolio orchestration, archived reports and precision evidence. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_signals.py` | `Reference/Project 2/tests/test_signals.py` | Signal date selection and safe unavailable status. | Retain the independent regression and add new integration coverage separately. |
| `tests/test_stress.py` | `Reference/Project 2/tests/test_stress.py` | Portfolio stress construction and consistency checks. | Retain the independent regression and add new integration coverage separately. |

## Prior-stage evidence

The audit, baseline report, financial design and Stage 1 execution evidence were relocated from the workspace root into `docs/`. Relative reference links in the design were adjusted for that location. The archived report and logs document the paths used when the baseline actually ran. The committed evidence includes the Stage 1 comparison, hash manifests, executed outputs, core runtime and test logs, and the scripts used to produce them. The remaining logs are local diagnostics.

The committed Stage 1 package list redacts one local home-directory path from a pip cache warning. Package versions and execution results are preserved.

## Stage 3B evidence added

| Capstone path | Evidence or source | Purpose and reuse boundary |
|---|---|---|
| `config/corporate_finance.json` | Project 1 V3 conventions, Stage 2 design, and dated SEC, Federal Reserve and Kroll records | Separates observed facts, archival assumptions, the proposed WACC inputs and unresolved fields. The V3 engine still uses the copied baseline inputs. |
| `data/holdings/vt_wmt_2026-07-31.json` | Vanguard SEC N-PORT accession `0000857489-26-000275` | Historical VT look-through input for future integration. Retains filing, retrieval and observation dates, values and weight. |
| `corporate/walmart/evidence.py` | New standalone standard-library diagnostic | Checks evidence units, dates, rate constraints and holdings arithmetic. Reproduces the prior component WACC and computes a pending candidate with a dated proxy capital structure. |
| `corporate/walmart/tests/test_evidence.py` | New known-answer tests and invalid-input cases | Validates the corporate configuration and historical holdings independently of both original engines. |

The 55 files copied in Stage 3A remain byte-identical to their original sources. Validation outputs and regression evidence are in `docs/evidence/stage3b/`.

## Stage 3C integration

| Capstone path | Origin | Stage 3C treatment |
|---|---|---|
| `corporate/walmart/scenario_input.py` | New adapter using original Walmart V3 scenario and FCFF functions and Stage 3B corporate evidence | Passes dated USD-per-basic-share cases and modeled controls to Meridian. Calculates the proposed WACC as a separate discount-only sensitivity with the historical terminal growth. |
| `corporate/walmart/project1_fcff_v2.py`, `project1_fcff_v3.py`, `walmart_project1_v3_final_scenarios.py` | Stage 3A copies from `Reference/Project 1/` | Added package-aware imports and retained direct script imports for the archived cold run. Financial formulas and assumptions are preserved. |
| `src/project2_engine/stress.py`, `decision_support.py` | Stage 3A copies from `Reference/Project 2/src/project2_engine/` | Added the joint equity stress calculation and independent, provisional paper-review disposition. Existing portfolio stress and mandate functions are preserved. |
| `src/project2_engine/integrated.py`, `config/integrated_risk.json` | New integration and Stage 2 design settings | Supply the dated review, configurable provisional shock/trigger/age limit, validation, and shared JSON export. |
| `app.py`, `tests/test_app.py` | Stage 3A copies from `Reference/Project 2/` | Display/export the integrated result and update AppTest for the new download and review status. |
| `tests/test_integrated_review.py`, `scripts/generate_integrated_review.py` | New independent checks and exporter | Exercise attribution and cross-component failures, and write the same JSON as the app. |

The optimizer, four-ETF mandate, Stage 3B historical holdings and original reference files have been preserved. The student-authored locked prediction remains pending.

## Stage 4 Purdue evidence review

| Capstone path | Origin and Stage 4 treatment |
|---|---|
| `src/project2_engine/evidence_review.py` | New Purdue API and manual-review workflow using the Stage 3C review, the Meridian case mandate, the historical SEC filing and the Stage 3B evidence gaps. Output is collected for analyst verification and evidence readiness. |
| `src/project2_engine/evidence_review_ui.py`, `app.py` | New Streamlit review panel added to the existing integrated app. Displays cited evidence and collects explicit analyst dispositions. The deterministic review and exports remain available independently. |
| `tests/test_evidence_review.py` | New schema, transport, workflow and in-process UI tests. Model responses and analyst notes are synthetic test fixtures. |
| `.env.example`, `requirements.txt`, `pyproject.toml` | Blank Purdue credential settings and the HTTP client dependency. Actual credentials are supplied only through the process environment. |
| `docs/validation-and-ai-use.md`, `CAPSTONE_STAGE4_REPORT.md` | Setup, validation procedure, evidence record format, and pending live verification and genuine correction case. |
