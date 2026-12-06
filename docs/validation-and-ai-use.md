# Validation and AI use

**AI use.** OpenAI Codex assisted with application implementation, test design and execution, and evidence documentation. The application uses Purdue GenAI Studio to propose evidence concerns for analyst review. The student owns the analysis and financial decision.

**Educational use only. This project does not provide investment advice.**

## Evidence-review role

The model examines a fixed packet of corporate scenario values and assumptions, Meridian portfolio exposures and stress results, historical fund evidence, mandate rules, and unresolved evidence. The task is to identify decision-relevant contradictions, omissions, or assumptions that need verification. A response must supply qualitative concerns, supporting evidence IDs, decision relevance, severity, and a suggested analyst check. The app rejects invalid fields, out-of-packet citations, new numeric claims, links, and malformed responses. It shows the cited canonical data for source review. Valid IDs link a finding to evidence. Whether the evidence supports the interpretation is a human judgment.

The app withholds evidence-review readiness on missing review, pending analyst dispositions, unresolved material findings, or a deterministic evidence failure. The analyst can confirm and leave a concern open, resolve it, reject it as unsupported, or correct it with a recorded explanation. An open concern rated medium or high by either party stays blocking. The gate affects readiness for the committee's evidence review. The historical and proposed valuation assumptions, allocations, stress calculations, threshold result, and the funded and system-use recommendations retain the deterministic engine's values.

## Workflow and retained evidence

1. Generate a review from the application. Confirm the source route, model ID, timestamp, and evidence packet. If the API is unavailable, submit the app's exact prompt in Purdue GenAI Studio chat, then paste the unedited JSON reply and record the model and reason for fallback.
2. Inspect each concern against the cited evidence and primary source as needed. Check dates, units, provisional labels, stock versus portfolio exposure and whether mandate terms apply to an underlying fund. Record your actual verification, severity, disposition and any correction. Keep material uncertainties open when they remain unresolved.
3. Download the review record for local safekeeping. It contains the exact prompt, original accepted response, evidence packet and fingerprint, model and route, recorded UTC date/time, findings, and analyst dispositions with timestamps. Manual provenance is user-supplied. The app's state is session-local and the download is needed for persistence. The default download filename is ignored by Git. Review its contents before promoting appropriate evidence to a submission artifact. Keep private account information and credentials out of comments and submitted records.
4. Document one **genuine challenged or corrected model finding** for the course. Retain the original response and evidence references, explain the source check and correction or rejection, and state the effect on readiness. An example issue to investigate is whether restrictions on direct derivatives also apply inside a diversified ETF. The student must evaluate the actual model response and record the result.

## Validation status

- The deterministic Walmart-to-Meridian evidence and its cross-component failures are documented in the [Stage 3C report](../CAPSTONE_STAGE3C_REPORT.md).
- Stage 4 tests use synthetic model responses, verified JSON structure and reference handling, simulated API failures, and simulated analyst dispositions. Tests run in process and never call Purdue. The saved mock test log is software validation evidence only.
- **Pending:** a live Purdue API response or genuine manual fallback response, the student's source validation, and one real challenged or corrected finding. There is no live model ID, response text, interaction date, or student disposition to report yet.
- The new Locked Changed-Input Record is outside this stage and remains pending the student's independent AI-off prediction and pre-run GitHub commit.

[Stage 4 implementation and tests](../CAPSTONE_STAGE4_REPORT.md) · [Course instructions](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) · [Purdue API documentation](https://docs.rcac.purdue.edu/services/genai/api/)
