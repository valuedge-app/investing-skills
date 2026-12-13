"""Scenario arithmetic, local Python 3.10+ only. Input one plain JSON object."""
from fractions import Fraction
import json
import sys


def num(value, low=0, positive=False):
    if type(value) not in (int, float) or abs(value) > 1e24:
        raise ValueError("Expected a finite ordinary number")
    value = Fraction(str(value))
    if value < low or positive and value <= 0:
        raise ValueError("Number outside allowed range")
    return value


def size(equity, budget_fraction, entry, stop, stress_exit, round_trip_per_share,
         fixed_fees, capital_cap, liquidity_shares, side="long"):
    """Whole shares. Capital cap is on entry notional. Cost input is round trip."""
    e, ep = num(equity, positive=True), num(entry, positive=True)
    b, st, gap = num(budget_fraction), num(stop, positive=True), num(stress_exit)
    c, f, cap = map(num, (round_trip_per_share, fixed_fees, capital_cap))
    if b > 1 or type(liquidity_shares) is not int or liquidity_shares < 0:
        raise ValueError("Check risk fraction and whole-share liquidity limit")
    if not (side == "long" and gap <= st < ep or side == "short" and ep < st <= gap):
        raise ValueError("Check side, stop direction and adverse stress exit")
    budget = e * b
    ordinary, severe = abs(ep-st)+c, abs(ep-gap)+c
    limits = {"stop": max(0, (budget-f)//ordinary),
              "stress": max(0, (budget-f)//severe),
              "notional": cap//ep, "liquidity": liquidity_shares}
    n = min(limits.values())
    return dict(budget=float(budget), limits=limits, shares=n,
                notional=float(ep*n),
                stop_loss=float(n*ordinary+f) if n else 0,
                stress_loss=float(n*severe+f) if n else 0)


def binary(p, payoff):
    """Unconstrained interior log-growth fraction, with negative values diagnostic."""
    p, b = num(p), num(payoff, positive=True)
    if p > 1:
        raise ValueError("p must be at most one")
    return {"kelly": float(p-(1-p)/b), "expectancy_per_unit": float(p*b-(1-p))}


def ruin(start_units, steps, p):
    """Touch zero by horizon, iid fixed one-unit even-money outcomes."""
    if any(type(v) is not int for v in (steps, start_units)) or not (
            1 <= steps <= 1000 and start_units >= 1):
        raise ValueError("Positive integer units and steps, at most 1000 steps")
    p = float(num(p))
    if p > 1:
        raise ValueError("p must be at most one")
    state = {start_units: 1.0}
    absorbed = 0.
    for _ in range(steps):
        nxt = {}
        for u, prob in state.items():
            nxt[u+1] = nxt.get(u+1, 0.) + prob*p
            if u == 1:
                absorbed += prob*(1-p)
            else:
                nxt[u-1] = nxt.get(u-1, 0.) + prob*(1-p)
        state = nxt
    return {"touch_zero": absorbed}


def atr(bars, window):
    """Rows are [high, low, previous_close] in chronological order."""
    if type(window) is not int or window < 1 or len(bars) < window:
        raise ValueError("Need a full window")
    tr = []
    for h, l, prev in bars:
        h, l, prev = [num(v, positive=True) for v in [h, l, prev]]
        if h < l:
            raise ValueError("High below low")
        tr.append(float(max(h-l, abs(h-prev), abs(l-prev))))
    a = sum(tr[:window])/window
    for x in tr[window:]:
        a += (x-a)/window
    return {"atr": a}


if __name__ == "__main__":
    obj = json.load(sys.stdin)
    op = {"size": size, "binary": binary, "ruin": ruin, "atr": atr}[obj.pop("mode")]
    print(json.dumps(op(**obj), allow_nan=False))
