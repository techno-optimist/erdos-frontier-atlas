#!/usr/bin/env python3
"""Exact list count for the one-donor, adjacent-order and two-copy tests."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import prod

from twins import rooted_nine, markings, decoration, build, free_code, require


SIZES = (0, 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159,
         7741, 19320, 48629, 123867, 317955)
H = 18
ALL = prod(SIZES[2:])


def shapes():
    # A unique centroid has no child of size n/2 or larger. For a pair
    # of centroids join two rooted trees of size n/2 by their roots.
    catalog = {}

    def branches(remaining, cap, least="", code=""):
        if not remaining:
            yield "(" + code + ")"
        for size in range(1, min(remaining, cap)+1):
            for child in catalog[size]:
                if child >= least:
                    yield from branches(remaining-size, cap, child, code+child)

    for j in range(1, 10):
        catalog[j] = tuple(branches(j-1, j-1))

    def at(n):
        yield from branches(n-1, (n-1)//2)
        if n % 2 == 0:
            for left, right in combinations_with_replacement(catalog[n//2], 2):
                yield left[:-1] + right + ")"

    for n in range(2, 20):
        count = 0
        for word in at(n):
            count += 1
            G, stack = [], []
            for c in word:
                if c == "(":
                    j = len(G)
                    if stack:
                        G[stack[-1]].append(j)
                        G.append([stack[-1]])
                    else:
                        G.append([])
                    stack.append(j)
                else:
                    stack.pop()
            yield G
        require(count == SIZES[n], n, count)


def parent_orbit(G, leaf):
    """Size of the parent's automorphism orbit after deleting leaf."""
    p = G[leaf][0]
    # Root the smaller tree at p and find its centroid(s).
    n = len(G)-1
    queue = [p]
    parent = [-1] * (n+1)
    parent[p] = leaf
    for i in queue:
        for j in G[i]:
            if j != parent[i]:
                parent[j] = i
                queue.append(j)
    sizes = [1] * (n+1)
    centers = []
    for i in reversed(queue):
        largest = 0
        for j in G[i]:
            if j != parent[i]:
                largest = max(largest, sizes[j])
                sizes[i] += sizes[j]
        if 2*largest <= n and 2*sizes[i] >= n:
            centers.append(i)

    # An orbit inside a child subtree can be moved into every
    # isomorphic sibling subtree. At a bicentroid, compare the halves.
    def code(i, prev):
        children = []
        orbit = int(i == p)
        marked = None
        for j in G[i]:
            if j == prev or j == leaf:
                continue
            kind, count = code(j, i)
            children.append(kind)
            if count:
                marked = kind
                orbit = count
        if marked is not None:
            orbit *= children.count(marked)
        return tuple(sorted(children)), orbit

    if len(centers) == 1:
        return code(centers[0], -1)[1]
    a, b = centers
    left, i = code(a, b)
    right, j = code(b, a)
    return (i+j) * (1 + (left == right))


def direct_orbit(G, leaf):
    """Slow independent test. Try every root in the smaller tree."""
    def encode(v, p):
        return tuple(sorted(encode(w, v) for w in G[v] if w not in (p, leaf)))
    target = encode(G[leaf][0], -1)
    return sum(encode(v, -1) == target for v in range(len(G)) if v != leaf)


def signature(G):
    # Multiple leaves at a common parent give isomorphic pointed trees.
    leaves = {}
    degrees = {}
    for i, row in enumerate(G):
        d = len(row)
        if d == 1:
            leaves[row[0]] = i
        b = sum(len(G[j]) != 1 for j in row)
        degrees[d] = min(b, degrees.get(d, b))
    if len(G) == H+1:
        masks = [0]*(H+1)
        for r, k in degrees.items():
            if r == H:
                return None  # spanning star
            d = H-r
            masks[d+k] |= 1 << d
        for j in range(2, H+1):
            masks[j] |= masks[j-1]
        return tuple(masks[2:])
    mask = sum(1 << g for g in degrees)
    if len(G) <= 11:
        for leaf in leaves.values():
            require(parent_orbit(G, leaf) == direct_orbit(G, leaf), G, leaf)
    orbit = max(parent_orbit(G, leaf) for leaf in leaves.values())
    return mask, tuple(sorted(degrees.items())), orbit


def prepare():
    profiles = [Counter() for _ in range(20)]
    intern = {}
    lookup = {17:{}, 19:{}}
    for G in shapes():
        n = len(G)
        key = signature(G)
        profiles[n][key] += 1
        if n in lookup:
            code, _ = free_code([(i, j) for i, row in enumerate(G)
                                 for j in row if i < j], n)
            require(code not in lookup[n])
            lookup[n][code] = intern.setdefault(key, key)
    require(profiles[19].pop(None) == 1)
    print("profiles by order:", [len(p) for p in profiles[2:]], flush=True)
    return profiles, lookup


def shared_pairs(lookup):
    # Count distinct output pairs grouped by the profiles used in the DP.
    seen = set()
    shared = defaultdict(Counter)
    for parent in rooted_nine():
        tested = set()
        for root, marks in markings(parent):
            label = decoration(parent, root, marks)
            if label in tested:
                continue
            tested.add(label)
            code, _ = build(parent, root, marks)
            if code not in seen:
                seen.add(code)
                profile = lookup[19][code >> 34]
                old = lookup[17][code & ((1 << 34)-1)]
                shared[profile][old] += 1
    require(len(seen) == 334716)
    print("distinct two-copy pairs:", len(seen), flush=True)
    return shared


def cumulative(row):
    result = list(row)
    for i in range(H-1, -1, -1):
        result[i] += result[i+1]
    return result


def threshold(next_mask, degrees):
    # For adjacent orders j,j+1 the center in order j must have
    # degree g=d-1 and the spanning center must satisfy j+1 >= d+k.
    bound = H
    for g, b in degrees:
        if next_mask & (1 << (g+1)):
            bound = min(bound, H-g-1+b)
    return bound


def count(profiles, shared):
    cache = {}

    def transition(n, now, later):
        key = n, now, later
        if key not in cache:
            grouped = Counter()
            for (presence, degrees, m), number in profiles[n].items():
                if not presence & now:
                    grouped[threshold(later, degrees), m] += number
            cache[key] = tuple((b, m, size) for (b, m), size in grouped.items())
        return cache[key]

    def advance(n, now, later, row):
        # Previous threshold B allows this order when m <= B.
        available = cumulative(row)
        new = [0]*(H+1)
        single = 0
        for b, m, size in transition(n, now, later):
            new[b] += size * available[m]
            single += size
        return new, single

    def final_options(mask):
        total = 0
        dist = [0]*(H+1)
        for _, m, size in transition(18, mask, 0):
            total += size
            dist[m] += size
        for i in range(1, H+1):
            dist[i] += dist[i-1]
        return dist, total

    one = adjacent = twins_only = joint = ALL
    for masks, number in profiles[19].items():
        options = (0, 0) + masks
        row = [0]*H + [1]
        singles = 1
        for n in range(2, 17):
            row, n_single = advance(n, options[n], options[n+1], row)
            singles *= n_single
        prior = cumulative(row)
        final, last_single = final_options(options[18])
        matched = shared.get(masks, {})
        for b, m, size in transition(17, options[17], options[18]):
            use = number * size
            missed1 = use * singles * last_single
            missed2 = use * prior[m] * final[b]
            one -= missed1
            adjacent -= missed2
            twins_only -= missed1
            joint -= missed2
        # A two-copy output rules out failure for its particular (R,T17).
        for (presence, degrees, m), size in matched.items():
            require(size <= number * profiles[17][presence, degrees, m])
            if presence & options[17]:
                continue
            b = threshold(options[18], degrees)
            twins_only += size * singles * last_single
            joint += size * prior[m] * final[b]
    print("total lists:", ALL)
    for label, value in (("single", one), ("single or adjacent", adjacent),
                         ("single or twins", twins_only), ("union", joint)):
        print(label, value, f"{100*value/ALL:.9f}%")
    print("transition cache length", len(cache))
    return one, adjacent, twins_only, joint


if __name__ == "__main__":
    profiles, lookup = prepare()
    shared = shared_pairs(lookup)
    del lookup
    result = count(profiles, shared)
    require(ALL == 6916620305851088833498749330571848988632000)
    require(result == (20211180155594705783498132802542403576988,
                       20424436880675626208266138228161198722852,
                       20334644449415723532925048495718177612524,
                       20546945321973563359307017412886649949012), result)
    print("PASS: exact list union")
