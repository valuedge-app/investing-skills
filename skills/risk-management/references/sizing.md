# One budget, two exits

An exit threshold creates a decision. Executable losses depend on the next available price. A market stop can slip and a stop limit can remain unfilled. See [FINRA notice 16-19](https://www.finra.org/sites/default/files/notice_other_file_ref/Regulatory-Notice-16-19.pdf). The dual-exit worksheet below is our own stress convention.

## Shares and cash

Use one currency and price basis. Take whole shares of unlevered linear instruments. For a long require stress exit ≤ stop < entry. For a short reverse the inequalities. A short can lose beyond any chosen stress and requires separate margin, recall, dividend and borrow analysis. For options, inverse products, leveraged instruments or futures, request the contract terms and a repricing scenario including margin. Skip this share formula there.

For each exit X compute loss per unit = |entry − X| + round-trip variable costs. Include spread, adverse slippage and per-share commissions once. If entry and exit are executable fills, remove costs already embedded. Let B equal equity × user risk fraction, capped by any remaining group or account loss allowance. Reserve round-trip fixed charges F before dividing. Floor max(0, B − F) divided by unit loss. Compute both sizes and take the smallest of these, floor(entry capital cap / entry), and the supplied liquidity limit. Deduct any entry fees from the available capital cap first. Zero shares means no fees. Costs that increase with quantity require re-quoting and recalculation.

Illustration in dollars, piped as a single JSON object to Python 3.10+ running scripts/risk.py on standard input. All examples are hypothetical.

~~~json
{"mode":"size","equity":50000,"budget_fraction":0.01,"entry":50,"stop":48,"stress_exit":45,"round_trip_per_share":0.1,"fixed_fees":2,"capital_cap":10000,"liquidity_shares":120}
~~~

The $500 budget covers 237 shares under the ordinary exit, 97 under stress, 200 under entry capital and 120 under liquidity. At 97 shares loss is $205.70 or $496.70. At 120 shares the ordinary exit fits but the shock costs $614. A deeper gap through $40 still breaks the budget. Test whether the stress is plausible for the next catalyst and whether the exit could be delayed.

## Volatility

True range equals the largest of high minus low, absolute high minus prior close and absolute low minus prior close. Start with the mean of the first N true ranges. Wilder smoothing adds (new range − prior ATR)/N to the old ATR. Align adjusted prices and cadence. See [Fidelity on ATR](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/atr).

~~~json
{"mode":"atr","bars":[[105,101,100],[104,102,103],[110,109,103]],"window":2}
~~~

Ranges 5, 2, 7 give 3.5 then 5.25. A hypothetical 2 ATR distance expands from 7 to 10.5, reducing whole units on $210 of risk before costs from 30 to 20. Hold any structural invalidation fixed and show volatility as a second scenario. A quiet pre-event ATR can miss a gap entirely. Confirm the event calendar before trusting volatility.

## Heat and hidden overlap

Group by shared economic shock, including ETF look-through when dated holdings exist. Record existing risk from current marks to exits for a forward budget, original entry risk for a journal. Keep those bases separate. Add all conditional loss amounts within each simultaneous scenario, divide by current equity. Avoid counting both an ETF and its constituents in the same total. Reprice hedges in that same shock and test failed offsets. Historical correlations alone cannot estimate a forced sale.

For three suppliers each with $300 open downside on $50,000, ordinary heat is 1.8%. If one buyer cancels contracts and all exit at twice their expected loss, heat becomes 3.6%. A 3% group limit leaves no room and is already breached under stress. Conversely three positions with a common industry label may have opposite input-cost sensitivity. Check contract pass-through and hedge dates before aggregating a directional forecast. See [FINRA on concentration](https://syndication.finra.org/content/concentrate-concentration-risk-0).
