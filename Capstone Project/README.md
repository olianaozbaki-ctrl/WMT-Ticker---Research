# Walmart Valuation and Meridian Portfolio Risk

**AI use.** OpenAI Codex assisted with implementation, documentation and software validation, including drafting the committee memo and launch post. Purdue GenAI Studio supplied evidence-review findings. ChatGPT assisted with drafting analyst dispositions and the locked prediction, as disclosed in the validation record. The student owns the analysis and financial decision.

**Educational use only. This project does not provide investment advice.**

The app helps the Meridian Foundation investment committee decide whether to fund its four-ETF process and whether to approve the analysis system for decision use. The baseline recommendations are **HOLD funded deployment** and **REVISE before decision-use approval**. The modeled portfolio is **48% BIL / 52% VT**, with **−13.0196%** combined stress and about **$19,603** of incremental Walmart loss in that scenario.

Walmart's V3 downside valuation supplies a hypothetical issuer shock applied to the post-shock Walmart exposure inside VT. This makes Walmart relevant to loss attribution and evidence clearance. Meridian's optimizer determines the allocation independently, and the broad equity shock drives most of the illustrative loss.

## Clean install and local launch

Use the [pinned clean-clone workflow](CAPSTONE_STAGE8A_REPORT.md#clean-installation-and-browser-launch) to install the five direct dependencies, compare the deterministic export, run the targeted failure test and open the three review areas. The application lives in the nested [`Capstone Project/` folder](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/tree/185a656e537696254c1653d6d392b1dca717dad0/Capstone%20Project).

On December 7, 2026, the student reported a fresh dependency install in ordinary macOS Terminal with no broken requirements and a successful Chrome launch at `http://127.0.0.1:8503`. The committee dashboard, valuation basis and portfolio stress comparison rendered. The browser download was independently compared with the frozen baseline and matched byte-for-byte. These are the confirmed browser observations. The automated control tests are documented separately. PyArrow **20.0.0** remains pinned. [Stage 8A report](CAPSTONE_STAGE8A_REPORT.md) · [Validation index](docs/VALIDATION_INDEX.md)

On December 8, 2026, the student reported a successful fresh GitHub checkout at `185a656`, a clean virtual environment and `pip check`, a byte-identical CLI export with matching SHA-256, and a passing automated holdings-availability failure test. The student observed all three tabs, scenario filtering and the baseline JSON download in Chrome, and reported incognito GitHub access. These browser and access checks were student observations. [Stage 9B verification](CAPSTONE_STAGE8A_REPORT.md#stage-9b-fresh-checkout-verification)

## Committee and submission documents

- [Decision memo](docs/decision-memo.md) covers both recommendations, the conditions to change them and the committee action requested.
- [Launch-post draft](docs/launch-post.md) explains the system, results and validation for a general finance audience.
- [Draft submission manifest](project-submission-manifest.csv) maps the written records, executed output and AI component to the nested GitHub paths. The memo, launch draft and validation evidence are on the pinned review branch. The three unlisted video links and unchanged local transcripts are listed below. Final publication and grader access checks are pending. [Stage 7 report](CAPSTONE_STAGE7_REPORT.md)

| Recording | Transcript |
|---|---|
| [Video 1 · How You Built It with AI](https://youtu.be/2tQjvOSaEV4) | [Plain text](docs/transcript-video-1.txt) |
| [Video 2 · Technical Overview](https://youtu.be/Vd_5QLY2AzA) | [Plain text](docs/transcript-video-2.txt) |
| [Video 3 · Committee Presentation](https://youtu.be/ZnaUUqxXyHM) | [Plain text](docs/transcript-video-3.txt) |

The student reports corrected English captions published on YouTube. See the [final submission readiness report](FINAL_SUBMISSION_READINESS_REPORT.md) for the remaining playback, timing, publication and Brightspace checks.

The Capstone-specific instructions exclude Edition A/B submissions and retain the locked prediction requirement. [Course architecture](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/PROJECT-SUBMISSION-ARCHITECTURE.md)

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

[Yahoo Finance](https://finance.yahoo.com/) supplied the USD historical adjusted closes for BIL, IEF, LQD and VT. The snapshot was retrieved November 17, 2026 and contains 61 aligned last-valid month-end prices from October 29, 2021 through October 30, 2026. The October 5 decision run excludes the October 30 close and computes 59 simple monthly returns through September 30, 2026. Provider adjustments account for applicable splits and distributions. The later retrieval does not establish the exact adjustment vintage available at the cutoff. Redistribution permission remains unverified. [Material input lineage](docs/material-input-lineage.md)

The baseline uses 59 monthly returns through September 30 and the Vanguard July 31 holding filed September 28. The historical Walmart valuation uses **7.00% WACC** and **2.50% terminal growth**. The **8.1675% proposed WACC** is a separate, unapproved discount-rate sensitivity. The **−25% equity shock**, **−10% paper-review trigger**, and **90-day holdings-age limit** are provisional modeling settings. Actual starting holdings, position-sized liquidity, execution costs, issuer and derivative treatment, and rolling after-cost return evidence remain unresolved. The case does not establish full mandate compliance or an independently verified fair value. [Input lineage and data-use terms](docs/material-input-lineage.md) · [Corporate evidence](CAPSTONE_STAGE3B_REPORT.md)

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
