# Stage 3C — Integrated corporate valuation and portfolio risk

The default run returns **REVIEW_REQUIRED** for the 48% BIL / 52% VT model portfolio. The joint equity stress is **−13.0196%**, or a **$13,019,603** modeled loss on the $100M case portfolio. The existing financial recommendation remains **HOLD funded deployment**. The system-use recommendation is **REVISE before decision-use approval**. This is a provisional paper-review result.

Basis: [Initial audit](docs/CAPSTONE_INITIAL_AUDIT.md) · [Reproduced baseline](docs/CAPSTONE_BASELINE_REPORT.md) · [Financial design](docs/CAPSTONE_FINANCIAL_DESIGN.md) · [Stage 3A](CAPSTONE_STAGE3_REPORT.md) · [Stage 3B evidence](CAPSTONE_STAGE3B_REPORT.md)

## Calculation and evidence contract

The Walmart adapter executes the historical V3 pro forma and FCFF calls for the base, downside and upside, carrying model control status, common share basis, value units and evidence cutoff into the review. Its comparison repricing is **$32.395839 / $36.780427 − 1 = −11.9210%**, computed from unrounded values. The separate WACC sensitivity discounts those same FCFF schedules at 8.1675%, using the historical 2.50% terminal growth and bridge. The WACC used for the risk overlay is the historical **7.00%**. The proposed WACC remains subject to approval and its source vintage gaps stay visible.

| Walmart scenario | Historical 7.00% WACC | Proposed 8.1675% WACC sensitivity |
|---|---:|---:|
| Base | $36.78 | $27.95 |
| Downside | $32.40 | $24.46 |
| Upside | $44.00 | $33.77 |

All three valuations are diagnostic USD per basic share and use the archived full-year timing. The source facts do not establish a fair value aligned to the October 5 cutoff. The sensitivity changes discounting only and supplies no market-return forecast.

The holdings input uses **3,711,663 Walmart shares**, **$412,737 thousand** of market value and **$97,887,381 thousand** of fund net assets. The resulting share of the VT fund series is **0.4216447%**. The July 31 snapshot became public September 28 and is **66 calendar days** old at the decision cutoff. The archival retrieval date is retained separately. [Historical VT snapshot](data/holdings/vt_wmt_2026-07-31.json)

Let `q` be the portfolio share in VT, `h` the historical Walmart share of VT, `s` the downside-to-base Walmart valuation ratio minus one, and `m` the broad equity shock:

- Look-through Walmart exposure is `q × h`.
- The isolated Walmart contribution is `q × h × s`. Dollar loss is the negative of that return times the case portfolio's USD value.
- The broad shock is `q × m`. The broad shock hits the entire VT sleeve once. The incremental Walmart loss in the joint scenario applies `s` to the Walmart position after the broad move, giving combined portfolio return `q × m + q × h × (1 + m) × s`. This avoids applying the isolated loss a second time to the original position. BIL, IEF and LQD have zero price shock in this equity-only calculation.

For the modeled allocation, this gives **0.219255%** Walmart look-through exposure (**$219,255**), isolated Walmart loss of **2.61 bp** (**$26,137**), broad stress of **−13.00%**, and incremental Walmart loss of **$19,603** in the combined case. Broad equity risk drives the review.

| Allocation in BIL / IEF / LQD / VT order | Walmart exposure | Isolated Walmart loss | Combined return |
|---|---:|---:|---:|
| Equal weight, 25% / 25% / 25% / 25% | 0.105411% | $12,566 | −6.2594% |
| 60/40 reference, 0% / 0% / 40% / 60% | 0.252987% | $30,159 | −15.0226% |
| Minimum volatility, 48% / 0% / 0% / 52% | 0.219255% | $26,137 | −13.0196% |

[Executed integrated JSON](outputs/integrated_review.json)

## Gates and decision output

[Provisional settings](config/integrated_risk.json) specify **October 5, 2026 end of day Eastern**, **−25%** broad equity shock, **−10%** paper-review trigger, and **90 days** maximum holdings age measured from observation. These are not part of Meridian's mandate. The review checks that the configured cutoff matches the independently frozen Meridian decision date. Changing the date requires corresponding portfolio and corporate evidence, rather than relabeling the baseline.

Missing, invalid, inconsistent, stale or post-cutoff required inputs block clearance. Base, downside and upside must be positive, ordered and share a basic-share denominator. The historical scenario controls must pass, and the dated corporate evidence must be available by the shared cutoff. A post-cutoff or unavailable N-PORT holding suppresses the combined result even when the original Meridian allocation is feasible. The broad-only diagnostic is kept when its own inputs are valid. A paper-review breach is inclusive at the configured loss trigger. A result within the trigger does not authorize funded allocation.

Streamlit renders the direct result of `run_integrated_application()`. Its integrated download and the CLI exporter serialize that same result with `export_review()`. The two standalone Meridian Markdown downloads are labeled archived. The optimizer, eligible universe, frozen mandate and historical report files were preserved.

## Validation and preserved evidence

| Check | Result |
|---|---|
| Meridian and integrated test discovery | **71/71 passed** in 54.813 seconds. Includes 60 legacy coverage cases, the expanded Streamlit AppTest, and 11 independent integration tests. |
| Stage 3B corporate evidence tests | **20/20 passed**. |
| Archived Walmart cold run | **7/7 passed**. Output matched Stage 3B after normalizing timestamp and the protected-file hash lines that reflect package-import changes. |
| Integrated CLI export | Exit 0. Saved the default scenario output under `outputs/`. |
| Integrity | **148 original reference files** matched Stage 1 hashes. Frozen settings, historical VT holdings, four independent Meridian reports, the optimizer and the orchestration entry point matched their prior committed bytes. |

Tests exercise zero exposure, known-answer dollar arithmetic and once-only compounding, bad or missing valuation and holdings inputs, age and date boundaries, inconsistent dates/units and ineligible portfolio weights, and the shared JSON serializer. Test discovery used CPython 3.12.4 with the preinstalled pinned Streamlit, NumPy and SciPy exposed through a disposable environment. Corporate tests used CPython 3.12.5. An initial focused invocation through the framework interpreter lacked SciPy. The supported local package stack was used for the successful rerun. The clean installation and live browser/HTTP launch remain open in this managed environment. The Streamlit UI and download controls passed the in-process test.

[Meridian and integrated tests](docs/evidence/stage3c/meridian-and-integration.log) · [Corporate tests](docs/evidence/stage3c/corporate-evidence.log) · [Walmart cold run](docs/evidence/stage3c/walmart-legacy.log) · [Export run](docs/evidence/stage3c/integrated-export.log) · [Environment](docs/evidence/stage3c/meridian-environment.log) · [Integrity](docs/evidence/stage3c/integrity.log) · [Reuse register](docs/REUSE_REGISTER.md)

```sh
# From the repository root in the documented Python environment
PYTHONPATH=src python -B -m unittest discover -s tests -p 'test*.py' -v
python3.12 -B -m unittest discover -s corporate/walmart/tests -p 'test*.py' -v
PYTHONPATH=src python -B -m scripts.generate_integrated_review --output outputs/integrated_review.json
# From a disposable copy of corporate/walmart
python3.12 -B walmart_project1_cold_run.py
```

## Remaining evidence and next decisions

- Approve or revise the provisional stress settings and the role of the review trigger. It is an instantaneous risk diagnostic rather than an approved S9 annual loss measure.
- Resolve the proposed WACC source vintages and estimates, terminal economics, share dilution, enterprise-to-equity bridge, financing capacity and FY2027 cutoff timing before using a fair-value estimate.
- Confirm portfolio-specific holdings, reserve eligibility, issuer and indirect-derivative policy, actual costs, liquidity and settlement, CPI convention, and the rolling after-cost evidence before revisiting funded HOLD. The July holding does not establish the exact October 5 exposure or full portfolio issuer exposure.
- Complete an independent clean install and browser launch. Purdue GenAI remains a later stage. No new Locked Changed-Input Record was written or executed. The student must independently write and commit the AI-off prediction before the designated experiment.
