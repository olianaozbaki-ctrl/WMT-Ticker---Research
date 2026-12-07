# Stage 5A — December 7, 2026 Purdue GenAI execution and validation

The local Streamlit session produced two **byte-identical deterministic exports** and one accepted **Purdue GenAI Studio manual fallback** record. That record contains eight findings and eight saved dispositions. Replaying the readiness calculation moved it from `PENDING_ANALYST_REVIEW` with no dispositions to **`BLOCKED_MATERIAL_FINDINGS`** with **zero unreviewed findings** and **seven open material findings**. The deterministic recommendations remain **HOLD funded deployment** and **REVISE before decision-use approval**.

## Local app and dependency resolution

The user reported launching the integrated Streamlit app locally on December 7, encountering a PyArrow compatibility issue, and resolving it with `pyarrow==20.0.0`. The resulting application downloads were available for inspection. The local `.venv` independently reports CPython 3.12.4 and PyArrow 20.0.0. Both `requirements.txt` and `pyproject.toml` now pin that version. The original incompatibility traceback, previously installed version in that environment, and exact terminal transcript were not supplied. Stage 4 used a separate managed environment and its package versions do not establish the local failure's previous version.

A reproducible local launch from the project directory, after creating a Python 3.12 virtual environment:

```sh
.venv/bin/python -m pip install -r requirements.txt
set +x
set -a
. ./.env
set +a
PYTHONPATH=src .venv/bin/python -B -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.fileWatcherType poll
```

For API credentials, create a key through Purdue GenAI Studio under **Settings → Account → API Keys**. Copy the blank `.env.example` to an ignored local `.env` if needed, set its permissions to `600`, and edit it locally. Runtime keys are `GENAI_API_KEY`, `GENAI_MODEL`, and `GENAI_BACKEND`. The documented model `gpt-oss:120b` uses `vllm`; account access can be checked through authenticated `GET https://genai.rcac.purdue.edu/api/models`. The application's API route uses `POST https://genai.rcac.purdue.edu/api/chat/completions` via Requests 2.34.2. The local browser walkthrough is in the README. [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/) · [Hosted models](https://docs.rcac.purdue.edu/services/genai/models/) · [README](README.md)

## Actual model activity and source limits

1. **API attempts.** The saved fallback reason reports that two live Purdue API responses failed the application's guard because narrative fields contained prohibited digits or links. This is a response-validation failure as reported in the record. The individual rejected bodies, exact per-attempt UI errors, HTTP statuses, and timestamps were not supplied, so no specific violation is assigned to either attempt.
2. **Manual fallback.** The user reported an initial manual response formatting problem and a follow-up formatting clarification. The exported record corroborates that additional formatting clarification preceded the accepted response. The initial manual reply and exact clarification text were not supplied. The export preserves the exact **application-generated prompt**, which was independently regenerated and matched. It does not establish the complete Purdue chat transcript or the verbatim follow-up.
3. **Successful validation.** The exported record labels the accepted route `purdue_manual` and the model `gpt-oss:120b`, with app capture time **2026-12-07 16:12:43 UTC**. The original accepted response and six-entry evidence packet are preserved. I verified the packet fingerprint, revalidated the raw reply with the current guard, and obtained the same eight findings. The saved route documents a genuine Purdue response through manual fallback, with no accepted API response claimed.

The primary AI entry point remains `src/project2_engine/evidence_review.py:request_purdue_review()`. The successful route uses `record_manual_review()` and `validate_review_response()`. The official brief permits preserving the exact prompt, pasted model response, and validation when the API route fails. If the original rejected replies or chat transcript are later available, retain them as separately labeled evidence after checking for credentials and private content. [Official Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

## All eight saved analyst dispositions

**Authorship and verification:** ChatGPT assisted with drafting the analyst dispositions. The following summarizes the saved entries, including three corrections, as application evidence. The exports establish that they were saved. Independent student verification of their substantive judgments has not been separately confirmed. The checks performed here establish file integrity, schema validity and reproducible status, and supply no student judgment.

| Finding | Evidence IDs | Saved disposition | What the saved review says |
|---|---|---|---|
| 1. ETF-held derivatives | `FUND_INSTRUMENTS`, `POLICY` | Confirmed open, high | Vanguard reports fund-level futures and forwards. Meridian's restriction leaves ETF-internal scope unclear, so the filing supports a committee interpretation question and does not establish a breach. |
| 2. Corporate valuation inputs | `GAPS` | Confirmed open, high | Beta, debt cost, dilution and terminal reinvestment still need support. Accounting and DCF checks do not verify financial assumptions. |
| 3. Walmart exposure and issuer limit | `HOLDINGS`, `RISK` | **Corrected open, medium** | The modeled direct common-equity look-through is about 0.22% of the portfolio. The case's diversified-fund exemption may apply. Confirm its applicability before drawing a mandate conclusion from incomplete look-through. |
| 4. Loss-rule measurement | `POLICY`, `RISK` | Confirmed open, medium | The instantaneous equity shock cannot test an undefined annual-loss breach. The committee must clarify the measurement and response. |
| 5. Proposed WACC | `VAL`, `GAPS` | Confirmed open, high | The discount-only sensitivity changes the base value from $36.78 to $27.95. The proposed 8.1675% WACC remains provisional with unverified inputs and availability dates. |
| 6. Turnover inference | `RISK`, `POLICY` | **Corrected open, medium** | The equity price scenario does not calculate rebalancing turnover. The separate 25% turnover rule requires starting positions and execution evidence. |
| 7. Enforceability of loss objective | `POLICY` | Confirmed open, medium | The annual loss objective is unresolved as a hard constraint. The committee must define measurement and required actions. |
| 8. Holdings timeliness and scope | `HOLDINGS`, `RISK` | **Corrected open, low** | The July 31 snapshot was published September 28, before the October 5 cutoff. It was 66 days old, within the provisional 90-day limit. Later retrieval and historical lag do not establish a liquidity or cash-coverage violation. |

The seven material findings are **1–7**. Finding 8 remains open at low severity, so it does not enter the material-blocking list. The final audit preserves the individual UTC disposition timestamps and verbatim notes. The readiness gate does not change valuations, weights, the review trigger, or either recommendation.

## Preserved evidence and checks

| Artifact | Verification |
|---|---|
| [Before-disposition financial export](docs/evidence/stage5a/live-2026-12-07/integrated-review-before.json) and [after-disposition financial export](docs/evidence/stage5a/live-2026-12-07/integrated-review-after.json) | Both match one another and the tracked Stage 3C export byte for byte. SHA-256 `ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`. |
| [Accepted manual response and complete audit](docs/evidence/stage5a/live-2026-12-07/purdue-manual-validated.json) | Original downloaded bytes, preserved under a descriptive evidence filename after a credential check. Contains the prompt, response, references, model, timestamps, dispositions and readiness. SHA-256 `470781ced6423c8460c1bb308aedef2fbb234404d8a22922f4c746c2e98117f9`. |
| [Independent replay and hashes](docs/evidence/stage5a/live-2026-12-07/verification.log) | Validates exact prompt, packet, response and readiness. All 148 original reference files match the archived hashes. |
| [Application regression](docs/evidence/stage5a/live-2026-12-07/regression.log) | **91/91 passed** in 51.321 seconds. Run locally with `PYTHONPATH=src .venv/bin/python -B -m unittest discover -s tests -p 'test*.py' -v` under PyArrow 20.0.0. The log redacts local paths and strips trailing spaces. |

Credential-related ignore checks from Stage 5A cover `.env`, local secret files, and the default download filename. The preserved evidence was inspected before promotion and the staged content was scanned for credential patterns. The earlier Stage 5A guard also rejects a configured key echoed through JSON escapes. The new escaped-credential test and all historical financial calculations are covered without new API requests.

## Stage 5B handoff — before execution

1. Review the genuine output and corrections yourself and separately document any actual independent student verification you complete. Retain the ChatGPT drafting disclosure.
2. Choose a single material changed input and define its old value, proposed new value, units, evidence cutoff, and financial and review outputs to compare. Keep the documented December 7 baseline export and its hash as comparison evidence.
3. Independently write your AI-off prediction and reasoning, without AI drafting it for you. Commit the prediction to GitHub before running the changed case, as the course requires. Preserve the commit ID, timestamp, and unchanged baseline evidence.
4. Only after that lock, use a disposable copy to run the specified change with AI off. Preserve commands, input diff, outputs and hashes. Compare actual direction and magnitude with your prediction, explain divergences and record the decision effect.

**Stop point:** No Stage 5B prediction was written, no changed input was applied for the experiment, and no locked run was executed. [Official Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)
