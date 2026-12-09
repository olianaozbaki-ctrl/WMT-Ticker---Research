# Stage 9A | Final rubric remediation and recording readiness

The documentation is ready for a recording preflight. The application remains a paper-review system with **HOLD funded deployment** and **REVISE before decision-use approval**. The grading basis was the six Brightspace Decision-ready descriptors supplied by the student, the [final audit](FINAL_RUBRIC_AUDIT.md), and the public [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) and [submission architecture](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/PROJECT-SUBMISSION-ARCHITECTURE.md). The authenticated Brightspace page was outside this review.

## Changes and files

| File | Change |
|---|---|
| [Decision memo](docs/decision-memo.md) | Puts the user, $100M case, seven-year horizon, annual rebalance, rolling five-year objective, instantaneous stress and paper-only committee ask together. Explains the 7.00% and 8.1675% WACC cases, 82.03% terminal value share, bridge limitations, 5.5 bp return cushion, 48% to 80% BIL sensitivity, and about 1.96 bp incremental Walmart loss. Keeps the funding and decision-use reversal gates distinct. |
| [Material input lineage](docs/material-input-lineage.md) | New source and date table with transformations, exclusions, material vintage limits, and provider terms. It separates contemporaneously public BLS and SEC evidence from later-retrieved adjusted closes and unverified WACC vintages. |
| [Financial design](docs/CAPSTONE_FINANCIAL_DESIGN.md) | Reviewed all ten private Reference links and replaced them with accessible copies of code, provenance and policy or with the nearest retained evidence summary. The historical narrative and assumptions remain intact. |
| [Stage 8A recording plan](CAPSTONE_STAGE8A_REPORT.md) | Specifies a fresh checkout at `185a656e537696254c1653d6d392b1dca717dad0`, isolated install, default-export byte comparison, targeted cross-component test and recording-control checks. Aligns Video 2 and Video 3 with the actual decision scope. |
| [Validation index](docs/VALIDATION_INDEX.md) | Maps named known-answer, sensitivity, failure, AI safeguard and cold-run evidence to financial decision implications. Preserves the reported-exception wording. |
| [README](README.md) and [launch post](docs/launch-post.md) | Route users to the pinned recording preflight and lineage. Clarify the Edition A/B submission exclusion, mandate horizon, and scope of issuer-risk attribution. |
| [Manifest](project-submission-manifest.csv) | Marks the previously published written drafts accurately. Leaves video URLs, durations, timestamps and transcripts pending. |
| [This report](FINAL_RUBRIC_REMEDIATION_REPORT.md) | Summarizes changes, open issues and student actions. |

## Verification and remaining limits

- Stage 9A performed document, link, checksum and source-code comparisons. Prior execution evidence covers the legacy regressions, the Stage 8A isolated app test, student-observed Chrome rendering of three views, and the byte-identical browser download. No financial tests were rerun in Stage 9A. On December 8 the student reported a successful fresh checkout at `185a656`, clean installation, matching baseline bytes and hash, and a passing automated holdings-availability test. All three Chrome tabs, scenario filtering, the browser download and incognito access were student observations. [Stage 9B verification](CAPSTONE_STAGE8A_REPORT.md#stage-9b-fresh-checkout-verification) [Validation index](docs/VALIDATION_INDEX.md)
- The locked pre-run prediction, original Purdue review, Stage 5B evidence and all frozen financial outputs retain their original bytes. No financial or application code changed. No experiment or AI review was rerun, and no commit or push was made.
- **Rights and grader access.** The published Yahoo terms identify restrictions relevant to the archived raw responses and panel. No applicable redistribution permission was established. The public BLS and SEC reuse policies and the source-specific Federal Reserve/FRED caveats are documented separately. Provider-level Yahoo rights and grader-view access need confirmation before further dissemination. [Rights review](docs/material-input-lineage.md#data-use-and-redistribution)
- **Substantive finance and technical limitations.** Documentation cannot supply cutoff-aligned Walmart bridge and valuation inputs, contemporaneous ETF adjustment vintages, actual holdings or trading costs, position-sized liquidity, mandate interpretations, or robustness across approved assumptions. The Walmart overlay changes attribution and clearance while broad risk drives the observed trigger. The engine does not grant funding authority from a favorable scenario. Exceptions in upstream portfolio loading remain outside the integrated evidence handlers. [Final audit](FINAL_RUBRIC_AUDIT.md)
- **Validation policy.** The student-reported AI-off exception remains unconfirmed. Agreement between predicted and actual outcomes supports the experiment's financial logic. It does not supply an AI-off attestation or confirm waiver scope. [Validation and AI use](docs/validation-and-ai-use.md)

## Actions before recording

1. Use the completed pinned preflight for rehearsal. Check any additional browser controls you plan to show and confirm grader access to the actual submission links. The student incognito check covered the pinned published repository. [Preflight](CAPSTONE_STAGE8A_REPORT.md#clean-installation-and-browser-launch)
2. Locate any written instructor confirmation of the AI-off exception and confirm its scope. If none is available, describe the waiver as student-reported. Clarify the approved course route for the Yahoo-derived data before further distributing the package. [Data-use review](docs/material-input-lineage.md#data-use-and-redistribution)
3. Rehearse the genuine Finding 3 source check in Video 1, the cross-component failure and archived locked results in Video 2, and the live committee dashboard and separate reversal conditions in Video 3. Capture the actual videos before producing corrected transcripts or filling in durations and timestamps. [Recording plan](CAPSTONE_STAGE8A_REPORT.md)

## Stage 9B documentation transfer

Stage 9B updated this report, the README, validation index and Stage 8A recording plan. The consolidated [Stage 9 transfer workflow](docs/STAGE9_REVIEW_TRANSFER.md) brings both stages into the existing review checkout for local review and commit.

## Recording completion

The student subsequently reported uploading all three unlisted recordings and publishing corrected English subtitles. The local transcripts and links are in the manifest. The [final readiness report](FINAL_SUBMISSION_READINESS_REPORT.md) supersedes the earlier recording checklist for submission status.
