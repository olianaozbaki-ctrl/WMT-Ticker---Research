# FIN 43900 Capstone — Initial audit

## Status and recommendation

**Verified by static inspection:** The recovered `Reference/Project 1/project1_fcff_v2.py` and `project1_fcff_v3.py` both match their archived SHA-256 hashes. The V2/V3 import chain and all seven archived cold-run command files are present. The recovered original `project1_fcff.py` has no archived hash in the available Project 1 evidence. It imports the missing `walmart_proforma.py`, which blocks the original FCFF CLI and the legacy WACC sensitivity. Project 2's app, engine, frozen inputs, dependency declarations, tests, and historical outputs are present.

**Recommendation:** Reuse Meridian's Streamlit app and portfolio engine. Use the V3 downside valuation as an input to a Meridian portfolio stress based on Walmart's indirect weight through VT. Retain the four-ETF universe.

**Verification boundary:** This audit reviewed source, file presence, SHA-256 digests, archived evidence, and the official brief reviewed during the initial audit. No reference files were modified. No software was installed, no model or test was executed, and no integration was implemented. All reported financial results come from archived project evidence. Independent clean-environment runs and source-data validation remain pending. The rendered GitHub brief failed to load during the initial audit, and the official raw Markdown was accessible. [Official capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

## 1. Project 1 recovery and compatibility

| File under `Reference/Project 1/` | Current SHA-256 | Archival comparison |
|---|---|---|
| `project1_fcff.py` | `8b5c4395bc9bfed37fb9400e73d21a8aed68bdaacc1b7b4353ff49bd1acffedf` | No archived digest located. Historical notes independently corroborate its `walmart_proforma` import, while byte-for-byte identity remains unverified. |
| `project1_fcff_v2.py` | `57db30adc4859211660c5fb1caed7d0b0f1a55a3892188e790a3394b4eab7541` | Exact match to both entries in `Walmart_Project1_Cold_Run.log`. |
| `project1_fcff_v3.py` | `8c44a40f481b2facd713d0487371498f0241114cf416636e32215b6dfab20c12` | Exact match to both entries in `Walmart_Project1_Cold_Run.log`. |

The V3 file implements a five-year, end-of-year discounted FCFF model with Gordon-growth terminal value and an enterprise-to-equity bridge. `forecast()` calls the V3 pro forma and returns rows, inputs, and accounting checks. `fcff_schedule()` calculates operating tax on positive EBIT, then uses NOPAT plus depreciation less cash capex, finance-lease additions, and the increase in operating working capital. `value()` discounts the schedule, adds terminal value, applies bridge items, and divides by the provisional basic share count. `diagnostic_case()` suppresses base valuation when the statement checks are invalid. `reconciliation()` reports successive V2-to-V3 changes.

| Dependency or caller under `Reference/Project 1/` | Verified static compatibility |
|---|---|
| Python standard library | Direct standard-library imports are `copy` and `typing`, plus postponed annotations. The archive used Python 3.12.5. Use that version for historical reproduction. |
| `walmart_project1_proforma_v3.py` | Present. Provides `BASE_INPUTS`, `YEARS`, `build_projection()`, `accounting_check_summary()`, the cash tax rate, and projection fields used by the schedule. |
| `project1_fcff_v2.py` | Present and imported unconditionally by V3. Provides the expected `diagnostic_case()` and bridge constants. Its only local import is the present `walmart_project1_proforma_v2.py`, which provides the expected `BASE_INPUTS`, `build_projection()`, `assert_balanced()`, and `accounting_check_summary()`. |
| `walmart_project1_v3_final_scenarios.py` | Its calls to `fcff_schedule()` and `value()`, result keys, discount assumptions, and tolerance constant match the recovered source. |
| `walmart_project1_reverse_dcf_v3.py` | Its calls to `forecast()`, `fcff_schedule()`, `value()`, `diagnostic_case()`, and `dcf_check_summary()` match. |
| `walmart_project1_comparables_v3.py` | The bridge and basic-share constants are present, as are the diagnostic and DCF check functions used for the base comparison. |

### Complete dependency check

All 15 Python files parsed successfully as source text. The audit inspected their imports and file operations without importing or executing the scripts. Standard-library dependencies cover all imports other than the local modules below. No third-party package, external data file, network access, or credential was found on the inspected model paths. Forecast assumptions and input figures are embedded in source.

| Script(s) under `Reference/Project 1/` | Direct local dependencies and status |
|---|---|
| `project1_fcff.py` | **Missing `walmart_proforma.py`**. Requires its `BASE_INPUTS`, `build_projection()`, and `assert_balanced()`. The present `walmart_project1_proforma.py` has a different import name. Archive notes report matching inputs at the time, but current equivalence cannot be checked without the original module. |
| `walmart_project1_wacc_scenarios.py` | Direct dependencies `project1_fcff.py` and `walmart_project1_proforma.py` are present. Blocked transitively by `walmart_proforma.py`. |
| `project1_fcff_v2.py` | `walmart_project1_proforma_v2.py`, present. |
| `project1_fcff_v3.py` | `project1_fcff_v2.py` and `walmart_project1_proforma_v3.py`, present. |
| `walmart_project1_v2_scenarios.py`, `walmart_project1_revenue_growth_changed_input_test.py` | `project1_fcff_v2.py` and `walmart_project1_proforma_v2.py`, present. |
| `walmart_project1_v3_final_scenarios.py`, `walmart_project1_reverse_dcf_v3.py` | `project1_fcff_v3.py` and `walmart_project1_proforma_v3.py`, present. |
| `walmart_project1_comparables_v3.py` | `project1_fcff_v3.py`, present. |
| `walmart_project1_proforma.py`, `walmart_project1_proforma_v2.py`, `walmart_project1_proforma_v3.py`, `walmart_project1_wacc.py`, `walmart_project1_equity_bridge_validation.py` | No local imports. |
| `walmart_project1_cold_run.py` | No local imports. All seven subprocess script paths and 23 protected file paths exist. Reads protected files for hashing and writes `Walmart_Project1_Cold_Run.log`. The legacy original FCFF and WACC sensitivity are outside its command list. |

**Other absences:** The evidence manifest also references `Walmart_Week_1_Lab_Checkout.md` and `README_Project1_FCFF.md`, which are absent historical documents. Original submission PDFs, video/transcript records, and the Brightspace receipt remain absent or unverified per the Project 1 checklist. These do not affect the inspected runtime paths.

## 2. Python inventory and reuse

### Project 1 — paths relative to `Reference/Project 1/`

| File | Purpose and reuse |
|---|---|
| `project1_fcff_v3.py` | Restored FCFF schedule, DCF, equity bridge, controls, and historical reconciliation. Reuse `forecast()`, `fcff_schedule()`, and `value()` after independent runtime verification. |
| `project1_fcff.py` | Original FCFF and DCF. Present, with the legacy pro forma import unresolved. |
| `project1_fcff_v2.py` | Historical V2 FCFF and DCF, now restored. Supplies the V3 reconciliation and V2 scenario and test paths. |
| `walmart_project1_proforma_v3.py` | FY2027–FY2031 operating and financing projections. Reuse `build_projection()`, `operating_nwc()`, `accounting_check_summary()`, and `assert_balanced()`. |
| `walmart_project1_v3_final_scenarios.py` | Causal downside/base/upside operating cases and financing/DCF checks. Reuse `scenario_inputs()` and `run_scenario()`. It can compute a mechanical value for a financing-infeasible case, so export the feasibility flag with the result. |
| `walmart_project1_reverse_dcf_v3.py` | Solves for growth or operating efficiency consistent with the archived reference price. Use as a diagnostic. |
| `walmart_project1_comparables_v3.py` | Target/Costco multiples and implied Walmart values. Use as supporting triangulation. |
| `walmart_project1_equity_bridge_validation.py` | Standalone synthetic known answer and reported-value bridge arithmetic check. |
| `walmart_project1_wacc.py` | Standalone fixed-input WACC calculation. Reuse the method after reviewing the inputs. |
| `walmart_project1_wacc_scenarios.py` | Legacy sensitivity runner blocked by the original FCFF module's `walmart_proforma.py` dependency. |
| `walmart_project1_proforma.py` | Earliest operating model, embedded valuation, and sensitivity analysis. Historical comparator. |
| `walmart_project1_proforma_v2.py` | Intermediate operating model and accounting checks. Historical comparator. |
| `walmart_project1_v2_scenarios.py` | Historical operating and financing scenarios, requiring `project1_fcff_v2.py`. |
| `walmart_project1_revenue_growth_changed_input_test.py` | Historical V2 one-percentage-point revenue-growth regression, requiring `project1_fcff_v2.py`. |
| `walmart_project1_cold_run.py` | Runs seven components in clean subprocesses, checks file hashes, and rewrites the cold-run log. Its hash snapshot skips files missing both before and after. The capstone harness should explicitly check that all required files exist. |

### Project 2 — paths relative to `Reference/Project 2/`

| File | Purpose and reuse |
|---|---|
| `app.py` | Streamlit entry point. Computes the analysis and displays allocations, rule verdicts, stress results, and decision support. |
| `src/project2_engine/phase2.py` | `run_phase2()` coordinates baseline portfolios, optimization, stress cases, and decision support. |
| `src/project2_engine/calculations.py` | Weighted return, covariance-based variance and volatility, one-way turnover, trading costs and net return. |
| `src/project2_engine/optimizer.py` | Long-only, fully invested minimum-volatility and maximum-net-return grid searches, with explicit infeasibility. |
| `src/project2_engine/precision.py` | Grid precision checks against a SciPy continuous solver. |
| `src/project2_engine/data.py` | Loads adjusted monthly prices and point-in-time CPI, filters by date, and estimates returns and covariance. |
| `src/project2_engine/signals.py` | Loads the latest DGS10 observation available at the decision date. Reuse the availability-check pattern. |
| `src/project2_engine/stress.py` | Portfolio stresses and alternative estimation windows. Proposed consumer of the WMT exposure stress. |
| `src/project2_engine/config.py` | Loads and validates `config/mandate.json`. |
| `src/project2_engine/mandate.py` | Rule-by-rule policy verdicts and evidence status. |
| `src/project2_engine/decision_support.py` | Evidence-gated committee dispositions and Markdown rendering. |
| `src/project2_engine/models.py` | Shared asset, status, and rule result types. |
| `src/project2_engine/labels.py` | Percentage-point formatting and configured CPI-spread labels. |
| `src/project2_engine/__init__.py` | Public engine exports. |
| `scripts/fetch_market_data.py` | Explicit market-data refresh and provenance writer. |
| `scripts/generate_phase2_results.py` | Writes Phase 2 and Phase 4A reports and adds precision validation. |

The 11 remaining Meridian Python sources are the tests in Section 5. The app's frozen input files are present: `config/mandate.json`, `data/prices_monthly.csv`, `data/market_data_provenance.json`, `data/cpi_pit_2026-10-05.csv`, and `data/dgs10_pit.csv`. The corresponding BLS CPI provenance, archived Yahoo responses under `data/raw/`, and saved reports under `outputs/` are present. Static inspection found no missing input on the frozen run path. An independent launch and regeneration on this workspace copy remain untested. The partner record confirms a historical launch and notes that exact install commands were not captured.

## 3. Independent reproduction commands

These are commands for a later authorized verification run. Start each block from the main Capstone Project directory. Use disposable copies for runs that write output. Neither project needs the other project's directory, a live market refresh, or an API key for its historical reproduction.

### Project 1 — Walmart

Use CPython 3.12.5 to match `Walmart_Project1_Cold_Run.log`. No pip dependencies are declared for the inspected scripts. The FCFF layers are local Python modules. The standalone checks below use the current source set and print to stdout. `-B` disables bytecode writes.

```sh
cd "Reference/Project 1"
python3 --version
python3 -B walmart_project1_proforma_v3.py
python3 -B walmart_project1_equity_bridge_validation.py
python3 -B walmart_project1_wacc.py
```

The V2/V3 dependency paths are present. For later runtime verification, run these from the **Project 1 directory**:

```sh
python3 -B project1_fcff_v2.py
python3 -B project1_fcff_v3.py
python3 -B walmart_project1_v2_scenarios.py
python3 -B walmart_project1_v3_final_scenarios.py
python3 -B walmart_project1_reverse_dcf_v3.py
python3 -B walmart_project1_comparables_v3.py
python3 -B walmart_project1_revenue_growth_changed_input_test.py
```

For the complete archived seven-command suite, run `python3 -B walmart_project1_cold_run.py` from the Project 1 directory in a disposable copy. It rewrites `Walmart_Project1_Cold_Run.log`. All required paths for this suite are present. Results are untested in the current copy. For separate legacy reproduction, recover `walmart_proforma.py`, then run `python3 -B project1_fcff.py` and `python3 -B walmart_project1_wacc_scenarios.py`. The archived cold run is evidence of an earlier execution. Verify later results against the archived V3 base, scenario, reverse-DCF, and bridge outputs with documented tolerances.

### Project 2 — Meridian

`requirements.txt` and `pyproject.toml` declare Streamlit 1.32.0, NumPy 1.26.4, and SciPy 1.13.1. Project metadata sets Python >=3.10. Choose CPython 3.12 for the initial reproduction attempt. The exact clean environment remains unverified. Use a fresh virtual environment in a disposable Project 2 copy. With `PYTHONPATH=src`, the local package can be imported directly. The README's optional editable installation uses `python -m pip install -e .` and the declared setuptools >=68 build requirement.

```sh
cd "Reference/Project 2"
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
PYTHONPATH=src python -B -m unittest discover -s tests -p 'test*.py' -v
PYTHONPATH=src python -B -m streamlit run app.py --server.fileWatcherType poll
```

Stop Streamlit before running the separate output regeneration step, or use a second shell with the same environment. From the Project 2 directory in the disposable copy:

```sh
source .venv/bin/activate
PYTHONPATH=src python -B scripts/generate_phase2_results.py
```

The generator writes `outputs/phase2_results.json`, `outputs/phase2_results.md`, `outputs/phase4a_decision_support.json`, and `outputs/phase4a_decision_support.md`. Some tests inspect saved artifacts, so keep the archived outputs in the copy for the baseline run and repeat the suite after regeneration. Compare financial inputs, as-of dates, numbers, rule verdicts, and recommendation across generated outputs and the app. Skip the network refresh for the frozen baseline. `scripts/run_locked_test.sh` is specific to the old commit and repository layout and temporarily changes inputs and outputs. Its preserved record is a process template for the capstone.

## 4. Financial and technical corrections

| Verified finding or archived result | Recommended capstone correction |
|---|---|
| Walmart V3 uses 7.00% WACC and 2.50% growth. Archived base is $36.78 per August 26 basic share, with about 82% of EV from terminal value. The reference quote is $110.53 on September 23, 2026. | Reconcile quote and split basis, share count/dilution, valuation timing and input availability. Support WACC with dated premium, beta, leverage, debt cost, and tax evidence. Show WACC/growth sensitivity and test terminal reinvestment consistency. |
| The bridge uses July 31 cash ($11,529M), debt proxy ($47,746M) and finance leases ($6,832M). NCI and nonoperating investment values default to zero with their amounts unresolved. | Validate excess cash, debt and lease treatment, NCI, investments, and consistency between EBIT, FCFF and the bridge. Record publication dates as well as observation dates. |
| The archived downside/base/upside values are $32.40/$36.78/$44.00. The upside has a roughly $9B working-capital release without an independently documented operating plan. The peer sample has two firms and differing periods and lease/multiple conventions. | Reconcile supplier financing, working-capital classification, cash conversion, depreciation and capex, and lease roll-forward. Require financing feasibility for scenario exports. Treat reverse DCF as an implied-assumptions check and comparables as supporting evidence. |
| V3 `value()` checks the rate boundary, forecast length and positive shares. The local bridge check repeats its own calculation, and terminal-value share is unguarded when EV is zero. | Reuse the independent bridge test. Add checks for finite inputs, consecutive periods, coherent units and valid denominators before exposing scenario inputs in the app. Propagate invalid model status to Meridian. |
| Meridian's October 5 decision uses 59 monthly returns through September 30. The archived candidate is 48% BIL/52% VT with 7.4517% modeled after-cost annual return against a 7.3965% hurdle, roughly 5.5 bp of headroom. The 36-month estimate selects 80% BIL. | Show estimation-window and grid sensitivity. Separate historical arithmetic estimates and one-time illustrative trading costs from evidence of a rolling five-year compounded after-cost objective. Establish a recurring-cost method and obtain additional data if claiming rolling-window performance. |
| Actual dated holdings, portfolio-sized five-day liquidation and settlement, issuer interpretation and exposures, actual execution costs, and S9 handling are missing or unresolved. Hypothetical equal-weight turnover and 10 bp costs are illustrative. | Keep untestable rule statuses and the funded-deployment HOLD until the evidence supports a decision change. Confirm the CPI methodology and S9 interpretation. Preserve explicit infeasibility under the hypothetical turnover cap. |
| Meridian hardcodes October 5 and its matching CPI file. The saved record documents and corrects a CPI look-ahead error. Yahoo prices were retrieved November 17 and the model filters observation dates. | Share one decision-date configuration and capture both observation and availability dates. Retain the archived August BLS release as the CPI basis for the frozen run. Disclose the later retrieval of Yahoo-adjusted history and verify its vintage if claiming strict point-in-time reconstruction. |
| The Meridian app computes results live and links saved Markdown reports. A stale label was found in the old locked run. | Use one validated result for the interactive display and exports, and test that an updated input propagates through values, labels, and committee status. |

See `Reference/Project 1/Walmart_Project1_Final_Valuation_Assumptions.md`, `Walmart_Project1_Operating_Base_Reconciliation.md`, `Walmart_Project1_Final_Scenarios_and_Valuation_Range.md`, and `Reference/Project 2/docs/financial-conventions.md`, `gemini-validation-reconciliation.md`, and `locked-changed-input-record.md` for the saved evidence behind these findings.

## 5. Reusable validation

- **Walmart:** Reuse V3 opening, balance-sheet, cash-flow, debt, lease, minimum cash and revolver checks, the standalone synthetic/reported-value bridge tests, and scenario feasibility, bridge and per-share consistency assertions. Use the original locked growth experiment and cold-run log as historical templates. The restored V2 dependencies support a future rerun of the historical changed-input test.
- **Meridian** (paths below relative to `Reference/Project 2/`):

| Test files | Coverage to retain |
|---|---|
| `tests/test_calculations.py`, `tests/test_optimizer.py` | Known answers for return, risk, turnover and cost, feasible and infeasible optimizers, and turnover boundaries. |
| `tests/test_data.py`, `tests/test_signals.py` | Frozen prices and provenance, CPI values and point-in-time rules, future-price exclusion, and unavailable signals. |
| `tests/test_config.py`, `tests/test_mandate.py`, `tests/test_labels.py` | Mandate constraints, unknown evidence, rule-specific verdicts and configurable labels. |
| `tests/test_stress.py`, `tests/test_phase2.py` | Stress families, covariance validity, point-in-time alignment, baseline reconciliation, optimizer precision evidence and explicit stops. |
| `tests/test_decision_support.py`, `tests/test_app.py` | Decision gates, generated artifact consistency, application launch and interactive controls. |

Use the Meridian partner cold run, `docs/locked-changed-input-record.md`, and `outputs/locked-changed-input-test-1fd3c8b/` as examples of independent and immutable evidence. Those paths are relative to `Reference/Project 2/`.

**New cross-component test:** Provide a valid Walmart scenario and a VT holding first available after the common decision date. Verify the stress is untestable and any recommendation that depends on it cannot advance. The standalone portfolio diagnostic can remain visible.

**New Locked Changed-Input Record:** Select a single Walmart driver, such as a downside revenue-growth assumption. Write your own AI-off prediction for FCFF, per-share value, the portfolio contribution, and decision status. Commit the prediction to GitHub before the run. Preserve the baseline and changed values with units, actual results, decision effect, and a diagnosis of any discrepancy. Use isolated inputs and output paths. [Official capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) · [Student checklist](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/major-project-student-checklist.md)

## 6. Integration methodology

**Proposed decision:** Consider whether Meridian should advance its ETF process, and separately whether the integrated system is ready for committee use. Start from the documented funded-deployment HOLD and identify evidence that would reverse it.

1. **Corporate component.** Calculate Walmart base and downside per-share values, with dated sources, assumptions, units and financing-validity flags. Use `downside_value / base_value - 1` as an explicitly hypothetical Walmart repricing shock, with a finite positive base and financeable cases required. Show the market-to-DCF gap separately as valuation context. An intrinsic value change is a modeling input for this scenario and supplies no standalone expected-return estimate.
2. **Portfolio component.** Obtain a dated VT holdings record showing Walmart's weight and source availability. Calculate the first-order portfolio stress contribution as `portfolio VT weight × Walmart weight in VT × Walmart scenario shock`. State the result in portfolio percentage points or basis points, with all other asset prices held fixed. The result measures a one-issuer contribution. Official issuer compliance and aggregate loss require additional evidence.
3. **Committee effect.** Add the scenario to Meridian's stress matrix and feed its numerical contribution and evidence status to decision support. Predeclare a paper-review threshold and document its rationale and approval status. A threshold breach or an untestable critical input can block progression to a funded pilot even when the modeled optimization is feasible. If the contribution is small, show it at its verified size and explain which other risks govern the decision. Preserve the ordinary expected returns and the four-ETF universe.

**Open assumptions:** No dated Walmart weight within VT was located. October 5, 2026 is the candidate common decision date because Meridian already uses it. Confirm historical availability for the holdings snapshot, Walmart inputs, and reference price convention. If the evidence cannot be aligned, choose a supportable date for both components or display the stress as untestable. During implementation, make the V2 comparison optional or isolate it from the production V3 path after confirming legacy CLI behavior has a supported path. The archived V2 module is available for reproducing the historical V3 workflow.

## 7. Generative AI, course requirements, and materials

**Proposed load-bearing AI feature:** In Meridian, ask Purdue GenAI Studio to read frozen evidence excerpts and identify a substantive contradiction, unsupported assumption, or decision-relevant omission across the Walmart thesis, VT exposure and Meridian mandate. Have it return structured findings with evidence IDs and a reviewer question. Guard the schema and reject unknown evidence IDs. Require an analyst to verify that an allowed citation actually supports the claim. Put accepted findings in the committee review workflow, with a pending status for missing or rejected output. Keep the deterministic calculations and mandate gates authoritative and preserve analyst ownership of the judgment. Save one actual AI output you challenged or corrected. If the API fails, the course allows a documented manual protocol with the exact prompt, pasted response and your validation. The existing Gemini work in Meridian is historical validation evidence. [Official capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) · [Purdue GenAI API guide](https://docs.rcac.purdue.edu/services/genai/api/)

**Required capstone evidence:** A single runnable Python web app with a clean-start README, visible executed output, disclosed reuse, and a material input passed between corporate and investment analysis. Include the guarded AI feature, locked record, and cross-component test. Give a financial action with conditions and a separate approve, revise, defer, or reject decision on system use. State limitations and reversal triggers. Submit a GitHub repository with a manifest naming the AI file and function, `docs/decision-memo.md`, `docs/validation-and-ai-use.md`, and an approximately 800-word `docs/launch-post.md` draft. Open the README, memo, each video, and launch draft with the AI usage/ownership and educational-use statements. Include three face-on-camera YouTube links, Unlisted or Public with transcripts, up to 6, 10, and 8 minutes respectively. Video 3 opens with a live app demo. Attach or link corrected transcripts and attach matching Markdown files in Brightspace. The shared architecture specifies 14 manifest rows, including the launch post and AI pointer. Keep Editions A and B for private comparison. [Official capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) · [Student checklist](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/major-project-student-checklist.md) · [Submission architecture](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/PROJECT-SUBMISSION-ARCHITECTURE.md)

**Additional materials:** Check Brightspace for the enforced due date, current major-project analytic rubric, manifest template, and grader-access instructions. Brightspace was not verified. The public course index lists Weeks 13–14 applied decision systems and Weeks 15–16 consultation materials. The detailed week pages could not be retrieved in the original review. Weeks 13–14 robo-advisor work is optional reuse. Retrieve the original Lab 17 ALFRED evidence if DGS10 becomes material to the committee recommendation. The proposed Walmart-to-VT stress does not depend on that signal. [Official course repository](https://github.com/CinderZhang/FIN43900-Fall2026)

## 8. Staged implementation plan

| Stage | Completion check |
|---|---|
| **1. Recover and reproduce** | The V2/V3 source and hashes have been verified. Recover `walmart_proforma.py` if legacy reproduction is needed. Reproduce each project's independent baseline in a disposable copy. Record any installation or runtime differences. |
| **2. Freeze decision evidence** | Reconcile Walmart assumptions and bridge, establish a shared date, source dated VT holdings, and document Meridian evidence gaps and the proposed stress review threshold. |
| **3. Connect the models** | Add the V3 output and its validity to Meridian's stress and evidence gates. Show the portfolio contribution and committee effect in the same Streamlit app and visible export. Preserve the ETF baseline comparisons. |
| **4. Add and validate the AI workflow** | Implement the Purdue call and guards, exercise the manual fallback, and preserve a real checked or corrected response. |
| **5. Produce validation evidence** | Run legacy regressions, test the cross-component failure, and execute the locked change only after the student's prediction is committed. Reconcile app results, reports, and decision. Have a cold user follow the README in a clean environment. |
| **6. Finalize submission** | Write the two-part recommendation and limits, finish the launch draft, videos, transcripts and manifest, and verify link access and Brightspace attachments. |
