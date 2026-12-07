# Stage 8B | My source check of Purdue Finding 3

On December 7, 2026, I reviewed Vanguard's original SEC holdings report, the SEC filing index, the fund's derivative disclosures, and the Meridian Lab 13 investment constraints. I used a calculator to check Walmart's exposure in the modeled Meridian portfolio.

## What I checked

Purdue Finding 3 cited **`HOLDINGS`** and **`RISK`**. It raised the concern that using the reported common-stock position could understate Walmart exposure if the fund had additional exposure through derivatives or if its holdings had changed. I checked how much exposure I could establish from the historical filing and how that figure compared with Meridian's issuer limit. [Original Purdue review, Finding 3](evidence/stage5a/live-2026-12-07/purdue-manual-validated.json)

| Item | What I verified |
|---|---:|
| Walmart common shares held by the fund | 3,711,663 |
| Market value of Walmart shares | $412,737,000 |
| Fund-series net assets | $97,887,381,000 |
| Holdings observation date | July 31, 2026 |
| SEC public filing date | September 28, 2026 |
| Meridian single-issuer limit (S6) | 8% |

I found Walmart in the U.S. common-stock holdings and used the reported net assets of the fund series that includes VT. The schedule states dollar amounts in thousands, so I multiplied both reported amounts by 1,000 to express them in dollars. The SEC filing index confirms that the July 31 snapshot was public before the October 5, 2026 decision cutoff. The same holdings report discloses index futures and forward currency contracts. [SEC holdings and derivative schedules](https://www.sec.gov/Archives/edgar/data/857489/000085748926000275/vg_totalworldsckindx.htm) · [SEC filing index](https://www.sec.gov/Archives/edgar/data/857489/000085748926000275/0000857489-26-000275-index.htm)

I used Lab 13 for the 8% single-issuer limit and the frozen case output for Meridian's modeled 52% allocation to VT. [Meridian Lab 13, S5 and S6](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/blob/8e7ec54897ffeb27d3c7480f53ec29d55ea2cccf/Lab_13.md#L59-L60) · [Frozen integrated output](../outputs/integrated_review.json)

## My calculation

- **Walmart weight within VT.** $412,737,000 ÷ $97,887,381,000 = 0.00421644747, or **0.421645%**.
- **Walmart exposure within Meridian.** 0.00421644747 × 0.52 = 0.00219255268, or **0.219255%** of the modeled portfolio.

I used the unrounded fund weight for the second calculation and rounded the reported percentages to six decimal places.

## My assessment and disposition

I confirmed that the reported Walmart common-stock position contributes approximately **0.219255%** of the modeled Meridian portfolio, well below the **8%** issuer limit. That comparison covers the disclosed July 31 common-stock position. It leaves indirect exposure through derivatives and any change in holdings after July 31 outside the calculation. Finding futures and currency forwards in the filing confirms their presence at the fund level. I would need additional dated position evidence and clarification of how Meridian applies its issuer and derivatives rules to holdings inside an ETF before deciding whether the portfolio fully complies.

My disposition for Finding 3 is **`corrected_open`**. I verified the reported common-stock exposure and left the broader compliance question open. My recommendations remain **HOLD funded deployment** and **REVISE before decision-use approval**. This source check is separate from the original Purdue review and its saved dispositions.

**AI use.** I personally reviewed the source documents and performed the calculations. ChatGPT guided the verification process and assisted with developing and documenting my assessment, as permitted by my instructor.
