# Stage 3B — Corporate finance corrections and evidence preparation

The archived Walmart V3 **7.00% WACC and 2.50% terminal growth** remain the baseline. The separate evidence layer computes a **proposed WACC of 8.1675%** from documented observations and explicitly provisional inputs. It also validates the historical Walmart holding in VT at **0.4216447% of fund net assets**. Neither original engine consumes the new configuration. This stage produces evidence and diagnostics for approval before an updated valuation or portfolio decision.

Basis: [Initial audit](docs/CAPSTONE_INITIAL_AUDIT.md) · [Baseline reproduction](docs/CAPSTONE_BASELINE_REPORT.md) · [Financial design](docs/CAPSTONE_FINANCIAL_DESIGN.md) · [Stage 3A foundation](CAPSTONE_STAGE3_REPORT.md)

## Deliverables and approval boundary

| File | Purpose |
|---|---|
| [Corporate configuration](config/corporate_finance.json) | Source registry, source-backed observations, historical assumptions, pending revisions, and unresolved valuation evidence. Source verification can cover the observed number while its release vintage remains unknown. |
| [Historical VT/WMT snapshot](data/holdings/vt_wmt_2026-07-31.json) | Public filing dates, original USD-thousand amounts, fund and ETF identifiers, and the reconciled portfolio weight. |
| [Corporate evidence diagnostic](corporate/walmart/evidence.py) | Validates required values, units, date ordering, cutoff eligibility, rate bounds and capital weights. Computes CAPM, after-tax debt cost, and WACC. A proposed calculation with unknown source availability is explicitly conditional. A holdings row requires verified public availability. |
| [Input tests](corporate/walmart/tests/test_evidence.py) | Synthetic WACC known answer, historical and candidate reconciliation, and invalid unit, missing field, rate, weight, and date cases. |
| [Reuse register](docs/REUSE_REGISTER.md) | Records new source material and confirms the copied code reuse boundary. |

## WACC reconciliation and source verification

These are annual nominal rates. Published rates stored as percent are divided by 100 and the published debt spread in basis points is divided by 10,000. CAPM is risk-free plus beta times ERP. After-tax debt cost is pretax debt cost times one minus the assumed marginal tax rate. WACC weights the two costs by the dated common equity and debt proxies.

| Component | Historical input or output | Proposed diagnostic | Date, evidence and limitation |
|---|---:|---:|---|
| Risk-free | 4.10% | **5.67%** | October 2 20-year constant maturity. The official history confirms the observation. October 5-vintage availability was not independently captured. [Federal Reserve DGS20 history](https://fred.stlouisfed.org/data/DGS20) |
| U.S. ERP | 5.00% | **5.00%** | Kroll published September 10, effective September 2. Its stated pairing is the spot 20-year Treasury. The selected October 2 row is a prior-session proxy for the October 5 information cutoff. [Dated Kroll report](https://edge.sitecorecloud.io/krollllc17bf0-kroll6fee-proda464-0e9b/media/cost-of-capital/kroll-cost-of-capital-recommendations-updated-to-use-spot-risk-free-rates-september-2026.pdf) |
| Equity beta | 0.55 | **0.55** | Provisional carry-forward. An adjusted-return regression and its benchmark, lookback, frequency, return history and cutoff remain to be approved. |
| Pretax debt cost | 4.50% | **5.71%** | October 2 DGS10 at 5.28% plus 43 bp from the April 27 final term sheet for Walmart's 2036 notes, filed April 28. The 2036 issue YTM was 4.758%, distinct from its coupon and from the proxy October yield. DGS10's October 5 availability comes from Meridian's inherited record. Holding the issuance spread constant across time and applying a single debt rate to borrowing and lease weights are provisional shortcuts. [DGS10](https://fred.stlouisfed.org/data/DGS10) · [SEC term sheet](https://www.sec.gov/Archives/edgar/data/104169/000119312526183374/d145944dfwp.htm) · [Filing index](https://www.sec.gov/Archives/edgar/data/104169/000119312526183374/0001193125-26-183374-index.htm) |
| Interest-shield tax rate | 24.50% | **24.50%** | Retained as an assumption. The Form 10-K filed March 13 reports 24.4% effective tax for FY2026 ended January 31. That figure supports a scale comparison and leaves the relevant marginal tax rate and operating cash tax policy unresolved. [Walmart FY2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm) |
| Equity / debt weight | 95% / 5% | **93.8551% / 6.1449%** | Equity proxy **$833,598.718M** equals October 5 historical close of $105.07 times 7,933,746,241 basic shares observed August 26 and filed August 28. Debt proxy **$54,578M** uses July borrowing estimated value and finance-lease carrying amounts. The close is secondary corroboration with no captured contemporaneous vendor vintage. Shares and debt are dated proxies and NCI remains outside this illustrative two-claim calculation. [Historical closing prices](https://uk.finance.yahoo.com/quote/WMT/history/) · [Walmart July Form 10-Q](https://www.sec.gov/Archives/edgar/data/104169/000010416926000154/wmt-20260731.htm) |
| Calculated cost of equity | 6.8500% | **8.4200%** | Derived using the assumptions above. |
| Calculated after-tax debt cost | 3.3975% | **4.31105%** | Derived using the assumed tax shield. |
| Component WACC | **6.677375%** | **8.167507%** | The historical V3 selected discount rate is **7.00%**. The candidate is approximately **116.75 bp higher**. Neither the component calculation nor the candidate changes the V3 baseline. |

Propose keeping **2.50%** as the historical terminal-growth comparator and reviewing a **1.50%, 2.50%, 3.00%** grid. Confirm a mature reinvestment and marginal return path consistent with each growth rate. For example, 2.50% growth at a 10% incremental return requires 25% reinvestment under a steady-state identity. The 82.03% terminal share of historical base EV makes timing and reinvestment material. No revised price target was produced and the new WACC was not applied to the DCF. [Reproduced diagnostic JSON](docs/evidence/stage3b/corporate-diagnostic.json) · [Stage 1 baseline](docs/CAPSTONE_BASELINE_REPORT.md)

## Bridge, operating assumptions, and scenario feasibility

| Issue | Evidence and treatment for approval |
|---|---|
| Enterprise value to equity | July 31 balances, available August 28, include **$11,529M** cash, **$10,479M** short-term borrowings at carrying value approximating fair value, and **$37,267M** estimated fair value of long-term debt including current maturities, versus **$39,932M** carrying value. This gives the historic **$47,746M** borrowing proxy before leases. Retain it as dated evidence, reconcile financing since July, and allow only supported excess cash. Check the maturity perimeter to avoid deducting current maturities twice. [10-Q balance sheet and fair-value note](https://www.sec.gov/Archives/edgar/data/104169/000010416926000154/wmt-20260731.htm) |
| Shares | The 10-Q gives **7,933,746,241 basic shares** on August 26. The annual **8,022M diluted weighted-average** is a prior fiscal-year average. Keep the August basic denominator for reproducibility. A cutoff-date diluted valuation needs repurchases, equity awards, dilution and a matched quote basis. [July 10-Q](https://www.sec.gov/Archives/edgar/data/104169/000010416926000154/wmt-20260731.htm) · [FY2026 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm) |
| Lease convention | **$880M current + $5,952M noncurrent = $6,832M** July finance lease liabilities. Legacy V3 treats new finance lease assets as economic capex and interest and principal as financing. Its bridge deducts the lease liability separately. The candidate WACC includes that lease amount in debt once. Approve a consistent FCFF and discount-rate treatment of both finance and operating leases, including the lease financing cost proxy. [July 10-Q](https://www.sec.gov/Archives/edgar/data/104169/000010416926000154/wmt-20260731.htm) · [Archived FCFF](corporate/walmart/project1_fcff_v3.py) |
| NCI and nonoperating investments | July book NCI **$6,268M**, separately reported redeemable NCI **$293M**, and **$4,867M** of certain marked investments are source facts. Their legacy bridge inputs are zero placeholders. Determine the minority claim scope in consolidated FCFF and value it consistently. For investments, identify ownership, taxes and income already reflected in operating value before including an add-back. The observed book and fair-value disclosure amounts are retained as evidence rather than used as replacement bridge terms. [July 10-Q](https://www.sec.gov/Archives/edgar/data/104169/000010416926000154/wmt-20260731.htm) |
| Working capital and normalization | V3 opening operating working capital is −$13,492M. Its FY2026 inventory and payable balances imply about 40.1 and 43.0 days using FY cost of sales, with receivables about 1.57% of FY revenue. January and July supplier-finance obligations were **$6.0B and $6.4B**. Review seasonality, payables classification, inventory turnover, accruals and cash-flow evidence before supporting the upside **$9,022M** working-capital release. Avoid counting a reclassified payable in both operating working capital and bridge debt. The July quarter's approximately **$2.9B** tariff refunds also warrant a separate operating-margin normalization. [FY2026 10-K](https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm) · [July 10-Q](https://www.sec.gov/Archives/edgar/data/104169/000010416926000154/wmt-20260731.htm) · [Archived pro forma](corporate/walmart/walmart_project1_proforma_v3.py) |
| Scenario feasibility | Reproduced downside/base/upside **$32.40/$36.78/$44.00** to cents. All passed the archived accounting and DCF checks. Downside reached the model's **$8,000M** cash floor and used **$2,125.5M** peak revolver against a modeled **$15,000M** limit. Verify committed available capacity, headroom, draw conditions, debt maturities and operating liquidity before inferring financeability. The underlying rate, buyback and dividend assumptions have been preserved. [Stage 3B legacy run](docs/evidence/stage3b/walmart-legacy.log) |

## October 5 information policy and historical holding

Use **October 5, 2026, end of day America/New_York** as the retrospective information boundary. Reject observed dates after the cutoff and confirmed availability after the cutoff. Record unknown availability as unresolved. The standalone WACC output reports the October 2 DGS20 release vintage and October 5 WMT quote vintage as unverified. The SEC holding uses confirmed publication, so its later retrieval is admissible for historical reconstruction. The vintage limits in the inherited Meridian adjusted-price series remain. For a fully date-aligned Walmart fair-value estimate, roll forward bridge and spot dilution and use a FY2027 stub that excludes elapsed cash flows. The archived five-full-year convention is a conditional comparison under the same assumptions, and neither the old September 23 reverse DCF quote nor the July bridge is an October 5 measurement.

The July 31 Vanguard report shows **3,711,663 shares** of Walmart with market value **$412,737 thousand** and fund net assets **$97,887,381 thousand**. Dividing the two monetary observations gives **0.004216447470384359** as a decimal weight. SEC accession **0000857489-26-000275**, accepted September 28 at **16:27:40** as displayed by EDGAR, identifies series **S000022482** and ETF class **C000065038**. The configuration records source review on **December 6 UTC** (December 5 US Eastern) and uses the original **September 28** public date for qualification. The shared series NAV is the denominator. This is a dated common-equity proxy for VT exposure; daily weight drift, fund derivatives and exposure through other ETFs remain outside this row. [SEC filing index](https://www.sec.gov/Archives/edgar/data/857489/000085748926000275/0000857489-26-000275-index.htm) · [SEC schedule of investments](https://www.sec.gov/Archives/edgar/data/857489/000085748926000275/vg_totalworldsckindx.htm)

## Execution and integrity

| Check | Result |
|---|---|
| Corporate evidence diagnostic, CPython 3.12.5 | Exit 0. The historical rate and growth, proposed WACC, dated bridge facts and historical holding reconcile in the saved JSON. |
| New corporate and holdings tests, CPython 3.12.5 | **20/20 passed**. Covers missing values, mismatched units, rate and weight bounds, incorrect maturity pairing, overstated approval, post-cutoff data, unavailable holdings and known answers. |
| Archived Walmart seven-command suite, CPython 3.12.5 | **7/7 passed** in a disposable copy. Nine protected Python files matched before and after, consistent with the Stage 3A copy scope. The suite includes the pre-existing Project 1 V2 regression. |
| Meridian legacy tests | **60/60 passed** in the Stage 3B rerun. CPython 3.12.4 with the same preinstalled Streamlit 1.32.0, NumPy 1.26.4 and SciPy 1.13.1 through a disposable environment. The in-process UI test passed. Full clean installation and browser launch remain open from Stage 1. |
| Source and reference integrity | All **148** reference file hashes and all **55** reused files matched Stage 3A evidence. Neither archived baseline, fixture nor engine was edited. |

A shell wrapper initially tried to write to zsh's reserved exit-status variable. Clean reruns captured exit status with a different variable. The preserved evidence below comes from the successful checked executions. No financial calculation was changed.

[Corporate result](docs/evidence/stage3b/corporate-diagnostic.json) · [New tests](docs/evidence/stage3b/input-validation.log) · [Walmart legacy](docs/evidence/stage3b/walmart-legacy.log) · [Meridian legacy](docs/evidence/stage3b/meridian-legacy-confirmed.log) · [Runtime](docs/evidence/stage3b/meridian-environment.log) · [Integrity](docs/evidence/stage3b/integrity.log)

```sh
# Repository root
python3.12 -B -m corporate.walmart.evidence
python3.12 -B -m unittest discover -s corporate/walmart/tests -p 'test*.py' -v
# Disposable copy of corporate/walmart
python3.12 -B walmart_project1_cold_run.py
# Repository root, using the disposable Anaconda-based environment
/opt/anaconda3/bin/python -m venv --system-site-packages "$work/venv"
PYTHONPATH=src "$work/venv/bin/python" -B -m unittest discover -s tests -p 'test*.py' -v
```

## Decisions requiring approval

1. Confirm the October 5 retrospective cutoff, selected October 2 rate convention, independent source-vintage requirements and acceptable lag for VT holdings.
2. Approve or replace the beta, issuance-spread debt proxy, lease-rate approximation, debt and equity perimeter and marginal interest-shield tax rate. Approve a defensible base and sensitivities for terminal reinvestment and discount rates.
3. Decide how to normalize working capital, tariff effects, available cash and the financing floor. Resolve date-aligned dilution, NCI and nonoperating investments before approving a fair-value estimate.
4. Once these choices are accepted, define the valuation scenario contract and cross-component failure test from the financial design. Continue to treat Meridian's mandate and funded HOLD as independent of the proposed corporate diagnostic.

The joint portfolio stress, Purdue GenAI functionality, and the new Locked Changed-Input Record were not created or executed.
