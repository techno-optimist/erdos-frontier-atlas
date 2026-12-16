"""P743. Check the failed split using labelled injections, including a positive control."""
from itertools import permutations
from collections import Counter


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def pile(parent):
    check(len(parent) == 7 and all(i < j <= 7 for i, j in enumerate(parent)), "parents")
    return {(u, v) for u in (0, 2, 4) for v in range(u+1, 8) if v != parent[u]}


def edge(a, b):
    return (a, b) if a < b else (b, a)


def attempts(host):
    fork = [(0, 1), (1, 2), (0, 3), (0, 4), (2, 5), (2, 6)]
    counts = Counter()
    for image in permutations(range(8), 7):
        used = {edge(image[a], image[b]) for a, b in fork}
        if not used <= host:
            continue
        counts["fork"] += 1
        rest = host - used
        for c in range(8):
            star = {e for e in rest if c in e}
            if len(star) < 4:
                continue
            counts["star"] += 1
            # Two remaining edges must share a vertex. Any extra spokes
            # beyond four may be left for these edges.
            for x in rest:
                for y in rest:
                    if x < y and len(set(x + y)) == 3 and rest - {x, y} <= star:
                        counts["packing"] += 1
    return counts


if __name__ == "__main__":
    p = [4, 2, 4, 4, 5, 6, 7]
    g = pile(p)
    check(g == {(0, j) for j in (1, 2, 3, 5, 6, 7)}
          | {(2, j) for j in (3, 5, 6, 7)} | {(4, 6), (4, 7)}, "wrong pile")
    a = attempts(g)
    check(a["fork"] > 0 and a["star"] == 0, "obstruction")
    print("Original pile", dict(a))
    p[0] = 1
    b = attempts(pile(p))
    check(b["packing"] > 0, "control")
    print("Changed parent", dict(b))
