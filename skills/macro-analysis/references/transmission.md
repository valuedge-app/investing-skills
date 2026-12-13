# From release to exposure

This original workflow draws on [FRED's vintage policy](https://fred.stlouisfed.org/help/data/understanding-the-data/how-does-fred-update-its-database/), [NBER's US cycle methodology](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions), [Federal Reserve research on heterogeneous financing conditions](https://www.federalreserve.gov/econres/feds/firm-financial-conditions-and-the-transmission-of-monetary-policy.htm) and [FINRA on duration](https://syndication.finra.org/content/duration-what-interest-rate-hike-could-do-your-bond-portfolio). Figures below are hypothetical.

## Reconstruct the information set

Record the observation period, release timestamp with time zone, prior print, revised prior, new print, pre-release estimate with timestamp and same-window price response. Check level versus change, month-on-month versus year-on-year, seasonal adjustment, real versus nominal, and annualized versus quarterly reporting. A 1% quarterly gain repeated for four quarters gives (1.01)^4 − 1 ≈ 4.06%, a scenario rather than a known annual gain.

Suppose payroll additions were initially 150 thousand, revised to 90 thousand, with a new print of 130 thousand against a 160 thousand consensus. Growth accelerated by 40 thousand relative to the revised prior, surprised by −30 thousand, and the historical starting point fell by 60 thousand. Calling the release simply stronger erases two facts. Without a dated expectation, report change only. Use the vintage available at the decision time in simulations.

## Diagnose the cycle without hindsight

Record direction, persistence and breadth across real household income, employment, real spending, industrial output and sales. Compare quarterly output and income measures. A single contraction in factories alongside rising household income and services employment suggests sector weakness. A persistent, broad decline across those measures raises concern. Check strikes, weather, tax timing and revisions. US NBER turning points are retrospectively assessed. Do not assign an official phase from two GDP prints or import US criteria blindly into another country.

Separate **level**, **direction** and **surprise**. Falling inflation can coexist with rising prices. A price index moving 100 → 110 → 115.5 over equal yearly intervals shows inflation slowing from 10% to 5%. Ask whether weaker demand or better supply drove the slowdown. Compare volumes, inventories, delivery times and margins before assigning a cause.

## Map rates to specific contracts

A policy announcement, overnight funding benchmark, long government yield and borrower spread can move differently. One basis point equals 0.0001 in decimal rates. Split the curve by tenor, then trace reset lags, floors, caps, swap terms, currencies and maturities.

- A company has 200 million of floating debt, 80 million fully fixed by matching swaps and 20 million in deposits repricing one-for-one. A sustained 100 bp increase adds 1.2 million annual expense and 0.2 million deposit income, a net 1 million pretax drag. A six-month delay on debt but immediate deposit reset gives first-year drag 0.6 − 0.2 = 0.4 million. Verify hedge maturity and whether cash is available.
- Fixed debt of 50 million refinanced from 4% to 7% adds 1.5 million annualized only upon renewal. If the new yield already includes the credit spread, adding the spread again exaggerates stress.
- For a small parallel move, approximate fractional bond price change by negative modified duration times decimal yield change. Duration 6 and +50 bp imply −3%. If a matching credit spread widens another 40 bp with equal rate and spread sensitivities, the approximation becomes −5.4%. Large shifts, callable debt and changing cash flows require repricing. Add coupon and carry separately for horizon returns.

## Explain an apparent contradiction

A central bank cuts 25 bp when 50 were expected. A long yield rising is consistent with a less accommodative surprise, stronger growth news or a higher term premium. Check short-rate futures before and after, synchronized long real yields and inflation compensation, and co-released guidance. Without that evidence avoid a causal verdict.

The [St. Louis Fed breakeven series](https://fred.stlouisfed.org/series/t10yie) compares nominal and inflation-linked yields. At 4.5% nominal and 2% real, compensation is 2.5 percentage points. The [Federal Reserve explains liquidity and risk premia](https://www.federalreserve.gov/data/yield-curve-tables/feds200805_1.html). A 20 bp increase can reflect those premia even if expected inflation is unchanged. Verify comparable tenors and timing.

For an equity, pair the discount-rate shock with revenue, margin, financing and reinvestment changes. Stronger demand can offset tighter financing for one issuer while highly leveraged peers face refinancing stress. Preserve separate channels to avoid counting interest twice in unlevered cash flows.
