# Walmart Valuation and Meridian Portfolio Risk

**AI use.** OpenAI Codex assisted with implementation, documentation and software validation, including drafting the committee memo and launch post. Purdue GenAI Studio supplied evidence-review findings. ChatGPT assisted with drafting analyst dispositions and the locked prediction, as disclosed in the validation record. The student owns the analysis and financial decision.

**Educational use only. This project does not provide investment advice.**

The app helps the Meridian Foundation investment committee decide whether to fund its four-ETF process and whether to approve the analysis system for decision use. The baseline recommendations are **HOLD funded deployment** and **REVISE before decision-use approval**. The modeled portfolio is **48% BIL / 52% VT**, with **−13.0196%** combined stress and about **$19,603** of incremental Walmart loss in that scenario.

Walmart's V3 downside valuation supplies a hypothetical issuer shock applied to the post-shock Walmart exposure inside VT. This makes Walmart relevant to loss attribution and evidence clearance. Meridian's optimizer determines the allocation independently, and the broad equity shock drives most of the illustrative loss.

## Clean install and local launch

The Capstone lives in the [`Capstone Project/` folder on the review branch](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/tree/capstone-import-review/Capstone%20Project), inside the course repository. Reviewers should use the final branch or commit identified in the submission manifest. These instructions use the current review branch. Run them in ordinary Terminal from a directory where you can create a fresh checkout. The Capstone working directory is the nested folder containing `app.py`, not the outer course repository.

```sh
git clone --branch capstone-import-review https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research.git fin439-capstone-review
cd 'fin439-capstone-review/Capstone Project'
python3.12 --version
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
PYTHONPATH=src .venv/bin/python -B -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.fileWatcherType poll
```

Open `http://127.0.0.1:8501`. Confirm the two recommendations, the model allocation, combined and incremental losses, and **REVIEW_REQUIRED** are visible in **Committee decision**. Then check these sections:

- **Integrated stress:** Compare Walmart valuation bases, historical holding dates, combined and isolated losses, and limitations. Download the current integrated JSON and compare it with `outputs/integrated_review.json`.
- **Meridian portfolio and mandate:** Review the portfolio, policy and evidence tables, charts, stress scenarios, and archived report downloads. Try the portfolio and scenario selectors.
- **AI evidence review:** A fresh session awaits a validated review. It starts without credentials or a network request to Purdue. Use the saved genuine manual record to inspect the prior session and its dispositions.

On December 7, 2026, the student reported a fresh dependency install in ordinary macOS Terminal with no broken requirements and a successful Chrome launch at `http://127.0.0.1:8503`. The committee dashboard, valuation basis and portfolio stress comparison rendered. The browser download was independently compared with the frozen baseline and matched byte-for-byte. These are the confirmed browser observations. The automated control tests are documented separately. PyArrow **20.0.0** remains pinned. [Stage 8A report](CAPSTONE_STAGE8A_REPORT.md) · [Validation index](docs/VALIDATION_INDEX.md)

## Committee and submission documents

- [Decision memo](docs/decision-memo.md) covers both recommendations, the conditions to change them and the committee action requested.
- [Launch-post draft](docs/launch-post.md) explains the system, results and validation for a general finance audience.
- [Draft submission manifest](project-submission-manifest.csv) maps the written records, executed output and AI component to the nested GitHub paths. Final publication, grader access, videos and transcripts are pending. [Stage 7 report](CAPSTONE_STAGE7_REPORT.md)

## Executed outputs and evidence

| Artifact | What it shows |
|---|---|
| [Integrated baseline JSON](outputs/integrated_review.json) | Default provisional case at the October 5, 2026 retrospective cutoff, including both decisions and the fund-holdings evidence. |
| [Meridian baseline](outputs/phase2_results.md) and [decision support](outputs/phase4a_decision_support.md) | Frozen standalone optimization, mandate tests and sensitivities. Historical reports predate the integrated review. |
| [Accepted Purdue manual record](docs/evidence/stage5a/live-2026-12-07/purdue-manual-validated.json) and [Stage 5A report](CAPSTONE_STAGE5A_REPORT.md) | Exact prompt, genuine accepted response, eight saved dispositions, and blocked evidence-review status. |
| [Locked experiment](CAPSTONE_STAGE5B_REPORT.md) and [changed output](docs/evidence/stage5b/changed-review.json) | Completed December 7 run at −35% broad equity shock. Combined loss rose to approximately $18.217M and both recommendations stayed unchanged. See the [validation record](docs/validation-and-ai-use.md#locked-changed-input-record) for the published prediction, post-run results and student-reported waiver disclosure. |

To reproduce the **unchanged baseline** in a scratch output, from the nested Capstone directory:

```sh
check_dir="$(mktemp -d)"
PYTHONPATH=src .venv/bin/python -B -m scripts.generate_integrated_review --output "$check_dir/baseline.json"
cmp "$check_dir/baseline.json" outputs/integrated_review.json
shasum -a 256 "$check_dir/baseline.json" outputs/integrated_review.json
```

The two hashes should be `ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`. This uses the default configuration. The changed case under `docs/evidence/stage5b/` is the preserved locked experiment.

## Financial evidence and assumptions

The baseline uses 59 monthly returns through September 30 and the Vanguard July 31 holding filed September 28. The historical Walmart valuation uses **7.00% WACC** and **2.50% terminal growth**. The **8.1675% proposed WACC** is a separate, unapproved discount-rate sensitivity. The **−25% equity shock**, **−10% paper-review trigger**, and **90-day holdings-age limit** are provisional modeling settings. Actual starting holdings, position-sized liquidity, execution costs, issuer and derivative treatment, and rolling after-cost return evidence remain unresolved. The case does not establish full mandate compliance or an independently verified fair value. [Financial design](docs/CAPSTONE_FINANCIAL_DESIGN.md) · [Corporate evidence](CAPSTONE_STAGE3B_REPORT.md)

## Purdue GenAI

The deterministic app runs without any API key. To request a new evidence review, create a Purdue key under **Settings → Account → API Keys**, choose a model ID available to your account and confirm its backend. Copy the blank example to an ignored local `.env` if needed and set `GENAI_API_KEY`, `GENAI_MODEL` and `GENAI_BACKEND` locally. Use file permissions of `600`. Before running the same launch command above, load it in that shell:

```sh
set +x
set -a
. ./.env
set +a
```

Click **Request Purdue evidence review** to call the API. If it fails, use **Manual fallback and exact prompt** to submit the same prompt through Purdue GenAI Studio and paste its raw JSON response with the model and failure reason. Review each finding against its cited evidence before saving a disposition and downloading the audit record. Financial calculations and recommendations are separate from the AI evidence gate. [Purdue API setup](CAPSTONE_STAGE4_REPORT.md#set-up-purdue-genai-credentials) · [AI-use and validation record](docs/validation-and-ai-use.md)

## Project layout

| Path | Contents |
|---|---|
| `app.py`, `src/project2_engine/` | Streamlit interface and Meridian portfolio, integrated stress, and evidence-review logic |
| `corporate/walmart/` | Reused V3 valuation, scenario adapter and corporate verification tests |
| `config/`, `data/`, `outputs/` | Frozen data, assumptions and executed baseline evidence |
| `tests/`, `scripts/` | Software regression, validation and export entry points |
| `docs/` | [Reuse register](docs/REUSE_REGISTER.md), [validation index](docs/VALIDATION_INDEX.md), [baseline reproduction](docs/CAPSTONE_BASELINE_REPORT.md) and preserved execution records |
