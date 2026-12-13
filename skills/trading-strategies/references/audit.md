# The strategy destruction test

This is an original audit sequence. Selection bias and performance degradation are documented in [Bailey, Borwein, López de Prado and Zhu](https://scholarworks.wmich.edu/math_pubs/42/) and [research on optimized stock portfolios](https://ssrn.com/abstract=2739335). These checks cannot establish a future edge.

## Before looking at results

- [ ] State mechanism, counterparty, signal decay, competing explanation and a result that would change your mind. Set limits for net performance, turnover, loss, capacity and uncertainty before selecting parameters.
- [ ] Freeze point-in-time eligibility, delistings and membership. Include failures and actual delisting proceeds where available. Ask which historical constituents are missing. Record data versions, exchange sessions, holidays, time zone, reporting lags and publication timestamps.
- [ ] Write a complete signal, execution, sizing and exit rule including ties, cash, rejected orders, halted sessions, missing quotes and concurrent signals. Label every alternative tried, including abandoned ticker lists and date windows.

## Recreate a single trade

1. Inspect one decision with only information released by that instant. A quarterly fiscal end is earlier than many filing dates. Use vintages available then. Fit scalers, imputation and inclusion filters on training data only.
2. Match price adjustments to holdings. A two-for-one split doubles shares and halves economic unit price before market movement. Unadjusted stops can fire spuriously. Use raw tradable prices with actual share and dividend events or a consistently adjusted research series. Never credit dividends twice.
3. A closing signal typically cannot use that same definitive closing print as an executable fill. Shift to a plausible later price. If both exit barriers lie within one bar, show adverse-first and favorable-first bounds or obtain timestamped intrabar data. Ignore any return earned before the fill.
4. Include commissions, spread, slippage by liquidity and volatility, impact, borrow and financing. Check available size, recalls and partial fills against contemporaneous evidence. A touched limit price cannot prove queue priority. Stress one extra bar, wider spreads and lower capacity.

## Try to break the finding

- [ ] Compare dated, compounded net results against an investable total-return benchmark using the same cash flows, currency and date limits. Show cash yield, beta, exposure, turnover, drawdown and trade count. A defensive mandate may prefer lower drawdown despite underperformance.
- [ ] Vary neighboring parameters and start dates. Drop the largest winner, costlier venues and each dominant year in turn as diagnostics. Keep the original record. Surface dependence on sector, trend, volatility and one-off events.
- [ ] Examine full search breadth and a frozen holdout. A rule can be genuinely regime sensitive. Test whether the regime could have been identified before the trade. A label based on subsequent performance is leakage.
- [ ] Reconcile sample count to every signal including skipped fills. Keep invalid tests out of the performance claim and retain them in the research log.

## Worked rejection

Hypothetical breakout. Freeze an order for the next open after a close above the previous 20 completed highs. The signal closes at $100. Next open is $104 and the scheduled following exit is $103. The claimed $3 gain becomes a $1 loss before costs. Even a real predictive signal is unusable at the claimed price. An order submitted before the auction using only previously known inputs would be a different test.

A second setup returns $0.12 gross per share on average. Two $0.04 adverse fills and $0.05 total commission yield −$0.01. If the gross figure already uses real bid/ask fills, charging that spread again could reverse the conclusion incorrectly. Ask for the exact price field.

Synthetic search example. Out of 100 independent true-null tests each with 5% false-positive probability, the chance of at least one false positive is 1−0.95^100 ≈ 99.41%. Correlated variations violate independence. This number is neither the probability a particular model is false nor the academic probability of backtest overfitting. If 500 variants produced one leader beating buy-and-hold by 12 percentage points in development and trailing by 5 in validation, the win could reflect chance. Record both, inspect the search, and require fresh evidence. Retuning after validation consumes it.
