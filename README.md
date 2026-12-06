# Integrated Corporate Valuation and Portfolio Risk Analysis System

**AI use.** OpenAI Codex assisted with repository setup, reuse documentation, and baseline validation. The student owns the analysis and financial decision.

**Educational use only. This project does not provide investment advice.**

The system supports the Meridian Foundation CIO and investment committee in reviewing a four-ETF investment process and the system's readiness for committee use. The portfolio universe is BIL, IEF, LQD and VT. The integrated review uses Walmart V3 downside valuation and historical Vanguard holdings to attribute Walmart exposure within a broader equity stress. The model recommends **HOLD funded deployment** and **REVISE before decision-use approval**.

## Current status

Stage 3C adds an integrated paper review to the Meridian Streamlit app. October 5, 2026, end of day Eastern Time is the **provisional retrospective cutoff**. The frozen optimizer uses 59 monthly returns through September 30. The review uses the July 31 Vanguard snapshot filed September 28 and the historical 7.00% Walmart WACC with 2.50% terminal growth. The 8.1675% WACC proposal appears separately as an unapproved valuation sensitivity. The −25% broad equity shock, −10% paper-review trigger, and 90-day holdings-age limit are provisional settings in `config/integrated_risk.json`. Purdue GenAI and the new student-led locked experiment remain pending. See the [Stage 3C report](CAPSTONE_STAGE3C_REPORT.md).

## Start the Meridian baseline

Use CPython 3.12. From the repository root:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
PYTHONPATH=src python -B -m unittest discover -s tests -p 'test*.py' -v
PYTHONPATH=src python -B -m streamlit run app.py --server.fileWatcherType poll
```

Open the local address printed by Streamlit. The integrated JSON download and the display use the same live result. The two archived Meridian downloads are labeled separately. To regenerate the integrated export from the repository root:

```sh
PYTHONPATH=src python -B -m scripts.generate_integrated_review --output /tmp/integrated_review.json
```

The [saved integrated review](outputs/integrated_review.json) records the default run. The optional `PYTHONPATH=src python -B scripts/generate_phase2_results.py` command rewrites the four standalone Meridian reports. Use a disposable copy when comparing those reports with the archived baseline. No historical data refresh is needed. A clean dependency install and browser launch remain open in the managed test environment.

## Run the Walmart baseline

Use CPython 3.12.5 to match the archive. The copied component uses the Python standard library and local modules. For the scenario report:

```sh
cd corporate/walmart
python3.12 -B walmart_project1_v3_final_scenarios.py
```

The archived seven-command harness, `walmart_project1_cold_run.py`, writes its report into the component directory. Run it in a disposable copy for regression evidence. Its existing V2 growth regression belongs to Project 1. For the new capstone experiment, the student independently writes and commits the AI-off prediction before the experiment runs.

From the repository root, validate the dated inputs and reproduce the proposed WACC diagnostic with the standard library:

```sh
python3.12 -B -m corporate.walmart.evidence
python3.12 -B -m unittest discover -s corporate/walmart/tests -p 'test*.py' -v
```

## Repository structure

| Path | Contents |
|---|---|
| `app.py`, `src/project2_engine/` | Streamlit UI, frozen Meridian engine, and integrated stress and decision evidence gates |
| `config/`, `data/`, `outputs/` | Mandate, provisional stress settings, historical evidence, and baseline and integrated outputs |
| `tests/`, `scripts/` | Legacy and integrated tests, report generators, and explicit data-refresh utility |
| `corporate/walmart/` | Walmart V3 and V2 dependencies, dated scenario adapter, diagnostics and regression harness |
| `docs/` | [Reuse register](docs/REUSE_REGISTER.md), [initial audit](docs/CAPSTONE_INITIAL_AUDIT.md), [baseline report](docs/CAPSTONE_BASELINE_REPORT.md), [financial design](docs/CAPSTONE_FINANCIAL_DESIGN.md), and execution evidence |

The managed workspace denied creation of the conventional `.git` path. The local repository metadata for this working tree is in ignored `.capstone-git/`. Use this form from the workspace root to inspect it:

```sh
git --git-dir="$PWD/.capstone-git" --work-tree="$PWD" status
git --git-dir="$PWD/.capstone-git" --work-tree="$PWD" log -1 --oneline
```
