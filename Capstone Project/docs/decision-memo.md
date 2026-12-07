# Investment committee memo | Walmart valuation and Meridian portfolio risk

**AI use.** I used OpenAI Codex and ChatGPT for implementation support, software validation and drafting, including this memo and the launch post. Purdue GenAI Studio supplied evidence-review findings. ChatGPT also assisted with the analyst dispositions and the locked prediction. [Validation and AI-use record](validation-and-ai-use.md)

**Ownership and use.** I am responsible for the analysis and recommendations. This is an educational exercise and does not constitute investment advice.

**To** Meridian Foundation Investment Committee

**From** Oliana Ozbaki, lead analyst

**Analysis cutoff** October 5, 2026 (retrospective case)

## Decision requested

**HOLD funded deployment. REVISE before decision-use approval.** Authorize a paper-only rehearsal, assign owners to the evidence gaps below, and require a follow-up vote before funding a pilot or approving the system for committee decision use. The modeled allocation is one candidate for review, with no trade authorization or approved allocation range.

## Financial case

| Measure | Frozen baseline |
|---|---:|
| Walmart downside / base / upside, USD per basic share | $32.40 / $36.78 / $44.00 |
| Proposed WACC sensitivity, same scenario order | $24.46 / $27.95 / $33.77 |
| Meridian allocation, BIL / IEF / LQD / VT | 48% / 0% / 0% / 52% |
| Annualized gross expected return / modeled net return / volatility | 7.5017% / 7.4517% / 7.8242% |
| Modeled CPI + 4% hurdle | 7.3965% |
| Broad-only stress (−25% to VT) | −13.0000% / $13,000,000 loss |
| Walmart-only stress | −0.0261% / $26,137 loss |
| Incremental Walmart loss after broad shock | −0.0196 percentage points / $19,603 loss |
| Combined stress on $100 million | −13.0196% / $13,019,603 loss |

[Integrated export](../outputs/integrated_review.json) · [Meridian optimization and estimates](../outputs/phase2_results.md) · [Mandate and sensitivity analysis](../outputs/phase4a_decision_support.md)

Walmart’s V3 discounted cash flow uses 7.00% historical WACC and 2.50% terminal growth. The unapproved 8.1675% WACC case changes the discount rate and illustrates valuation sensitivity. Both are conditional diagnostics. Terminal value accounts for about 82% of baseline enterprise value. The discount-rate evidence and release vintages, share denominator, debt and lease treatment, noncontrolling interests, nonoperating investments, and working capital assumptions need further review before using the model for fair value or a Walmart trade. [Corporate finance evidence](../CAPSTONE_STAGE3B_REPORT.md)

The downside-to-base DCF ratio implies an 11.921% hypothetical Walmart repricing. Vanguard’s July 31 holdings, filed September 28, give Walmart a 0.421645% weight in the VT fund series, or about 0.219255% of Meridian’s modeled portfolio. The issuer repricing applies to that remaining exposure after the broad shock, avoiding a second charge on value already lost. The $19,603 incremental loss explains a small part of the total. The broad shock alone crosses the provisional −10% paper-review trigger. Walmart affects loss attribution and the evidence needed to clear integrated review. Meridian’s optimizer sets the four ETF weights independently. The −25% shock, −10% paper trigger and 90-day holdings-age limit are provisional. [Vanguard SEC filing](https://www.sec.gov/Archives/edgar/data/857489/000085748926000275/vg_totalworldsckindx.htm) · [Integrated stress method](../CAPSTONE_STAGE3C_REPORT.md)

The stress is instantaneous. The return model uses 59 historical monthly returns through September 30, retrieved after the cutoff, and the net estimate deducts one modeled transition cost from a hypothetical start. Its roughly 5.5 basis point cushion over the modeled hurdle provides limited comfort on a rolling five-year after-cost CPI + 4% objective. BIL rises to 80% in the 36-month sensitivity. Actual holdings, turnover, costs, reserve funding, position-sized liquidity, issuer and ETF derivative treatment, and the annual loss provision remain open. [Financial design](CAPSTONE_FINANCIAL_DESIGN.md) · [Mandate evidence](../outputs/phase4a_decision_support.md)

## Reversal conditions and monitoring

- **HOLD → consider a funded pilot.** Confirm starting holdings, applicable issuer and derivative rules, the reserve and five-day liquidity tests, actual turnover and costs, and the CPI and annual loss policy interpretations. Require a robust after-cost case across agreed windows and stresses, and a separate vote on pilot size, duration, authority and documented stop conditions. A confirmed hard-rule breach without an approved remedy would instead support rejection.
- **REVISE → consider approval for the reviewed decision scope.** Reproduce the output from a clean installation, verify input dates and valuation evidence, approve the assumptions and intended use, and independently substantiate and close or resolve material evidence-review findings. The deterministic review is **REVIEW_REQUIRED**. The saved Purdue manual review is separately **BLOCKED_MATERIAL_FINDINGS**. The locked run at a −35% equity shock produced a $18.217 million combined loss and kept both recommendations unchanged. The student reports an instructor waiver of the AI-off prediction requirement, which remains unconfirmed. [Validation record](validation-and-ai-use.md) · [Locked result](../CAPSTONE_STAGE5B_REPORT.md)
- **Proposed monitoring.** Before each paper review, the analyst checks data vintage, holdings age, stress and open evidence. Before any proposed trade, operations verifies reserve, liquidity and turnover against confirmed policy. During a pilot, if approved, report these checks and rolling after-cost performance at each scheduled committee review. Escalate a paper-trigger breach for human review and halt any affected clearance when a required input is invalid or a confirmed hard rule fails.

Record both decisions and schedule the follow-up after investment staff and operations return the evidence package.
