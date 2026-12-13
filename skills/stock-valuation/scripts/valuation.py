"""Offline calculators. Rates are decimals. Run directly for a fictional example."""
from math import isfinite


def numbers(*items):
    if any(type(x) not in (int, float) or not isfinite(x) for x in items):
        raise ValueError("Use explicit finite numbers")


def rate(r, g):
    numbers(r, g)
    if not r > g > -1:
        raise ValueError("Require discount rate > terminal growth > -100%")


def capital(risk_free, beta, premium, debt_rate, tax, equity, debt):
    """CAPM and WACC for common and tax-deductible debt only."""
    numbers(risk_free, beta, premium, debt_rate, tax, equity, debt)
    if not (0 <= tax < 1 and equity > 0 and debt >= 0):
        raise ValueError("Check tax and market capital structure")
    ke = risk_free + beta * premium
    return ke, (equity * ke + debt * debt_rate * (1-tax)) / (equity + debt)


def operating(ebit, tax, depreciation, capex, change_wc, opening_capital, interest, net_borrowing):
    """Positive taxable EBIT and deductible interest. Stable ordinary tax regime only."""
    numbers(ebit, tax, depreciation, capex, change_wc, opening_capital, interest, net_borrowing)
    if not (0 <= tax < 1 and opening_capital > 0 and ebit >= interest >= 0):
        raise ValueError("Need an explicit tax and capital schedule")
    nopat = ebit * (1-tax)
    reinvested = capex - depreciation + change_wc
    fcff = nopat - reinvested
    return dict(nopat=nopat, reinvestment=reinvested, roic=nopat/opening_capital,
                fcff=fcff, fcfe=fcff-interest*(1-tax)+net_borrowing)


def perpetuity(next_cash, r, g):
    rate(r, g)
    numbers(next_cash)
    if next_cash <= 0:
        raise ValueError("Require sustainable positive first cash flow")
    return next_cash/(r-g)


def present(flows, r, g, next_cash):
    """Cash dates 1..N. Next cash occurs at N+1. Returns value, PV of terminal."""
    if not flows:
        raise ValueError("Supply annual cash flows")
    numbers(*flows)
    terminal = perpetuity(next_cash, r, g)/(1+r)**len(flows)
    return sum(x/(1+r)**i for i,x in enumerate(flows, 1))+terminal, terminal


def bridge(ev, excess, investments, debt, capitalized_leases, preferred, minority, options, shares,
           ordinary_per_adr, quote_per_reporting):
    """Include each claim exactly once. All line items are magnitudes except EV."""
    adjustments = (excess, investments, debt, capitalized_leases, preferred, minority, options)
    numbers(ev, *adjustments, shares, ordinary_per_adr, quote_per_reporting)
    if min(adjustments)<0 or min(shares, ordinary_per_adr, quote_per_reporting)<=0:
        raise ValueError("Check claims, share units or FX")
    equity = ev+excess+investments-debt-capitalized_leases-preferred-minority-options
    return equity, equity/shares*ordinary_per_adr*quote_per_reporting


def project(sales, path, tax, sales_capital, r, g, terminal_roc):
    """Path of (sales growth, EBIT margin). No automatic capital release on contraction."""
    rate(r, g)
    numbers(sales, tax, sales_capital, terminal_roc)
    if not (path and sales > 0 and 0 <= tax < 1 and sales_capital > 0 and terminal_roc > g >= 0):
        raise ValueError("Check path, terminal economics, tax or reinvestment")
    flows = []
    for growth, margin in path:
        numbers(growth, margin)
        if growth <= -1:
            raise ValueError("Sales must stay positive")
        delta = sales*growth
        sales += delta
        ebit = sales*margin
        flows.append(ebit-max(ebit,0)*tax-max(delta,0)/sales_capital)
    next_cash = sales*(1+g)*margin*(1-tax)*(1-g/terminal_roc)
    ev, pv_tv = present(flows, r, g, next_cash)
    return dict(fcff=flows, next_cash=next_cash, ev=ev, pv_tv=pv_tv)


def implied(target, model, low, high):
    """One increasing driver only. Returns a conditional root in the supplied range."""
    numbers(target, low, high)
    if low >= high:
        raise ValueError("Empty interval")
    sample = [model(low+(high-low)*i/32) for i in range(33)]
    numbers(*sample)
    if any(a>=b for a,b in zip(sample, sample[1:])):
        raise ValueError("Not increasing on grid. Inspect scenarios instead")
    if not sample[0] <= target <= sample[-1]:
        raise ValueError("No bracket. Report attainable values")
    for _ in range(70):
        mid = (low+high)/2
        val = model(mid)
        numbers(val)
        if val < target:
            low = mid
        else:
            high = mid
    if abs(val-target) > 1e-8*max(1, abs(target)):
        raise ValueError("Check for discontinuity")
    return mid


if __name__ == "__main__":
    def example(growth, margin, cost):
        return project(100, [(growth, margin)]*5, .25, 2, cost, .02, .12)["ev"]
    for cost in (.08, .10, .12):
        for margin in (.16, .20, .24):
            growth = implied(200, lambda h: example(h, margin, cost), -.25, .45)
            print(f"WACC {cost:.0%}, margin {margin:.0%}, growth {growth:.2%}")
