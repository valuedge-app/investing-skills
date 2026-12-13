# Choose a measurement that can answer the question

All inputs below are fictional. Recalculate on matching dates and quote units. Never infer ownership, conviction or guaranteed support from a benchmark price.

## Where was activity concentrated after a known event?

- Anchor the observation to a documented event timestamp, such as the first eligible trade following a public release. Choose beforehand whether to include extended hours. For a normal session VWAP, reset at each session. For anchored VWAP, retain the series from the anchor.
- Trade data give the sum of trade price times shares divided by total shares. For bars, approximate price with (high + low + close) / 3 and weight by bar volume. Mark this as an approximation. Reject negative volume, missing intervals and an anchor that straddles an unsplittable bar. Zero cumulative volume gives no answer.
- Two bars with high, low, close and volume of (11, 9, 10, 100) and (13, 11, 12, 300) give typical prices 10 and 12. The weighted result is 11.50. Equal weighting would give 11. A third quote at 11.20 lies below the anchored average, even though it exceeds the first bar price.
- A large auction can dominate the calculation. If separately identifiable, show sensitivity excluding it. A closing price above the line cannot tell you how many holders remain profitable. Shares can change hands repeatedly.

## Did the move outperform?

Compare cumulative returns over identical endpoints. Use the same currency and return convention for asset and benchmark. Relative change is (ending asset / starting asset) / (ending benchmark / starting benchmark) − 1. Price 50 to 55 versus index 100 to 104 gives 10% absolute momentum, 6 percentage points excess return and 5.77% relative change. A fall of 4% against a 10% benchmark fall gives positive relative performance of 6.67% despite a loss. Relative strength against a benchmark differs from a stock's RSI oscillator. A favorable currency move can explain local versus common-currency disagreement.

## Is volatility masking direction?

For true range take max(high, prior close) minus min(low, prior close). A prior close of 100 followed by high 108 and low 106 gives 8, despite a two-point intrabar span. For a Wilder-style average true range, seed with the mean of n valid ranges and update as ((n − 1) × prior ATR + latest range) / n. With n = 3 and prior ATR 5 the updated value is 6. Divide by current price for a scale comparison only when positive. A split can mimic a volatility shock.

## Is volume credible?

Use current volume divided by median volume at equal elapsed session time across previous comparable sessions. With 300,000 shares versus a prior median of 200,000 the ratio is 1.5. Report sample size. Exclude mismatched half-days and describe halts. High activity with a wide spread need not provide cheap execution. Request contemporaneous bid, ask and depth at the relevant size.

**Method sources.** [Shannon on event anchors](https://alphatrends.net/archives/use-anchored-vwap-avwap/), [StockCharts bar approximation](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/volume-weighted-average-price-vwap), [relative comparison](https://help.stockcharts.com/data-and-ticker-symbols/ticker-symbols/ratio-and-difference-symbols) and [true range](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/true-range). The volume baseline is a local design choice.
