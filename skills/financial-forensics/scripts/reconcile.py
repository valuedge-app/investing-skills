"""Offline arithmetic. Pass signed cash adjustments. No overlap between restricted pools."""
from math import isfinite


def amounts(*items):
    if any(type(v) not in (int, float) or not isfinite(v) for v in items):
        raise ValueError("Missing or invalid amount")


def cash(income, signed_adjustments, reported_cfo, maintenance, expansion, other_signed):
    amounts(income, *signed_adjustments, reported_cfo, maintenance, expansion, *other_signed)
    if min(maintenance, expansion) < 0:
        raise ValueError("Capex inputs are positive magnitudes")
    calculated = income + sum(signed_adjustments)
    after = reported_cfo - maintenance
    return calculated, reported_cfo-calculated, after, after-expansion, after-expansion+sum(other_signed)


def liquidity(total, customer, restricted, reserve, line, operations, interest, capex, due):
    magnitudes = (total, customer, restricted, reserve, line, interest, capex, due)
    amounts(operations, *magnitudes)
    if min(magnitudes)<0 or customer+restricted>total:
        raise ValueError("Check amounts and overlapping restricted categories")
    return total-customer-restricted-reserve+line+operations-interest-capex-due


if __name__ == "__main__":
    print("Synthetic CFO, residual, maintenance-only, after capex, change in cash")
    print(cash(50, [12,8,-5,-35,-20,10], 20,12,18,[-15,40,-10,7]))
    print("Synthetic headroom with line", liquidity(100,60,10,10,30,-8,5,7,40))
