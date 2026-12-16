"""Verify a bounded-lookahead strategy and solve small games independently."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import runpy

catalogue = runpy.run_path(str(Path(__file__).with_name("rooted.py")))


def require(test):
    if not test:
        raise ValueError("failed rooted game check")


def graph(parent):
    g = {i: set() for i in range(len(parent))}
    for i in range(1, len(parent)):
        g[i].add(parent[i])
        g[parent[i]].add(i)
    return g


def reach(g, seed, size):
    result = set(seed)
    while len(result) < size:
        result.add(min(w for v in result for w in g[v] - result))
    return result


def strategy(parent, see):
    """Yield (center, excluded neighbor, root) in decreasing star order."""
    g = graph(parent)
    marks = {0}
    keep = set()
    for order in range(len(g)-1, 1, -1):
        window = see(order)
        tips = {i for i in g if len(g[i]) == 1}
        if window[0] == "C":
            if keep == set(g):
                keep = set()
            x = min(tips - marks - keep)
            y = x
            p = g[x].pop()
            del g[x]
            g[p].remove(x)
        else:
            if tips & marks:
                x = min(tips & marks)
            else:
                require(len(marks) == 1)
                x = min(tips)
            p = g[x].pop()
            del g[x]
            g[p].remove(x)
            marks.discard(x)
            keep = set()
            if not marks:
                y = min(set(g) - {p})
            else:
                r, = marks
                if "L" in window[1:]:
                    t = window[1:].index("L")
                    seed = [r] + sorted(g[r])[:2]
                    keep = reach(g, seed, len(g) - t)
                    if len(g[r]) == 1:
                        y = next(iter(g[r]))
                    else:
                        y = min(i for i in keep - {p, r} if len(keep & g[i]) == 1)
                else:
                    y = min(g[r] - {p})
                    side = {r}
                    while True:
                        more = {v for u in side for v in g[u]} - side - {y}
                        if not more:
                            break
                        side.update(more)
                    other = set(g) - side
                    keep = other | {r} if len(side) <= len(other) else side | {y}
            require(y in g and y != p and y not in marks)
            marks.add(y)
        yield x, p, y


def test_plays(parent):
    n = len(parent)
    h = (n-3)//2
    committed = {}
    count = 0
    for requests in product("CL", repeat=n-3):
        letters = requests + ("C",)
        used = {0}
        pairs = {(parent[i], i) for i in range(1, n)}
        active = set(range(n))
        def see(k):
            i = n-1-k
            return letters[i:i+1+h]
        play = list(strategy(parent, see))
        require(len(play) == n-2)
        for i, (x, p, root) in enumerate(play):
            prefix = i, letters[:i+h+1]
            require(committed.setdefault(prefix, play[i]) == play[i])
            active.remove(x)
            leaves = active - {p}
            require(len(leaves) == n-2-i and root not in used)
            require(root == x if letters[i] == "C" else root in leaves)
            used.add(root)
            for v in leaves:
                edge = min(v, x), max(v, x)
                require(edge not in pairs)
                pairs.add(edge)
        require(len(pairs) == n*(n-1)//2 and len(used) == n-1)
        count += 1
    return count


def adversarial(parent, h):
    """Search all legal plays. No deletion rule or required shape of the residual."""
    n = len(parent)
    edges = list(combinations(range(n), 2))
    board = (1 << len(edges)) - 1
    incident = [[] for _ in parent]
    for j, (u, v) in enumerate(edges):
        if parent[v] == u:
            board ^= 1 << j
        incident[u].append((1 << j, 1 << v))
        incident[v].append((1 << j, 1 << u))

    def letters(k):
        return ("C", "L") if k >= 3 else ("C",)

    @lru_cache(None)
    def win(k, remaining, used, visible):
        if k == 1:
            return remaining == 0
        # The next revelation follows the player's decision.
        new = k - len(visible)
        children = [visible[1:] + (c,) for c in letters(new)] if new >= 2 else [visible[1:]]
        for x, star in enumerate(incident):
            for arms in combinations([e for e in star if remaining & e[0]], k-1):
                roots = (1 << x if visible[0] == "C" else sum(v for _, v in arms)) & ~used
                after = remaining ^ sum(e for e, _ in arms)
                while roots:
                    bit = roots & -roots
                    if all(win(k-1, after, used | bit, child) for child in children):
                        return True
                    roots ^= bit
        return False

    first = range(n-1, max(n-2-h, 1), -1)
    result = all(win(n-1, board, 1, window)
                 for window in product(*(letters(k) for k in first)))
    win.cache_clear()
    return result


def main():
    count = 0
    populations = Counter()
    minimum = {}
    for tree in catalogue["trees"](9):
        parent = catalogue["encode"](tree)
        n = len(parent)
        if n < 3:
            continue
        h = (n-3)//2
        count += test_plays(parent)
        populations[n] += 1
        require(adversarial(parent, h))
        if n not in minimum:
            if h:
                # The lower-bound spanning tree, with central root 0.
                witness = [0, 0, 0] + [1]*h + [2]*(n-3-h)
                require(not adversarial(witness, h-1))
            minimum[n] = h
    require(list(populations.values()) == [2, 4, 9, 20, 48, 115, 286])
    print("PASS", count, "plays including prefix consistency")
    print("Orders and minimum lookahead", minimum)


if __name__ == "__main__":
    main()
