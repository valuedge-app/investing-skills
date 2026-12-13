"""Offline descriptive tests. Use one mode and sanitized plain JSON values."""
from math import isfinite, sqrt, prod, ceil
from random import Random
from statistics import mean, stdev
import json
import sys


def number(x):
    if type(x) not in (int, float) or not isfinite(x):
        raise ValueError("Finite numeric inputs only")
    return x


def series(xs, minimum=1, returns=False):
    if type(xs) is not list or len(xs) < minimum:
        raise ValueError("Missing observations")
    xs = [number(v) for v in xs]
    if returns and min(xs) <= -1:
        raise ValueError("Stop and audit a wipeout or leverage breach")
    return xs


def trades(net_r):
    r = series(net_r)
    gains, losses = [v for v in r if v > 0], [-v for v in r if v < 0]
    return dict(n=len(r), win_rate=len(gains)/len(r),
                flat=r.count(0), avg_win=mean(gains) if gains else None,
                avg_loss_magnitude=mean(losses) if losses else None,
                mean_net_r=mean(r),
                profit_factor_r=sum(gains)/sum(losses) if losses else None)


def performance(returns, benchmark, periods_per_year, rf, target, exposure):
    rs, bm, exp = series(returns, 2, True), series(benchmark, 2, True), series(exposure)
    if not len(rs) == len(bm) == len(exp) or min(exp) < 0 or max(exp) > 1:
        raise ValueError("Align series and supply time fractions")
    k = periods_per_year
    if type(k) is not int or k <= 0 or min(number(rf), number(target)) <= -1:
        raise ValueError("Positive annual frequency, per-period hurdles above -1")
    wealth = peak = 1.
    dd = 0.
    for r in rs:
        wealth *= 1+r
        peak = max(peak, wealth)
        dd = max(dd, 1-wealth/peak)
    if not isfinite(wealth) or wealth <= 0 or dd >= 1:
        raise ValueError("Numerical range exceeded")
    downside = sqrt(mean(min(r-target, 0)**2 for r in rs))
    sigma, time = stdev(rs), mean(exp)
    cagr = wealth**(k/len(rs))-1 if len(rs) >= k else None
    return dict(total=wealth-1, benchmark_total=prod(1+r for r in bm)-1,
                cagr=cagr, max_drawdown=dd, recovery=dd/(1-dd),
                sharpe_iid=sqrt(k)*(mean(rs)-rf)/sigma if sigma else None,
                sortino_scaled=sqrt(k)*(mean(rs)-target)/downside if downside else None,
                calmar=cagr/dd if dd and cagr is not None else None,
                time_exposed=time,
                excess_per_unit_time=(mean(rs)-rf)/time if time else None)


def bootstrap(returns, benchmark, block, draws, seed):
    """Paired circular moving block bootstrap of mean periodic return spread."""
    r, b = series(returns, 2, True), series(benchmark, 2, True)
    n = len(r)
    if len(b) != n or any(type(v) is not int for v in (draws, block, seed)) or not (
            1 <= block < n and 1 <= draws and draws*n <= 5000000):
        raise ValueError("Align returns, check block length and simulation budget")
    spread = [x-y for x, y in zip(r, b)]
    rng = Random(seed)
    stats = []
    for _ in range(draws):
        total = 0.
        for start in range(0, n, block):
            i = rng.randrange(n)
            total += sum(spread[(i+j) % n] for j in range(min(block, n-start)))
        stats.append(total/n)
    stats.sort()
    return dict(mean_spread=mean(spread), p05=stats[ceil(draws*.05)-1],
                p95=stats[ceil(draws*.95)-1])


def folds(n, train, gap, test):
    """Zero based, half-open rolling windows. Incomplete final test is excluded."""
    if any(type(x) is not int for x in (n, train, gap, test)) or not (
            train > 0 and gap >= 0 and test > 0 and train+gap+test <= n <= 100000):
        raise ValueError("Invalid rolling window")
    return [{"train": [i-train-gap, i-gap], "test": [i, i+test]}
            for i in range(train+gap, n-test+1, test)]


if __name__ == "__main__":
    obj = json.load(sys.stdin)
    op = {"trades": trades, "performance": performance,
          "bootstrap": bootstrap, "folds": folds}[obj.pop("mode")]
    print(json.dumps(op(**obj), allow_nan=False))
