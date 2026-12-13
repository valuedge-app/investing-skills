# What exposure did the second fund actually add?

This is an original audit using [FINRA on concentration](https://syndication.finra.org/content/concentrate-concentration-risk-0), the [SEC fund guide](https://www.sec.gov/files/investor/pubs/sec-guide-to-mutual-funds.pdf) and [SEC examples of daily leveraged objectives](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/leveraged-investing-strategies-know-risks-using-these-advanced-investment-tools). All figures below are hypothetical.

## Reconcile before looking through

- Record source, share class, currency, holding date and publication date. A new factsheet can report an old portfolio. Compare constituent snapshots from the same date where possible. Flag stale comparisons.
- Convert units × quote × base currency per quote currency to base value. Include cash. Check that a traded depositary receipt's quote is already per receipt before using its conversion ratio. Example, 10 receipts at EUR 30 times USD 1.10 per EUR equal USD 330. Multiplying again by underlying shares per receipt doubles exposure if the ratio is two.
- For plain, long-only weights, replace each fund with its holdings. Add direct issuer weight to the sum of fund weight times constituent weight. Consolidate share classes by issuer for default exposure while keeping a separate security-level view for liquidity. Recursively expand nested funds once per ownership path. Stop at circular or opaque holdings and tag the residual. Do not add the fund itself back.
- Keep an unexpanded benchmark column. A fund can match its benchmark and still load heavily on a single company. For derivatives, separate collateral, contract notional, delta exposure and stressed nonlinear losses. Reconcile gross and net exposure separately. The simple long-only method below cannot handle these.

## A hard lower bound changes the decision

A USD 100,000 account holds 50% broad fund, 30% theme fund, 10% direct A and 10% cash. Broad reports A 8% and B 4%. Theme reports A 30% and B 10%. Remaining holdings are unavailable.

- A contributes 4 + 9 + 10 = 23 percentage points. B adds 2 + 3 = 5. Cash accounts for 10. Unmapped weight is 44 + 18 = 62.
- If the user's issuer ceiling is 20%, the breach is already established. If it is 25%, no clearance follows from these partial disclosures. Other share classes might be in the residual.
- In a scenario where identified A falls 40% with everything else flat, the contribution is −9.2% of the account. This isolates a channel. It cannot bound total losses under joint moves.
- Replacing 10 percentage points of theme with broad reduces **known** A by 2.2 points. Check the full books, taxes and mandate before considering this scenario.

Optional Python 3 check from the skill directory, using only local code and synthetic inputs:

```python
from scripts.overlap import audit
w = {"broad": .50, "theme": .30, "A": .10, "cash": .10}
f = {"broad": {"A": .08, "B": .04}, "theme": {"A": .30, "B": .10}}
known, unmapped = audit(w, f)
```

The function treats positions absent from the fund map as direct. Supply an empty map for a wholly unknown fund. Use flattened holdings, unique canonical labels, decimal weights and no short positions. Manual multiplication works identically.

## Compare two ETF candidates

1. Identify the exposure sought, index rule, concentration caps, rebalance calendar, replication, securities lending, domicile, distribution policy and currency hedge. A listing currency does not identify the issuer's cash-flow currency.
2. Sum the smaller weight in each common holding for long-only normalized funds. With 60 A/40 B versus 20 A/80 C, the overlap is 20%. With the partial disclosures above, the lower bound is 8 + 4 = 12% of a normalized fund. Distinguish pairwise overlap from incremental account concentration.
3. Compare matched distribution-adjusted NAV returns with the same benchmark variant and currency. Mean periodic fund minus index return measures average drag or benefit. Sample standard deviation of those differences measures tracking error in that period. With active returns of −2, −1 and 0 basis points, the mean is −1 and sample spread is 1 bp. Fees already reflected in NAV returns should not be deducted twice.
4. Contrast expected holding period and trading friction. At a 99.90 bid and 100.10 ask, the spread over the midpoint equals 20 bp. Under unchanged quotes that is roughly the round-trip spread cost. A 10 bp yearly fee advantage takes about two years to offset 20 bp **additional** trading friction, ignoring compounding and other differences. Compare synchronized price and NAV. A closed overseas market can make reported NAV stale.
5. Inspect reset horizon. An index moving 100 → 110 → 100 ends flat. An idealized 2× daily fund moves 100 → 120 → 98.18. The reset path matters. Avoid linear multi-day forecasts.

## Distinct holdings can fail together

Request simultaneous base-currency total returns at equal frequency. Exclude stale observations explicitly, report the shared sample size and compare several preselected horizons and down markets. Correlation is sample covariance divided by both sample standard deviations. It is undefined with zero variation. Three returns of −2%, 0%, 2% and −1%, 0%, 1% have correlation +1 despite different magnitudes. Three points cannot establish persistence.

For two assets, variance equals the sum of squared weighted volatilities plus twice their product times correlation. Two equally weighted assets with 20% annual volatility each have portfolio volatility about 14.14% at zero correlation and 20% at +1, assuming consistent estimates. Equal capital weights need not imply equal risk.

A concentrated exposure can be intentional. Ask which independent liability, income stream or hedge offsets it, and whether the hedge would still be liquid under the same stress. Without a return sample, present a common-driver scenario only.
