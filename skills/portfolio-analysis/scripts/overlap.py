"""Offline long-only, one-level look-through. All weights are fractions."""
from math import fsum, isfinite


def _check(weights):
    if not isinstance(weights, dict):
        raise TypeError("Use dictionaries with unique issuer labels.")
    for key, value in weights.items():
        if not isinstance(key, str) or key != key.strip() or not key:
            raise ValueError("Supply nonempty canonical labels.")
        if type(value) not in (int, float) or not 0 <= value <= 1 or not isfinite(value):
            raise ValueError("Only finite long-only fractions are supported.")
    return fsum(weights.values())


def audit(weights, funds):
    """Return (direct and mapped weights by issuer, unallocated residual).

    Include every fund in funds, using {} for opaque funds. Unlisted positions
    are treated as direct. Consolidate share classes before calling.
    """
    if abs(_check(weights) - 1) > 1e-10:
        raise ValueError("Reconcile all holdings including cash to one.")
    if not isinstance(funds, dict) or funds.keys() - weights.keys():
        raise ValueError("Include only funds held directly.")
    known = {}
    missing = []
    for name, weight in weights.items():
        parts = funds.get(name, {name: 1})
        total = _check(parts)
        if total > 1 + 1e-10:
            raise ValueError("Fund disclosure exceeds one.")
        if funds.keys() & parts.keys():
            raise ValueError("Flatten nested or circular funds first.")
        missing.append(weight * max(0, 1 - total))
        for issuer, fraction in parts.items():
            known[issuer] = known.get(issuer, 0) + weight * fraction
    return known, fsum(missing)
