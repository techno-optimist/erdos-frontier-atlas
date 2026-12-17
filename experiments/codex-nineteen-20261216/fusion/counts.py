"""Exact shape counts for one donor, including overlap between choices of donor."""
from decimal import Decimal
from functools import lru_cache
from math import prod
import sys

SIZES = (0, 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159,
         7741, 19320, 48629, 123867, 317955)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(lines):
    profiles = [dict() for _ in SIZES]
    requests = [dict() for _ in SIZES]
    for line in lines:
        kind, *rest = line.split()
        n, *fields = map(int, rest)
        if kind == "D":
            m, count = fields
            require(2 <= n <= 18 and m & 1 and m < 1 << (n-1), "invalid profile")
            require(m not in profiles[n] and count > 0, "repeated or empty profile")
            profiles[n][m] = count
        else:
            require(kind == "R" and 3 <= n <= 19 and len(fields) == n-1, "invalid request")
            count, *masks = fields
            for j, m in enumerate(masks, 2):
                require(0 <= m < 1 << (j-1), "degree too high")
                if j > 2:
                    require(m | masks[j-3] == m, "lost option")
            key = tuple(masks)
            require(key not in requests[n] and count > 0 and masks[-1], "bad request count")
            requests[n][key] = count
    for n in range(2, 19):
        require(sum(profiles[n].values()) == SIZES[n], "degree profile total")
    for n in range(3, 20):
        require(sum(requests[n].values()) + 1 == SIZES[n], "spanning profile total")
    return profiles, requests


def count(profiles, requests):
    @lru_cache(None)
    def miss(j, degrees):
        return sum(freq for mask, freq in profiles[j].items() if not (mask & degrees))

    print("n  complete rows  all lists covered  total lists")
    for n in range(3, 20):
        total = prod(SIZES[2:n+1])
        uncovered = 0
        full = 1  # The star needs no donor.
        pairs = list(SIZES[:n])
        active = [1]*n
        for masks, number in requests[n].items():
            left = 1
            for j, needed in enumerate(masks, 2):
                gaps = miss(j, needed)
                left *= gaps
                pairs[j] += number * (SIZES[j] - gaps)
                if gaps < SIZES[j]:
                    active[j] += number
            uncovered += number * left
            if not left:
                full += number
        print(n, full, total - uncovered, total)
    print(f"Order 19 coverage {Decimal(100)*(total-uncovered)/total:.6f}%")
    print("j  rows with a partner  pairs covered  total pairs")
    for j in range(2, 19):
        print(j, active[j], pairs[j], SIZES[19] * SIZES[j])
    return full, total-uncovered, pairs


if __name__ == "__main__":
    rows, lists, pairs = count(*read(sys.stdin))
    require((rows, lists, pairs[17:]) ==
            (4, 20211180155594705783498132802542403576988, [9494294, 25230599]),
            "unexpected order-19 totals")
    print("PASS one-donor counts")
