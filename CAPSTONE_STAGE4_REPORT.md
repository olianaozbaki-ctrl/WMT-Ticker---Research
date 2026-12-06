# Stage 4 — Purdue GenAI evidence review and validation

The integrated application now uses a Purdue GenAI Studio review to find evidence problems and route them to the analyst for disposition. An unresolved material concern blocks **evidence-review readiness**. The underlying models still produce the financial action, system-use recommendation, valuations, portfolio weights and risk calculations. The Stage 3C deterministic export reproduced byte-for-byte, including **HOLD funded deployment** and **REVISE before decision-use approval**. The 7.00% historical Walmart WACC, separate 8.1675% proposed sensitivity, and provisional paper-review assumptions are preserved.

**Live status:** Purdue API credentials and a model ID were absent. No live API request was made, and no genuine manual response or analyst disposition is on record. The results below are software verification with mocks and local tests. A real interaction and a documented student challenge or correction remain required course evidence.

Basis: [Stage 3A](CAPSTONE_STAGE3_REPORT.md) · [Stage 3B](CAPSTONE_STAGE3B_REPORT.md) · [Stage 3C](CAPSTONE_STAGE3C_REPORT.md) · [Executed integrated review](outputs/integrated_review.json)

## Course requirements and implementation

The official brief requires AI to perform a substantive task, a guard on its output, and one documented student challenge or correction. Purdue GenAI Studio is the prescribed API route. When that route fails, the brief permits the exact prompt, pasted output and the student's validation as manual evidence. This stage implements both paths. The Course Locked Changed-Input Record is separate. No new prediction or record was written or executed. [Official capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) · [RCAC API guide](https://docs.rcac.purdue.edu/services/genai/api/)

| Exact file and function | Role |
|---|---|
| `src/project2_engine/evidence_review.py:request_purdue_review()` | Primary AI entry point for the course manifest. Sends one synchronous chat completion to Purdue using `GENAI_API_KEY`, `GENAI_MODEL` and `GENAI_BACKEND`. |
| `src/project2_engine/evidence_review.py:build_evidence_packet()` and `build_review_prompt()` | Assemble the public and simulated case packet and generate the exact prompt shared between both routes. Includes the valuation scenarios, preliminary WACC, modeled exposures and stresses, historical fund holding and fund instruments, investment constraints and outstanding underwriting issues. |
| `src/project2_engine/evidence_review.py:validate_review_response()` | Enforces the bounded structured response, citation allowlist and qualitative narrative fields. |
| `src/project2_engine/evidence_review.py:record_manual_review()` | Registers the analyst-pasted Purdue response with the reported model and reason the API route was unavailable. Applies the same validation. |
| `src/project2_engine/evidence_review.py:analyst_disposition()` and `evidence_readiness()` | Capture verification or correction notes, check the evidence fingerprint, and gate readiness on financial evidence, pending analyst review and unresolved material concerns. |
| `src/project2_engine/evidence_review_ui.py:render_evidence_review()` | Streamlit action, exact-prompt fallback, cited data, disposition forms, readiness and audit record download. Invoked by `app.py:main()`. |

The response contains one to eight findings. Each requires a concern, supporting evidence IDs, decision relevance, severity and recommended analyst verification. The app rejects unknown or duplicate reference IDs, schema violations, unbounded or malformed responses, and numeric or linked content in narrative fields. Observed amounts, dates and units appear in the supplied evidence. The guard can establish structural validity and reference membership. The analyst must determine whether the sources support the qualitative claim. An accepted response therefore starts with each finding unreviewed. The student can confirm and leave an issue open, resolve it, reject an unsupported finding, or record a correction with the issue open or resolved.

An open concern classified medium or high by the AI or the analyst blocks readiness. A change to the evidence or prompt requires a fresh review. Financial evidence failures take precedence. Completing the AI evidence gate expresses the analyst's review status and carries no investment authorization.

The client uses a fixed Purdue HTTPS endpoint, bearer authentication, TLS defaults, timeouts, bounded body reads and no redirects or automatic retries. It bypasses local proxy and netrc configuration. It uses the documented `response_format` with vLLM and `format` with Ollama. It handles auth failures, rate limits (including null payloads), incomplete replies, and network or response failures without displaying HTTP response bodies or credentials. The app initiates a call only when the analyst presses its request button. [Purdue endpoint, schemas and troubleshooting](https://docs.rcac.purdue.edu/services/genai/api/)

## Set up Purdue GenAI credentials

1. Sign in to Purdue GenAI Studio. From the avatar menu, open **Settings → Account → API Keys** and create a key. Copy it locally. Use the hosted-model guide or the authenticated `GET /api/models` route to select an API model ID available to your account. Check its serving backend in Purdue's Hosted Models page. [RCAC API guide](https://docs.rcac.purdue.edu/services/genai/api/)
2. In the Capstone directory, install the pinned requirements in your app environment. Create the local file only if it is absent.

   ```sh
   python -m pip install -r requirements.txt
   test -f .env || cp .env.example .env
   chmod 600 .env
   ```

3. In your local `.env`, fill `GENAI_API_KEY` with the new key, `GENAI_MODEL` with the exact API ID, and `GENAI_BACKEND` with `vllm` or `ollama` to match that model. Use shell-compatible quoting and keep the file private. The committed example carries blank credential and model values. The app reads the process environment.
4. Load the file in the same shell that launches Streamlit.

   ```sh
   set -a
   . ./.env
   set +a
   PYTHONPATH=src python -B -m streamlit run app.py --server.fileWatcherType poll
   ```

5. In **Purdue GenAI evidence review**, click **Request Purdue evidence review**. Inspect the cited evidence and record a disposition for every finding. Save a genuinely challenged or corrected finding with your source and explanation. Download the record as local evidence, then review it before promoting it to submission materials.
6. If Purdue authentication, access or delivery fails, use **Manual fallback and exact prompt**. Copy the displayed prompt into Purdue GenAI Studio chat, paste the unedited JSON response into the app, and enter the model ID and failure reason. Validate and dispose of findings as for the API route. The record retains the exact prompt, raw accepted response, timestamp, source route, evidence snapshot, and disposition notes. Manual provenance relies on your report of which prompt and model produced the output. State it as manual when documenting the case.

## Verification and limitations

| Check | Result |
|---|---|
| New AI tests | **19/19 passed**. Includes vLLM and Ollama request mocks, missing credentials, authentication, HTTP and timeout failures, null/incomplete/oversized replies, echoed secret rejection, exact prompt retention, unknown citations, evidence fingerprint invalidation and manual Streamlit disposition workflow. |
| Full Meridian, integrated and AI tests | **90/90 passed** in 51.664 seconds. Includes the installed Streamlit AppTest and all prior coverage. |
| Corporate checks | **20/20 input tests and 7/7 archived Walmart commands passed.** |
| Deterministic result and source integrity | Integrated JSON matches Stage 3C byte-for-byte. All 33 tracked corporate/configuration/data/output files still match Stage 3C; all **148 reference files** match their archived SHA-256 hashes. |

The first focused AppTest used an internal disposition value where Streamlit's test driver expected the visible label. Updating the test to select the displayed option resolved the fixture error. The final tests and transport simulations used CPython 3.12.4 in a disposable environment with the local pinned package stack, including Requests 2.34.2. Corporate tests used CPython 3.12.5. Software tests are not proof of the Purdue service's current model access or response quality. Clean dependency installation and an actual browser/server launch remain unverified in this managed environment.

From the project root, the checks used these commands with the documented Python environments:

```sh
PYTHONPATH=src python -B -m unittest discover -s tests -p test_evidence_review.py -v
PYTHONPATH=src python -B -m unittest discover -s tests -p 'test*.py' -v
python3.12 -B -m unittest discover -s corporate/walmart/tests -p 'test*.py' -v
PYTHONPATH=src python -B -m scripts.generate_integrated_review --output /tmp/integrated_review.json
```

The Walmart archived harness ran with `python3.12 -B walmart_project1_cold_run.py` from a disposable copy. Tests supplied synthetic responses and analyst notes and made no real network request to Purdue. The real response, its model and interaction date, and the student's genuine challenge or correction remain pending. Records are session-local until downloaded. If the packet changes or the session ends, generate a new review or retain the downloaded evidence for the earlier snapshot.

[Focused AI tests](docs/evidence/stage4/ai-focused.log) · [Full test log](docs/evidence/stage4/meridian-integration-and-ai.log) · [Corporate tests](docs/evidence/stage4/corporate-evidence.log) · [Walmart archived suite](docs/evidence/stage4/walmart-legacy.log) · [Environment](docs/evidence/stage4/environment.log) · [Export comparison](docs/evidence/stage4/deterministic-export.log) · [Integrity check](docs/evidence/stage4/integrity.log) · [AI use and analyst validation record](docs/validation-and-ai-use.md)
