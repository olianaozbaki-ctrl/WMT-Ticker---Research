# Stage 3A — Repository and application foundation

The Capstone working tree contains an independently runnable Meridian application and the Walmart V3 valuation component with its V2 dependencies. All 55 reused files matched their original bytes. The original reference directories are excluded from Git. The copied financial assumptions, historical outputs and model labels retain their original provisional status.

## Structure and evidence

| Location | Stage 3A contents |
|---|---|
| `app.py`, `src/project2_engine/` | Original Streamlit application and portfolio engine |
| `config/`, `data/`, `outputs/` | Frozen case mandate, dated inputs and provenance, raw ETF inputs, legacy CPI fixture and archived report downloads |
| `tests/`, `scripts/` | Existing Meridian tests, report generator and source-refresh utility used by provenance tests |
| `corporate/walmart/` | V3 forecast, FCFF and scenario modules, V2 dependencies, reverse DCF, comparables, and regression checks |
| `docs/` | [Reuse register](docs/REUSE_REGISTER.md), [initial audit](docs/CAPSTONE_INITIAL_AUDIT.md), [baseline report](docs/CAPSTONE_BASELINE_REPORT.md), [financial design](docs/CAPSTONE_FINANCIAL_DESIGN.md), and execution evidence |
| `README.md` | Decision context, cutoff, setup, baseline launch and repository instructions |

The original Stage 1 diagnostics are available locally under `docs/CAPSTONE_BASELINE_LOGS/`. The repository includes the selected evidence referenced by the baseline report and omits auxiliary attempt logs and temporary paths. The design's relative links were updated for its document location. The committed package list redacts a local home-directory path in one cache warning.

## Regression results

| Check | Result |
|---|---|
| Meridian test suite | **60/60 passed** in 51.990 seconds, including the in-process Streamlit app and controls. CPython 3.12.4, Streamlit 1.32.0, NumPy 1.26.4 and SciPy 1.13.1. Altair/jsonschema deprecation messages did not affect the results. |
| Meridian frozen report reproduction | All four report contents matched the saved baseline after normalizing run-date fields. The portfolio remained 48% BIL / 52% VT with HOLD funded deployment. |
| Walmart seven-command cold run | **7/7 exited 0**, CPython 3.12.5. Downside/base/upside matched $32.40/$36.78/$44.00 to cents. Accounting, FCFF, equity bridge, reverse DCF, comparables and the original V2 regression passed. |
| Walmart copied-code integrity | Harness protected-file comparison found nine copied Python files unchanged. The archived 23-entry list also includes 14 Project 1 historical documents outside the copied runtime component. Reference integrity was verified separately across the full trees. |
| Reference and reuse integrity | **148/148 original files** matched their Stage 1 SHA-256 hashes, and all **55** copied files matched source contents. |

Meridian used a disposable virtual environment with access to the preinstalled Anaconda packages, and the separate report reproduction used that same base package stack in a disposable source copy. The clean dependency installation and actual browser/server launch remain unverified from Stage 1. The Stage 3A tests exercised Streamlit in process. No historical data refresh was run.

[Meridian suite](docs/evidence/stage3/meridian-regression.log) · [Meridian environment](docs/evidence/stage3/meridian-environment.log) · [Meridian report comparison](docs/evidence/stage3/meridian-output-comparison.log) · [Walmart cold run](docs/evidence/stage3/walmart-regression.log) · [Integrity verification](docs/evidence/stage3/reference-integrity.log)

## Local Git and review

The workspace denied creation of conventional `.git`. The initialized local repository tracks this working tree on `main` with metadata at `.capstone-git/`. The metadata itself, reference sources, environment files, caches, and disposable copies are ignored. The initial local commit is the tip of `main`. No remote is configured. The staged review checked each indexed file for credential patterns and excluded artifact paths. Git attributes preserve the frozen CSV line endings and the raw log formatting. The repository uses a neutral local commit identity, Capstone Project, because an existing Git author was not configured.

Inspect the commit and worktree from the Capstone Project directory:

```sh
git --git-dir="$PWD/.capstone-git" --work-tree="$PWD" status --short --branch
git --git-dir="$PWD/.capstone-git" --work-tree="$PWD" log -1 --oneline
```

## Unresolved work and next stage

- Confirm the retrospective October 5 cutoff and document how later retrieval of adjusted prices limits strict point-in-time evidence. The public July 31 VT holdings are dated exposure evidence. The exact October 5 Walmart holding weight remains unknown.
- Approve the Walmart discount-rate, terminal reinvestment and timing conventions. Resolve share dilution, cash availability, debt, leases, NCI, nonoperating investments, working-capital classification and downside funding assumptions before an actionable valuation claim.
- Resolve Meridian's starting holdings, recurring after-cost return evidence, reserve eligibility, position-sized liquidity and settlement, issuer and indirect derivative policy, CPI convention, S9 handling and execution-cost assumptions. Confirm that the proposed stress review is within the student's intended mandate. Historical HOLD remains the independent baseline.
- Confirm the active course submission and evidence details and arrange Purdue GenAI Studio access when that stage is authorized. Finish a clean dependency install and browser-based cold launch in an environment that permits both.
- **Recommended next implementation step:** After the student approves the Stage 2 financial choices, define the validated and dated Walmart scenario input and add a cross-component test for unavailable holdings or invalid valuation evidence. Then connect the approved stress to Meridian's existing review workflow. No joint stress, GenAI workflow, or final decision threshold was implemented in Stage 3A. The new Locked Changed-Input Record was neither generated nor executed.
