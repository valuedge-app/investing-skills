# Valuation lab

These are original procedures. Foundations include [Damodaran on discounting](https://pages.stern.nyu.edu/adamodar/pdfiles/eqnotes/dcfall2pg.pdf), [matching multiples](https://pages.stern.nyu.edu/~adamodar/pdfiles/valonlineslides/session14.pdf), [equity awards](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/valopt.pdf), [Berkshire's 1986 discussion of economic maintenance](https://www.berkshirehathaway.com/letters/1986.html) and [SEC depositary receipts guidance](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-88). All examples are fictional, money and shares in matching millions. All annual payments occur at year-end.

## 19–20 • What cash belongs to which claim?

Request operating profit, taxes, depreciation, capex, noncash operating working capital movement, interest, net borrowing and opening invested capital. Align leases, acquisition perimeter and tax effects. Exclude financing items from working capital. Match cash and debt dates to the valuation date, bridging subsequent events explicitly.

1. Normalize EBIT using a ledger of both gains and costs. EBIT 35 less a one-time disposal gain 5 gives 30. Repeated annual restructuring is a cost unless a credible end is documented. For positive taxable income NOPAT = EBIT × (1−operating tax rate). Model tax losses and deductibility separately where relevant.
2. Reinvestment = capex − depreciation + increase in operating working capital. Include acquisitions needed to reproduce acquisition-driven growth. FCFF = NOPAT − reinvestment. Under fully deductible interest and only common financing apart from debt, FCFE = FCFF − after-tax interest + debt issued − principal repaid. Keep future employee grants as an expense or model economic dilution explicitly, never charge the same grant twice.
3. On EBIT 30, tax 20%, depreciation 4, capex 10, inventory increase 2 with all else flat, interest 5 and net repayments 1, NOPAT is 24, FCFF 16, FCFE 11. Growth can consume cash even as earnings rise.
4. Opening capital 120 gives ROIC 24/120 = 20%. Economic profit = NOPAT − WACC × opening capital. At 10% the surplus is 12. Evaluate changes on matched vintages. When added capital 8 produces next-year incremental NOPAT 0.8, incremental return is 10%, exactly cost here. Sustainable operating growth under stable economics ≈ reinvestment fraction × incremental return, here 8/24 × 10% = 3.33%. Beware acquisition jumps, negative denominators and commissioning lags. Ask what the **next** project earns.

### Risk and duration

Match cash flows and rates by currency, inflation and tax basis. Example CAPM cost of equity = risk-free 4% + beta 1.2 × market risk premium 6% = 11.2%. WACC weights market values or justified target weights. With 80% common and 20% debt costing 6.5% before 20% tax, WACC = 8.96% + 1.04% = 10%. Add preferred at its own cost when present. Use marginal borrowing cost. If leverage changes materially, use year-specific rates or model financing separately.

Use WACC with FCFF and cost of equity with FCFE. Discount each payment by (1+r)^year at constant rates. End-year N terminal value = cash in N+1 divided by (r−g). Require sustainable positive cash, r > g, credible mature nominal growth, stable margins and reinvestment. A perpetual 2% growth rate at 10% incremental ROIC requires 20% reinvestment. If next NOPAT is 10, next FCFF is 8. At 10% WACC, terminal value is 100. If year one FCFF is 10 and terminal value 100 at that same date, today's EV is 100. Do not count year two again. For distressed or finite assets model runoff and recovery separately.

### Equity bridge

Include only unrestricted surplus corporate cash, excluding customer assets, regulatory balances and minimum operating liquidity. Match consolidated EBIT to minority claims. Deduct leases only if the model treated them as financing and related cash flows were adjusted. Use economic values for material claims or label proxies. Separately valued non-operating holdings must not contribute operating cash flows too.

Example EV 200 plus 12 excess cash and 8 external interests less 40 debt, 5 capitalized leases outside debt, 4 preferred, 6 noncontrolling interests and 5 separately valued options gives 160. Divide by 20 ordinary shares excluding those option claims for 8 per share. Alternatively use a justified current diluted equivalent count and omit the overlapping deduction. Weighted average earnings shares may be stale. Two ordinary shares per receipt and 1.25 quote units per reporting unit imply 20 per receipt. Verify receipt ratio and FX direction. An apparent bargain that disappears on conversion is a unit error.

## 22 • Comparable prices

Use operating EV against consolidated operating results or common value against common earnings. Require same historical or forward window, lease convention and normalized cycle. Show matched peers, median, spread and one rejected comparator. With comparable EV/EBIT of 8, 10 and 12, normalized EBIT 20 and net claims 40, median equity = 160 and range 120–200. A capital-intensive outlier with twice the maintenance needs can deserve a lower multiple even at identical EBIT. Ask which future economics justify the spread. Negative earnings invalidate ordinary P/E comparisons.

## 23 • Owner earnings

Start with normalized common earnings, add eligible noncash consumption charges, deduct spending required to maintain competitive capacity and necessary incremental working capital. Estimate maintenance from fleet age, unit replacement costs, management disclosures and a full cycle. Earnings 20 plus depreciation 6 less maintenance 4–8 and working capital 2 implies 16–20. Compare with actual spend. If all 12 of capex was needed to prevent customer churn, capacity earnings fall to 12. A maintenance-only estimate cannot fund assumed expansion for free.

## 24 • Sum of parts

Value operating subsidiaries separately, remove intracompany revenue, normalize overhead once and distinguish quoted stakes already measured at equity. Suppose a wholly owned subsidiary has EV 150 and own debt 30, a 40% stake has total equity 100 and parent net debt is 25. Subtract unallocated overhead PV 15 and evidenced leakage 5. Common equity = 120 + 40 − 25 − 15 − 5 = 115. A consolidated debt deduction after this step duplicates subsidiary financing. Check trapped cash and whether a disposal would realize the assumed proceeds.

## 25 • Dividend model

Model distributable cash subject to capital needs. If next sustainable dividend is 3, equity cost 10% and perpetual growth 4%, value is 50. Under stable ROE 10%, retaining 40% funds that growth. Next earnings of 5 sustain a 60% payout. If earnings instead support only 2 of dividends at that retention, the same rates yield 33.33. An extraordinary distribution is a separate cash flow. Investigate repurchases and capital requirements before assuming dividends capture all value.

## 26, 28 • Cases and margin of safety

For each coherent downside, base and upside case, state what must co-occur. Use a separate one-variable sensitivity to isolate materiality. Keep price and value in the same units. With price 60 and positive case values 50, 75 and 100, margins (value−price)/value are −20%, 20% and 40%. Base upside (value−price)/price is 25%. Negative or zero value makes the margin uninformative. If a user requires a 30% cushion on 75, the conditional ceiling is 52.50. This is a modeling constraint, never evidence of future returns.
