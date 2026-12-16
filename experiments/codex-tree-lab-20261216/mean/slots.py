"""Small exact checks for slots.md and path_mean.md. Python 3.9+."""
from fractions import Fraction
from itertools import combinations_with_replacement, zip_longest
from math import comb, prod


def require(test):
    if not test:
        raise ValueError("comparison failed")


def multiply(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            result[i+j] += x * y
    return tuple(result)


def stats(tree, parent=0):
    """A rooted tree is the tuple of its child trees. Return maximum degree
    and independence polynomials with the root forbidden and unrestricted.
    """
    cap = parent + len(tree)
    out, inside = (1,), (0, 1)
    for branch in tree:
        d, absent, full = stats(branch, 1)
        cap = max(cap, d)
        out = multiply(out, full)
        inside = multiply(inside, absent)
    return cap, out, tuple(x+y for x, y in zip_longest(out, inside, fillvalue=0))


def multisets(table, total, cap, start=(1, 0)):
    if not total:
        yield ()
        return
    for k in range(start[0], min(total, cap) + 1):
        first = start[1] if k == start[0] else 0
        for i in range(first, len(table[k])):
            for tail in multisets(table, total-k, cap, (k, i)):
                yield (table[k][i],) + tail


def catalogue(limit):
    rooted = {1: [()]}
    for k in range(2, limit//2+1):
        rooted[k] = list(multisets(rooted, k-1, k-1))
    trees = {}
    for n in range(1, limit+1):
        # One centroid with small branches, or two equal rooted halves.
        trees[n] = list(multisets(rooted, n-1, (n-1)//2))
        if n % 2 == 0:
            trees[n].extend(a+(b,) for a, b in
                            combinations_with_replacement(rooted[n//2], 2))
    return trees


def greedy(m, degree):
    children = [[] for _ in range(m)]
    left = 1
    for i in range(m):
        end = min(m, left + degree - int(i != 0))
        children[i] = range(left, end)
        left = end

    def rooted(i):
        return tuple(rooted(j) for j in children[i])
    return rooted(0)


def subdivision(tree):
    return tuple((subdivision(branch),) for branch in tree)


def sizes(tree):
    counts = [sizes(branch) for branch in tree]
    h = prod(x+1 for x, _ in counts)
    return h, h + sum(y for _, y in counts)


def mean(p, activity):
    z = w = 0
    for k in reversed(range(len(p))):
        z = z * activity + p[k]
        w = w * activity + k * p[k]
    return Fraction(w, z * (len(p)-1))


def check_forests(limit):
    trees = catalogue(2*limit)
    require([len(row) for row in trees.values()] ==
            [1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159][:2*limit])
    # Retain equal polynomials with their multiplicities.
    groups = {n: [stats(tree)[::2] for tree in row] for n, row in trees.items()}
    total = trials = 0
    for m in range(2, limit+1):
        candidates = {}
        # Once the star is allowed, its answer also covers every larger cap.
        for d in range(2, max(3, m)):
            g = greedy(m, d)
            s = sizes(g)[1]
            require(max(sizes(t)[1] for t in trees[m] if stats(t)[0] <= d) == s)
            _, _, p = stats(subdivision(g))
            require(len(p) == m+1 and p[-1] == 1 and p[-2] == s)
            candidates[d] = (s, p, 256*m*m*s)
        hits = dict.fromkeys(candidates, 0)
        for order in (2*m-1, 2*m):
            for components in multisets(groups, order, order):
                total += 1
                cap = max(degree for degree, _ in components)
                p = (1,)
                for _, poly in components:
                    p = multiply(p, poly)
                a = len(p)-1
                for d, (s, target, activity) in candidates.items():
                    if d != max(candidates) and d < cap:
                        continue
                    gap = s * a * p[-1] - m * p[-2]
                    if not gap:
                        require(order == 2*m-1 and len(components) == 1 and p == target)
                        hits[d] += 1
                    else:
                        require(3*gap >= a*p[-1])
                    if d >= 3 or d == max(candidates):
                        for j in range(2, a+1):
                            require(p[a-j] <= p[-1] * comb(a, j) * 2**(3*j-1) * s)
                        require((mean(p, activity) > mean(target, activity)) == bool(gap))
                        if not gap:
                            require(mean(p, activity) == mean(target, activity))
                    trials += 1
        require(set(hits.values()) == {1})
    print(f"PASS {total} forests of orders 3 through {2*limit}, {trials} degree comparisons")


def check_paths():
    # Generate the coefficients by the path recurrence. Test the secant
    # formula, transition polynomial, ordering and exclusion of even paths.
    polys = [(1,), (1, 1)]
    for n in range(2, 51):
        polys.append(tuple(a+b for a, b in zip_longest(
            polys[-1], (0,)+polys[-2], fillvalue=0)))
    for den in range(2, 12):
        for num in range(1, den):
            x = Fraction(num, den)
            activity = x/(1-x)**2
            rho, d = x/(1+x), (1-x)/(1+x)
            for m in range(1, 26):
                t = 2*m+1
                y = mean(polys[t-2], activity)
                require(y == 2*rho + d*(t*x**t/(1+x**t)-rho)/m)
                require(mean(polys[t-1], activity) > y)
                if m > 1:
                    b = m*(2*m-1)
                    p = x-b*x**(t-2)-(b-1)*x**(t-1)+(b-1)*x**t+b*x**(t+1)-x**(4*m)
                    require((y-old)*m*(m-1)*(1+x)*(1+x**(t-2))*(1+x**t) == d*p)
                old = y
    require(mean(polys[1], 1) == mean(polys[3], 1))
    previous = Fraction(0)
    for m in range(2, 26):
        # Bracket the tie directly from the path recurrence, with no
        # evaluation of the transition polynomial in this step.
        def gap(x):
            activity = x/(1-x)**2
            return mean(polys[2*m-1], activity) - mean(polys[2*m-3], activity)

        lo, hi = Fraction(0), Fraction(1)
        for _ in range(16):
            mid = (lo+hi)/2
            if gap(mid) > 0:
                lo = mid
            else:
                hi = mid
        require(previous < lo < hi < 1 and gap(lo) > 0 >= gap(hi))
        previous = hi
    print("PASS 55 rational activity samples through path order 50, 24 ordered ties")


if __name__ == "__main__":
    check_forests(7)
    check_paths()
