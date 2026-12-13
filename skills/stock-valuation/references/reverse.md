# 21, 27 • What must go right?

[Mauboussin and Rappaport](https://www.expectationsinvesting.com/) motivate studying expectations in market prices. The following is our own conditional model. A price permits many combinations of growth, margins and risk. It cannot reveal a unique consensus.

1. Freeze a dated price and convert to operating EV by unwinding the claim bridge in the valuation lab. State what the company already earns. Select one unknown. Obtain industry and historical comparisons on the same definitions, excluding hindsight.
2. Define a feasible interval from capacity, pricing, churn, customer needs and funding. Show endpoint valuations. When no solution lies between them, report the gap. If adding growth destroys value, inspect a grid and identify all crossings before solving. A solver finding a number is insufficient.
3. At a fixed path, project sales from last sales × (1+growth), then EBIT = sales × operating margin. This simplified illustration approximates annual cash tax as positive EBIT × tax, ignores loss carryforwards and treats net investment as positive incremental sales divided by sales per unit of new capital. No automatic cash release on contraction. This is unsuitable for runoff, lumpy investments, significant losses, or businesses with different economics. Use explicit cash-flow schedules instead.
4. Mature year N+1 FCFF = ending sales × (1+g) × final margin × (1−tax) × (1−g/terminal incremental ROIC). This assumes an immediate shift to mature returns. Fade returns explicitly if it matters.
5. Vary only the chosen driver while discounting again. For a continuous increasing valuation with a bracketed root, compare the midpoint against the target and retain the half that brackets it. Repeat until the difference is immaterial. Coarse grid checks cannot prove monotonicity. Compare the resulting EV with target and inspect the implied reinvestment.
6. Solve again under a different margin and cost of capital. Check physical feasibility, funding gap and competitor response. Finish with a near-term observable that would challenge the answer.

## Synthetic case • Cedar

EV 200, initial revenue 100, five annual periods, sales/new capital 2, tax 25%, terminal growth 2%, terminal incremental ROIC 12%. At 10% sales growth and 20% operating margin, first-year revenue is 110, NOPAT 16.5 and required investment 5. First-year FCFF is 11.5. Incremental NOPAT from an initial 20% margin is 1.5 on 5 invested, implying 30% incremental return if investment and benefits coincide. Ask what protects that return before accepting it.

At 10% WACC the five annual flows are 11.5, 12.65, 13.915, 15.3065 and 16.83715. Next cash is 20.5340025. Implied EV is 211.65 including 159.38 of discounted terminal value, about 75%. If market EV is 200, fixed 20% margin requires about 8.18% growth. Fixing growth instead at 10% requires about 19.01% margin. At 10% growth and 20% margin, the required terminal reinvestment fraction is 1 − (200−52.2727) × 1.1^5 × 0.08 / (161.051 × 1.02 × 0.20 × 0.75), implying roughly 8.8% terminal incremental return at 2% growth. These are alternative explanations.

| Flat EBIT margin | EV at 8% WACC | EV at 10% | EV at 12% | Required sales CAGR for EV 200 at 10% WACC |
|---|---:|---:|---:|---:|
| 16% | 225.7 | 164.8 | 128.5 | 16.64% |
| 20% | 288.2 | 211.6 | 166.1 | 8.18% |
| 24% | 350.6 | 258.5 | 203.6 | 2.10% |

The grid holds growth at 10% except the final column. Suppose capacity can compound only 6% with stable prices and no outsourcing. Then the middle case needs pricing, capacity expansion or a better margin. Ask whether signed orders, retention and funded projects support that combination. Higher volume bought through discounts could invalidate both the margin and investment assumptions.

## Excellent business, disappointing return

Synthetic three-year example. Revenue grows from 100 to 133.1, net margin stays 20%, diluted shares rise from 10 to 11. EPS moves from 2 to 2.42. A multiple decline from 40× to 25× takes price from 80 to 60.50. With cumulative dividends of 3 held in cash, total return is −20.625% before taxes and costs. A 35× exit implies 84.70 and +9.625% including cash. Check whether retained earnings actually funded expansion or issuances subsidized it. Do not layer repurchase yield on top of the share-count effect.
