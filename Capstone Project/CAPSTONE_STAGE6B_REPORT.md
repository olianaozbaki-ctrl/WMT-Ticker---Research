# Stage 6B — Committee dashboard and final application documentation

The opening screen now identifies the application as **Walmart Valuation and Meridian Portfolio Risk** and presents the two recommendations, risk-review status, modeled allocation, total combined stress loss and incremental Walmart loss before the detailed analyses. The financial model and preserved evidence remain unchanged.

## Application changes

- **Committee decision panel.** Shows **HOLD funded deployment**, **REVISE before decision-use approval**, **REVIEW_REQUIRED**, and the **48% BIL / 52% VT** modeled allocation along with zero-weight ETFs. The baseline cards show **$13,019,603 combined loss** and **$19,603 incremental Walmart loss**, rounded to whole dollars. The engine remains the source for every figure. If the modeled portfolio or a stress result is unavailable, its card displays an unavailable value instead of a zero.
- **Three review areas.** *Integrated stress* presents the corporate-to-portfolio connection and combined losses first. *Meridian portfolio and mandate* retains the returns, risk charts, mandate verdicts, archived downloads, scenario controls and reversal conditions. *AI evidence review* retains the Purdue workflow and its independent readiness gate.
- **Distinct financial bases.** The valuation table separates the historical 7.00% WACC cases from the proposed 8.1675% unapproved discount-rate sensitivity and displays terminal growth separately. Provisional stress assumptions, dated SEC holdings evidence, release-vintage gaps, and unresolved issues have distinct labels. The integrated table shows broad, combined and incremental results, with allocation, isolated Walmart loss and look-through exposure accessible in the related expandable detail. This keeps all substantive detail while reducing table width.
- **Measured integration claim.** The flow from a Walmart downside-to-base DCF ratio, through the issuer's historical weight in VT, to the post-broad-shock Walmart loss is explicit. Walmart affects loss attribution and evidence clearance. Meridian separately determines allocation, and the broad equity shock accounts for most of the combined loss. The interface preserves the paper-review limitation and does not claim full mandate compliance.
- **Reduced repetition.** The integrated decision is delivered once at the top. The legacy Meridian decision is labeled separately, and duplicate CPI messaging and a reference to an already-written final memo were removed. Existing exports and the detailed financial and validation screens remain accessible.

## Documentation

The [README](README.md) points to the correct `Capstone Project/` subdirectory on the course review branch, explains its working directory, and provides a fresh installation and loopback browser-launch sequence. It links the current financial output, accepted manual Purdue record and completed Stage 5B run. The [validation index](docs/VALIDATION_INDEX.md) lists the exact AI, cross-component and locked-run entry points, with supporting data and tests. The [validation and AI-use record](docs/validation-and-ai-use.md) now marks Stage 5B complete outside the locked prediction section. The pre-run text itself remains byte-identical to the published lock. Historical stage reports and original evidence were retained.

## Verification

| Check | Result |
|---|---|
| Complete application, portfolio, integration and AI software suite | **91/91 passed** with CPython 3.12.4 in the existing local environment, including Streamlit 1.32.0 and PyArrow 20.0.0. The revised AppTest checks the title, tab labels, opening decisions, headline losses and allocation, then exercises the existing portfolio/stress controls and downloads. [Log](docs/evidence/stage6b/app-regression.log) |
| Corporate evidence suite | **20/20 passed** with CPython 3.12.5. [Log](docs/evidence/stage6b/corporate-regression.log) |
| Archived Project 1 Walmart commands | **7/7 passed** in a disposable copy. This is the historical Walmart baseline regression, which contains its own prior Project 1 test. The Capstone locked experiment was not run. [Log](docs/evidence/stage6b/walmart-legacy.log) |
| Default integrated export | Regenerated to a temporary file and compared byte-for-byte to the frozen baseline. SHA-256 remains `ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`. [Comparison](docs/evidence/stage6b/baseline-comparison.log) |
| Source and evidence integrity | All **148** reference files matched archived hashes. Financial configuration, data, corporate source and portfolio engine files matched the pre-stage Git tree. All four standalone baseline reports, the integrated baseline, and all five Stage 5B evidence files matched the reviewed course clone. The locked prediction section matched its published commit. [Integrity](docs/evidence/stage6b/integrity.log) |

The app regression log redacts local filesystem paths and strips trailing whitespace. No live Purdue response was requested. The suite emitted an existing Altair deprecation warning.

## Remaining verification and limitations

- Follow the README's grader checklist from a fresh nested clone in ordinary Terminal. Verify the clean dependency install, browser startup, viewport readability, and live download at the demonstration resolution. This stage verified rendering and controls in process with AppTest. A fresh package install and browser check of the revised layout remain pending.
- The proposed WACC, historical holdings lag, mandate interpretations, costs, starting holdings, liquidity and submission-time evidence gaps remain as documented. The reported instructor waiver is disclosed, and independent student verification of AI dispositions is separate from these software tests.
- The changes are prepared in the writable Capstone workspace. The authoritative review branch still needs the Stage 6B files transferred and reviewed before final publication. No Git commit was amended and nothing was pushed. The committee memo, launch post, submission manifest and videos remain for later stages.
