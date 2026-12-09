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

## December 7 execution evidence

- The local Streamlit execution used PyArrow 20.0.0 after the user reported resolving a compatibility issue. Both before and after financial exports are byte-identical to the tracked Stage 3C result. The recommendations and provisional assumptions are unchanged.
- The saved fallback reason reports two live API responses rejected by the narrative-format guard. The user reported that an initial manual reply also had a formatting issue and that a follow-up clarification preceded the accepted manual Purdue reply. The rejected bodies and clarification text were not supplied. The preserved exact prompt is the application prompt, and the preserved response is the unedited accepted manual paste.
- The validated manual record reports `gpt-oss:120b`, captured December 7, 2026 at 16:12:43 UTC. It contains the evidence packet, original response and all eight dispositions. Findings **3, 6 and 8** were corrected and left open. Findings **1, 2, 4, 5 and 7** were confirmed open. **ChatGPT assisted in drafting the analyst dispositions. The original session did not separately substantiate a student source check. See the later Finding 3 verification below.**
- Replaying the readiness rules with the actual record yielded **BLOCKED_MATERIAL_FINDINGS**, **zero unreviewed findings**, and open material findings **1–7**. Finding 8 is low severity. The evidence gate left deterministic results unchanged. Stage 4 fixtures and tests remain separate from this actual execution.
- The Locked Changed-Input Record is complete and is linked below. The published prediction records ChatGPT assistance and the student's reported instructor waiver. The waiver has not been independently confirmed.

[Stage 5A chronology and all eight dispositions](../CAPSTONE_STAGE5A_REPORT.md) · [Accepted manual audit](evidence/stage5a/live-2026-12-07/purdue-manual-validated.json) · [Independent verification](evidence/stage5a/live-2026-12-07/verification.log) · [Stage 4 implementation](../CAPSTONE_STAGE4_REPORT.md) · [Course instructions](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

## Stage 8A browser verification

On December 7, 2026 the student reported a fresh macOS Terminal install with no broken requirements and observed the revised app in Chrome at `http://127.0.0.1:8503`. The committee dashboard, valuation basis and portfolio stress comparison rendered, and the integrated JSON was downloaded. ChatGPT independently confirmed that the browser download exactly matched the frozen baseline by SHA-256 and byte comparison. Other browser interactions were outside this check. Automated render and control tests are recorded separately. [Stage 8A report](../CAPSTONE_STAGE8A_REPORT.md) | [Download comparison](evidence/stage8a/browser-download-verification.log) | [Validation index](VALIDATION_INDEX.md)

## Stage 8B personal source verification

On December 7, 2026, I checked Purdue Finding 3 (`HOLDINGS`, `RISK`) against the SEC holdings report, filing index, derivative disclosures and Meridian Lab 13. I recalculated the common-stock exposure at 0.219255% of the modeled portfolio and compared it with the 8% issuer limit. I recorded `corrected_open` because the comparison leaves indirect exposure and the application of Meridian's rules to ETF holdings unresolved. ChatGPT guided the check and assisted with my assessment and write-up. The original Purdue response, saved dispositions and financial recommendations are preserved. [My source-verification record](finding-3-source-verification.md)

## Historical adjusted-price data

[Yahoo Finance](https://finance.yahoo.com/) supplied the USD historical adjusted closes for BIL, IEF, LQD and VT. The snapshot was retrieved November 17, 2026 and contains 61 aligned last-valid month-end prices from October 29, 2021 through October 30, 2026. The October 5 decision run excludes the October 30 close and computes 59 simple monthly returns through September 30, 2026. Provider adjustments account for applicable splits and distributions. The later retrieval does not establish the exact adjustment vintage available at the cutoff. Frozen data and results were retained for the Capstone audit. Redistribution permission remains unverified. [Source lineage and data-use terms](material-input-lineage.md)

## Locked Changed-Input Record

### Pre-Run Prediction

**Date:** December 7, 2026

**Author:** Oliana Ozbaki

**Selected experiment:** Broad equity market stress sensitivity

**Experiment question:** How does increasing the severity of a broad
equity market decline affect the modeled portfolio's stress losses
and investment recommendations?

**Input file:** `config/integrated_risk.json`

**Input parameter:** `broad_equity_shock`

**Original value:** -0.25 (-25%)

**New value:** -0.35 (-35%)

**Controlled variables:** All other valuation assumptions, portfolio
weights, Walmart holdings data, decision thresholds, and financial
inputs will remain unchanged.

**Expected financial outcomes:** I expect the combined portfolio
loss to increase because 52% of the modeled portfolio is allocated
to VT. The broad equity component of the portfolio loss is expected
to increase from 13.0% to 18.2%. The combined stress loss is expected
to be approximately $18.2 million for the $100 million portfolio.
Walmart's standalone valuation, portfolio exposure, and isolated
stress loss are expected to remain unchanged. The incremental
Walmart loss within the combined scenario is expected to decrease
slightly because the issuer-specific shock applies to the remaining
equity value following the broad market decline.

**Financial reasoning:** Increasing the severity of the equity
market shock should negatively affect the portfolio because of
its exposure to VT. Since the portfolio weights and underlying
Walmart valuation assumptions remain unchanged, the increase in
overall losses should primarily result from the broader market
decline rather than changes in Walmart's financial performance.

**Expected risk-review status:** REVIEW_REQUIRED, as the combined
stress loss is expected to remain above the provisional 10%
loss trigger in magnitude.

**Expected financial recommendation:** HOLD funded deployment.

**Expected system-use recommendation:** REVISE before decision-use
approval.

**Decision reasoning:** Although the increased equity shock is
expected to result in a larger portfolio loss, the original
recommendations should remain unchanged because the existing
financial and policy evidence gaps have not been resolved.

**Baseline reference:** `outputs/integrated_review.json`

**Baseline SHA-256:**
`ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`

**Baseline combined stress return:** -13.0196%

**Planned execution command:**

`PYTHONPATH=src "$runner" -B -m scripts.generate_integrated_review --output "$work/changed-review.json"`

**AI-use disclosure:** ChatGPT assisted with selecting the
experiment, developing the pre-run prediction, and drafting
this record. AI assistance was used based on the instructor's
waiver of the AI-off prediction requirement.

### Post-Run Results

**Published prediction:** [32d677179edb84bc1be93c8e240bff57d75784b0](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/blob/32d677179edb84bc1be93c8e240bff57d75784b0/Capstone%20Project/docs/validation-and-ai-use.md). The disposable checkout and local remote-tracking ref matched this lock.

**Pre-run baseline commit:** `b186b6cf55c6f5f0436375075a171676349dadee`

**Executed:** December 7, 2026, 12:46:51 PM EST, Python 3.12.4, exit code 0. Only `config/integrated_risk.json` changed, from `broad_equity_shock = -0.25` to `-0.35`. The full checkout diff matched the saved one-line input patch.

| Modeled portfolio | Baseline | Changed case | Difference |
|---|---:|---:|---:|
| Broad equity stress return | −13.0000% | −18.2000% | −5.2000 pp |
| Incremental Walmart loss | $19,603.04 | $16,989.30 | −$2,613.74 |
| Combined portfolio stress return | −13.0196% | −18.2170% | −5.1974 pp |
| Combined portfolio loss | $13,019,603.04 | $18,216,989.30 | +$5,197,386.26 |

The actual results matched the predicted directions, including the approximately $18.2M combined loss. The fixed Walmart shock applied to 65% of its pre-shock equity exposure, down from 75%, reducing the incremental overlay. Broad equity losses increased by $5.2M and drove the net increase. The $100M case value, 48% BIL / 52% VT weights, Walmart valuations, 0.219255% look-through exposure, $26,137.38 isolated Walmart loss, holdings, cutoff, and provisional thresholds were unchanged.

**Decision effect:** The risk-review status stayed **REVIEW_REQUIRED**. The recommendations stayed **HOLD funded deployment** and **REVISE before decision-use approval**.

**AI disclosure:** ChatGPT assisted with selecting the experiment, developing the prediction, and drafting the record. The student reports an instructor waiver of the AI-off prediction requirement. The waiver was not independently verified.

[Stage 5B report, hashes and transfer steps](../CAPSTONE_STAGE5B_REPORT.md) · [Changed-case output](evidence/stage5b/changed-review.json) · [Exact input diff](evidence/stage5b/changed-input.diff) · [Run log](evidence/stage5b/run.log) · [Exit status](evidence/stage5b/run.exit) · [Independent verification](evidence/stage5b/verification.log)
