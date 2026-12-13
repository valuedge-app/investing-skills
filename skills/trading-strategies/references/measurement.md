# Use the denominator the question calls for

Examples are synthetic. Supply one JSON object on standard input to Python 3.10+ running scripts/research.py. Use only sanitized numeric data. The functions do arithmetic on aligned observations, without checking dates or generating trades.

## Per trade

Net P&L = signed quantity × (exit fill − entry fill) minus remaining explicit costs, borrow and financing plus signed cash distributions. Capture slippage once. For a linear long, 100 units from $50 to $53 less $10 costs nets $290. Divide by the fixed dollar risk planned at entry, e.g. $200, to get +1.45R. Do not reset risk after a worse fill. Flag a missing or zero risk basis. Aggregate partial exits to the original decision.

~~~json
{"mode":"trades","net_r":[1,1,1,1,-6]}
~~~

Win rate counts positive outcomes over all completed trades including flats. Mean win and absolute mean loss use their respective subsets. Expectancy = frequency of wins × mean win − frequency of losses × loss magnitude. Profit factor is total gains divided by gross loss magnitude, undefined without losses. This calculator reports it in R units. Recalculate from dollar results to measure dollar profitability when risk sizes differ.

The example wins 80%, loses 0.4R on average and has profit factor 4/6. A sequence of +4, +4, −1, −1, −1, −1 wins one third yet earns 2/3 R per trade. A strategy losing ten small trades before one large win can still violate a cash limit before that win. These tiny sequences explain arithmetic only.

## Per period

Require equally spaced net portfolio returns after transaction costs, including idle cash, marked open risk, distributions and any financing. Remove external flows by splitting at flow times and chaining subperiod returns. Align benchmark dates exactly. Supply decimal, constant per-period risk-free rate rf and minimum acceptable return target, periods per year K, and fraction of each interval with any exposure.

~~~json
{"mode":"performance","returns":[0.2,-0.1,0.2,-0.1],"benchmark":[0,0,0,0],"periods_per_year":4,"rf":0,"target":0,"exposure":[0.5,0.5,0.5,0.5]}
~~~

- Chain wealth W from 1 by multiplying by 1+r. Total = final W−1. CAGR = final W^(K/n)−1, withheld under one year. Use actual elapsed years for irregular intervals outside the calculator.
- Drawdown at t = 1−W(t)/running peak including starting equity. Take the largest D. Recovery needed from trough = D/(1−D). Calmar here uses same-window CAGR/D. Give the window and distinguish unrecovered losses. A +100%, −60%, +50% sequence ends 20% up yet breaches a 30% maximum loss mandate. Period-end marks can miss deeper intraperiod losses.
- Sharpe here = √K × (mean return − rf) / sample standard deviation. Limit use of scaling to sufficiently independent stable excess returns. For serial dependence, report unscaled frequency and estimate uncertainty in blocks or use aggregated non-overlapping returns. See [Andrew Lo, The Statistics of Sharpe Ratios](https://traders.studentorg.berkeley.edu/papers/The-Statistics-of-Sharpe-Ratios.pdf).
- Sortino convention = √K × mean return above target divided by the root mean square of min(0, r−target) across **all** periods. Scaling is a convention under simplifying assumptions. Compare only matching definitions and targets. See [CFA Institute on the Sortino ratio](https://rpc.cfainstitute.org/-/media/documents/code/gips/the-sortino-ratio.pdf).
- Exposure diagnostic = mean periodic excess return divided by mean time fraction exposed. This is a descriptive normalization. It ignores leverage, intensity and timing. Compare against a cash-plus-benchmark mix at similar risk and report raw results too.
- Zero denominator gives an undefined ratio. Stop for a wipeout, an invalid return below −100% or a balance-sheet breach. Do not silently omit that period or restart capital.

For the sample, wealth ends at 1.1664 against 1, CAGR 16.64%, drawdown 10%, recovery 11.11%, Calmar 1.664. Mean 5%, sample volatility √0.03 and downside deviation √0.005 give scaled ratios 0.577 and 1.414. Half-time exposure gives a 10% excess-per-unit-time diagnostic. Alternating quarters demonstrate why the scaled figures carry little inferential weight.
