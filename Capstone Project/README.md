# Integrated Corporate Valuation and Portfolio Risk Analysis System

**AI use.** OpenAI Codex assisted with implementation, evidence documentation, and validation. The Purdue GenAI Studio review flags evidence concerns for analyst verification. The student owns the analysis and financial decision.

**Educational use only. This project does not provide investment advice.**

The system supports the Meridian Foundation CIO and investment committee in reviewing a four-ETF investment process and the system's readiness for committee use. The portfolio universe is BIL, IEF, LQD and VT. The integrated review uses Walmart V3 downside valuation and historical Vanguard holdings to attribute Walmart exposure within a broader equity stress. The model recommends **HOLD funded deployment** and **REVISE before decision-use approval**.

## Current status

Stage 4 adds a Purdue GenAI evidence review and an analyst disposition gate to the integrated paper review. October 5, 2026, end of day Eastern Time is the **provisional retrospective cutoff**. The frozen optimizer uses 59 monthly returns through September 30. The review uses the July 31 Vanguard snapshot filed September 28 and the historical 7.00% Walmart WACC with 2.50% terminal growth. The 8.1675% WACC proposal appears separately as an unapproved valuation sensitivity. The −25% broad equity shock, −10% paper-review trigger, and 90-day holdings-age limit are provisional settings in `config/integrated_risk.json`. The December 7 local review validated a genuine Purdue manual fallback after rejected API responses. The new student-led locked experiment remains pending. See the [Stage 5A report](CAPSTONE_STAGE5A_REPORT.md). See the [Stage 3C report](CAPSTONE_STAGE3C_REPORT.md) and [Stage 4 report](CAPSTONE_STAGE4_REPORT.md).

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

## Purdue GenAI evidence review

Create a key in GenAI Studio under **Settings → Account → API Keys**. Select an accessible API model ID and confirm the serving backend in Purdue's Hosted Models guide. Copy `.env.example` to a local ignored `.env` if one does not exist, then enter `GENAI_API_KEY`, `GENAI_MODEL`, and `GENAI_BACKEND` (`vllm` or `ollama`). Load the file in the shell before starting Streamlit:

```sh
set -a
. ./.env
set +a
PYTHONPATH=src python -B -m streamlit run app.py --server.fileWatcherType poll
```

In the app, select **Request Purdue evidence review**. Review each finding against its cited evidence and record a disposition. If API access fails, use **Manual fallback and exact prompt** to run that prompt in Purdue GenAI Studio, then paste its unedited JSON response with the model ID and the fallback reason. Download the audit record after recording your validation. The app never calls Purdue on startup. Open material findings keep the evidence review blocked. The financial model and student recommendation are independent of AI output. [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/) · [Validation and AI-use record](docs/validation-and-ai-use.md)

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

## Git and course publication

The local worktree now uses ordinary `.git` metadata. The Capstone is intended for the `Capstone Project/` subdirectory of the existing course repository. Keep this README alongside `app.py` so the setup commands run from that subdirectory. See the [review-only import and prediction lock workflow](docs/STAGE5B_WORKFLOW.md).
