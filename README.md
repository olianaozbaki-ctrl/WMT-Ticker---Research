# Integrated Corporate Valuation and Portfolio Risk Analysis System

**AI use.** OpenAI Codex assisted with repository setup, reuse documentation, and baseline validation. The student owns the analysis and financial decision.

**Educational use only. This project does not provide investment advice.**

The system is designed for the Meridian Foundation CIO and investment committee. It will evaluate whether to advance a four-ETF investment process and whether the analysis system is suitable for committee use. The portfolio universe is BIL, IEF, LQD and VT. The proposed integration uses Walmart V3 downside valuation and dated Vanguard holdings to attribute Walmart exposure within a broader equity stress. The frozen Meridian baseline recommends **HOLD funded deployment**. That result remains conditional on the archived inputs and the unresolved mandate evidence.

## Current status

Stage 3B provides the independent Meridian Streamlit application, the archived Walmart scenario tools, and a standalone Walmart evidence diagnostic. October 5, 2026, end of day Eastern Time is the **proposed retrospective decision cutoff**. Meridian uses that date with 59 monthly returns through September 30. Walmart preserves the historical 7.00% WACC and 2.50% terminal growth. The new evidence layer calculates an unapproved WACC diagnostic and validates the July 31 Vanguard holding filed September 28. See the [Stage 3B report](CAPSTONE_STAGE3B_REPORT.md) for evidence and decisions pending approval. The joint stress, Purdue GenAI feature, and committee thresholds remain pending.

## Start the Meridian baseline

Use CPython 3.12. From the repository root:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
PYTHONPATH=src python -B -m unittest discover -s tests -p 'test*.py' -v
PYTHONPATH=src python -B -m streamlit run app.py --server.fileWatcherType poll
```

Open the local address printed by Streamlit. The app calculates from the frozen `config/` and `data/` inputs. Its report downloads use the saved baseline files under `outputs/`. The optional `PYTHONPATH=src python -B scripts/generate_phase2_results.py` command rewrites those four saved reports. Use a disposable copy when comparing regenerated reports with the archived baseline. No historical data refresh is needed. See the [Stage 3A report](CAPSTONE_STAGE3_REPORT.md) for the environment used to run tests and the outstanding clean-install and live-launch checks.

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
| `app.py`, `src/project2_engine/` | Meridian Streamlit UI, portfolio engine, and evidence gates |
| `config/`, `data/`, `outputs/` | Frozen mandate, point-in-time and legacy regression data, raw provenance, and baseline outputs |
| `tests/`, `scripts/` | Existing regression suite, report generator and explicit data-refresh utility |
| `corporate/walmart/` | Walmart V3 valuation and its V2 dependencies, diagnostics and regression harness |
| `docs/` | [Reuse register](docs/REUSE_REGISTER.md), [initial audit](docs/CAPSTONE_INITIAL_AUDIT.md), [baseline report](docs/CAPSTONE_BASELINE_REPORT.md), [financial design](docs/CAPSTONE_FINANCIAL_DESIGN.md), and execution evidence |

The managed workspace denied creation of the conventional `.git` path. The local repository metadata for this working tree is in ignored `.capstone-git/`. Use this form from the workspace root to inspect it:

```sh
git --git-dir="$PWD/.capstone-git" --work-tree="$PWD" status
git --git-dir="$PWD/.capstone-git" --work-tree="$PWD" log -1 --oneline
```
