# What a Walmart valuation can tell a portfolio committee

**AI use.** I used OpenAI Codex and ChatGPT to help develop and test the system and draft documentation, including this post and the memo. Purdue GenAI Studio generated evidence-review findings. ChatGPT also helped draft the analyst dispositions and the locked prediction. [Validation and AI-use record](validation-and-ai-use.md)

**Ownership and use.** I am responsible for the analysis and decisions. This is an educational project and does not constitute investment advice.

## The decision I wanted to support

In my Walmart project, I could see how operating assumptions affected the value of one company. In my Meridian project, I could see how four ETFs worked together in a portfolio. The capstone brought those questions together for a hypothetical investment committee. If Walmart were repriced in a downturn, how much would Meridian lose through its ETF holdings, and would that change what the committee should do?

I kept the Walmart V3 discounted cash flow model and Meridian’s four-ETF optimizer. The Streamlit app puts both decisions, the allocation and the scenario losses on the first screen. It also lets a reviewer trace the valuation, historical holdings and portfolio numbers. The review uses October 5, 2026 as a retrospective cutoff. The repository includes the executed results so someone can review them before installing the app. [README](../README.md) · [Frozen output](../outputs/integrated_review.json)

## How the financial models connect

At the historical 7.00% WACC and 2.50% terminal growth rate, the Walmart downside, base and upside estimates were $32.40, $36.78 and $44.00 per basic share. An unapproved 8.1675% WACC sensitivity lowered the base estimate to $27.95. The valuations are conditional on the model inputs. Terminal value accounts for about 82% of baseline enterprise value, and the evidence for discount-rate inputs, the equity bridge and the share count needs more work. [Corporate finance evidence](../CAPSTONE_STAGE3B_REPORT.md)

Using the unrounded numbers, dividing the downside valuation by the base valuation and subtracting one gives an 11.921% hypothetical Walmart decline. Vanguard’s July 31 holdings report, publicly filed September 28, puts Walmart at about 0.422% of the VT fund series. Meridian’s baseline has 52% VT and 48% BIL, with no IEF or LQD, so Walmart represents about 0.219% of the whole portfolio. The annualized historical model estimates 7.50% gross return, 7.45% after one modeled transition cost and 7.82% volatility. Those estimates leave little cushion above the modeled 7.40% hurdle and do not establish rolling five-year after-cost performance. [Vanguard filing](https://www.sec.gov/Archives/edgar/data/857489/000085748926000275/vg_totalworldsckindx.htm) · [Meridian results](../outputs/phase4a_decision_support.md)

On the hypothetical $100 million portfolio, a 25% decline in VT alone costs $13 million. Applying the Walmart shock to the remaining Walmart exposure adds about $19,603, bringing the combined loss to roughly $13.020 million. The application uses the post-shock position so it does not charge twice for the same exposure. The broad shock already crosses the provisional 10% loss trigger for paper review. The Walmart number helps explain the loss and which evidence the committee needs. ETF weights still come from Meridian’s optimizer. [Integrated stress results](../outputs/integrated_review.json)

## Checking the system and the AI review

Purdue GenAI Studio reviews a packet of financial evidence for gaps and concerns. Each structured finding must cite evidence IDs that exist in the packet and specify why it matters and what the analyst should check. After two API responses failed validation, a Purdue response was saved through the manual fallback. The record contains eight dispositions, including three corrections. Seven material findings remained open, with zero unreviewed, so evidence-review readiness stayed blocked. That changes whether the review is ready for use. The underlying financial numbers and recommendations come from the deterministic engine. ChatGPT helped draft the original dispositions. In a separate check, I reviewed the SEC filing and Meridian’s mandate and recalculated Walmart’s common-stock exposure. I kept Finding 3 open because the exposure calculation leaves indirect derivative exposure and policy interpretation unresolved. [AI review evidence](../CAPSTONE_STAGE5A_REPORT.md) · [My source check](finding-3-source-verification.md)

A failure test checks that missing or late holdings availability blocks the combined result while retaining the broad-only result. The published changed-input experiment increased the broad equity decline from 25% to 35%. The combined loss rose to about $18.217 million while the incremental Walmart loss fell to about $16,989 because less of the position remained after the broad shock. The recommendations stayed the same. ChatGPT helped with the prediction. I reported an instructor waiver of the AI-off requirement, which has not been independently confirmed. [Validation index](VALIDATION_INDEX.md) · [Locked experiment](../CAPSTONE_STAGE5B_REPORT.md)

## What I would ask the committee to do

My recommendation is **HOLD funded deployment** and **REVISE before decision-use approval**. I would ask for a paper rehearsal while the committee verifies actual holdings, trade costs, liquidity and unresolved policy terms. I would revisit system approval after a clean reproduction, agreement on assumptions and a source check on the material findings. The project gives the committee a way to see how a corporate scenario reaches a portfolio result and where the evidence stops. [Decision memo](decision-memo.md)
