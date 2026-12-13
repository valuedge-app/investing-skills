# Trade setup auditor

## Audit sequence

1. Record the data cutoff, setup family, direction, holding window and event calendar. Is the sector moving with the broad market? A breakout shared by the entire industry is weak evidence of stock-specific demand. Check the relative move.
2. Freeze the level, observation interval, volume baseline and invalidation. For illustration, require volume above the median of 20 prior complete comparable sessions. A close at 50.30 above 50 resistance on 0.6 million shares against a median of 1 million passes price and fails participation. A half-day makes that baseline suspect. A later price rise cannot rewrite the failed test.
3. A close-based signal is known only after the close. Use the next feasible quote with evidence of depth. Reject an assumed fill at the signal close unless the decision actually preceded it. Compare spread, liquidity at size and halt history. For short scenarios verify availability, borrow expense, recall risk and the uncapped adverse tail.
4. Define the premise failure, time expiry, target rationale and event exception. If the next earnings release occurs before the expected exit, compare excluding the trade with explicitly retaining event risk. Avoid estimating a tail from unrelated calm sessions.
5. Calculate payoffs after all-in execution drag. Count spread and slippage only once. If using actual fills, subtract only remaining charges. A filled limit cannot be assumed from a touch.
6. Search for contrary evidence. Retest the same rule on unseen dates and failed candidates using an investable universe available at each date. Report the sample, costs, maximum drawdown and a matched benchmark. Without such evidence the setup's expected return remains unknown.

## Synthetic long scenario in USD per share

Suppose the reference entry is 50, the ordinary failure exit is 48, the target is 54 and estimated total round-trip friction is 0.20 in each path. Treat these as pre-cost reference prices.

| Scenario | Calculation | Net result |
|---|---|---|
| Target | 54 − 50 − 0.20 | +3.80 |
| Ordinary loss | 48 − 50 − 0.20 | −2.20 |
| Gap exit at 44 | 44 − 50 − 0.20 | −6.20 |

Ordinary reward divided by ordinary risk is 3.80 / 2.20 = 1.73. In a two-outcome model the break-even win fraction is 2.20 / (3.80 + 2.20) = 36.67%. This is a hurdle, not an estimated win rate. If 10% of losses were gaps of this size, a hypothetical sensitivity only, average loss would rise to 2.60 and the hurdle to 40.63%. A reference entry of 52 instead of 50 cuts net upside to 1.80 and increases ordinary loss to 4.20. The same chart no longer offers the original trade economics.

Ask which assumption has evidence. If price gaps through 48, a stop can execute worse and a stop-limit can remain unfilled. The 44 stress is an example, never a maximum loss. See the [SEC investor bulletin on stop orders](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-15).
