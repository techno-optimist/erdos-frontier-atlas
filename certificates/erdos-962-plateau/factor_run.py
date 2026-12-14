#!/usr/bin/env python3
"""Audit A327909 witnesses by exact segmented factorization (Python 3.9+).

This program checks the run and both neighbours. A least-start conclusion
additionally requires the known least start at the anchor index.
"""
import argparse
import json
from math import isqrt, prod


def factor_interval(lo, hi):
    """Return sorted prime factors with multiplicities on the closed interval."""
    limit = isqrt(hi)
    composite = bytearray(limit + 1)
    residual = list(range(lo, hi + 1))
    factors = [[] for _ in residual]
    for p in range(2, limit + 1):
        if composite[p]:
            continue
        for j in range(p * p, limit + 1, p):
            composite[j] = 1
        for i in range((-lo) % p, len(residual), p):
            while residual[i] % p == 0:
                residual[i] //= p
                factors[i].append(p)
    # Any remaining factor > 1 is prime since its least prime divisor,
    # if composite, would have been <= sqrt(hi) and already stripped.
    for i, rem in enumerate(residual):
        if rem > 1:
            factors[i].append(rem)
        if prod(factors[i]) != lo + i:
            raise ArithmeticError(f"factor product mismatch at {lo + i}")
    return factors


def valid_window(window, length):
    return len(window) == length and min(window) > length


def audit(start, anchor, length):
    if start < 2 or not 1 <= anchor <= length:
        raise ValueError("require start >= 2 and 1 <= anchor <= length")
    factors = factor_interval(start - 1, start + length)
    gpf = [f[-1] if f else 1 for f in factors]
    if not valid_window(gpf[1:-1], length):
        raise ValueError("an interior value is smooth at the final threshold")
    if max(gpf[0], gpf[-1]) > anchor:
        raise ValueError("a neighbour is not smooth at the anchor")
    minimum = min(gpf[1:-1])
    # For each n in [anchor, length], the first n entries have gpf > n.
    # Move either neighbouring smooth integer inside a length-sized window.
    for shifted in (gpf[:-2], gpf[2:]):
        if valid_window(shifted, length):
            raise ArithmeticError("shifted window was accepted")
    return {
        "start": start, "length": length, "anchor": anchor,
        "extension_terms": length - anchor,
        "minimum_gpf": minimum,
        "ties": [{"offset": i, "integer": start+i, "factors": factors[i+1]}
                 for i, p in enumerate(gpf[1:-1]) if p == minimum],
        "left": {"integer": start - 1, "factors": factors[0]},
        "right": {"integer": start + length, "factors": factors[-1]},
        "shift_controls_rejected": 2,
        "minimality_replayed": False,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=1575356265925)
    parser.add_argument("--anchor", type=int, default=2003)
    parser.add_argument("--length", type=int, default=2203)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.start, args.anchor, args.length), indent=2))
    except ValueError as exc:
        parser.error(str(exc))
