# Which cash can reach common shareholders?

Use this worksheet when two notes describe overlapping pools of money. Every number below is fictional. The framework is an original extension of the [equity bridge](bridge.md). It assumes an operating value calculated before surplus cash and financing claims. Depository institutions need a different valuation approach.

## Work from the notes

Start with one dated consolidated balance. Trace each restriction to a row inside that balance. A cash flow statement may combine balances shown separately on the balance sheet. Confirm ownership, release conditions and offsetting obligations. Preserve an unknown overlap as an unknown.

| Record at the same date | Amount in EUR millions | Within starting balance? | Overlaps with | Already modeled elsewhere? |
|---|---:|---|---|---|
| Total cash including restricted balances | 80 | Yes | All rows below | No cash income in operating value |
| Safeguarded customer funds | 50 | Yes | 40 of restricted cash | Matching customer liability excluded from debt |
| Restricted cash | 45 | Yes | 40 of customer funds | No release value assumed |
| Required operating balance | 13 | Yes | Neither pool | Needed to sustain operating cash flows |

Copy the rows and add each source, note number, release date and currency. Before computing, remove any amounts reported outside the starting balance. Count each unavailable euro once. A missing note does not establish a zero overlap.

## Work the case

1. Exclude the union of the two unavailable pools. It equals 50 + 45 − 40 = 55. That leaves 25. Reserving 13 leaves 12 of surplus cash. A naive subtraction of both pools understates available cash by 40.
2. Carry 12 to the [bridge](bridge.md). Operating value of 200 plus 8 of separate investments less financing and other claims of 60 leaves 148 before surplus cash. Common equity equals 160. Divide by 20 million ordinary shares for EUR 8 per share. A receipt representing two shares at USD 1.25 per EUR is worth USD 20 under these assumptions.
3. Counting all 80 instead produces USD 28.50 per receipt. The full USD 8.50 difference comes from cash classification. Check the bridge backwards. USD 20 divided by 1.25 and by two, times 20 million shares, gives EUR 160 million.

## Hide the overlap note

Assume 13 is separately identified within the 80 and unavailable to both pools. The pools together can use at most 67. Their intersection must therefore be at least 50 + 45 − 67 = 28 and cannot exceed 45. Surplus cash ranges from 0 to 17. The resulting conditional range per receipt is USD 18.50 to USD 20.625 before rounding. Ask for the custodian reconciliation to narrow it. This is a bound on one assumption with all others fixed, not a confidence interval.

**Change the facts.** If a release schedule returns some collateral to the company, model the timing and any linked obligation separately. If the starting 80 already excludes restricted cash, rebuild the rows. If the operating reserve is a target with a shortfall, show the funding requirement separately. Never force the example's range onto a different perimeter.
