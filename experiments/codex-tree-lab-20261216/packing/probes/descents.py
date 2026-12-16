"""Check descents.md using actual row sets rather than a missing-index update."""

from random import Random


def forests(k):
    """Parenthesized ordered forests on k vertices."""
    if not k:
        yield ""
    for n in range(1, k+1):
        for inside in forests(n-1):
            for after in forests(k-n):
                yield "(" + inside + ")" + after


def parents(word):
    """Decreasing depth-first ranks, indexed starting at one."""
    n = len(word)//2
    p = [0]*(n+1)
    stack = []
    for ch in word:
        if ch == "(":
            if stack:
                p[n] = stack[-1]
            stack.append(n)
            n -= 1
        else:
            stack.pop()
    return p


def audit(p, rng=None):
    n = len(p) - 1
    degree = [0]*(n+1)
    desc = [0]*(n+1)
    for i in range(1, n):
        desc[p[i]] += 1 + desc[i]
        degree[p[i]] += 1
        degree[i] += 1

    def visit(rows, r):
        t = len(rows)
        if not t:
            return 0
        # Current physical labels form the last t+1 original ranks.
        chosen = [None]*t
        used = set()
        missing = []
        for i in reversed(range(t)):
            first = n-t+i
            absent, = set(range(first, n+1)) - rows[i]
            missing.append(absent)
            if absent == first:
                chosen[i], = rows[i] - used
            else:
                chosen[i] = first
            if chosen[i] in used or chosen[i] not in rows[i]:
                raise ValueError("invalid chosen label")
            used.add(chosen[i])
        for u in set(missing):
            if missing.count(u) > degree[u] - 1:
                raise ValueError("multiplicity increased")
            if u != n and desc[u] > r and u in rows[u - (n-t)]:
                raise ValueError("lost diagonal")
        for j, u in enumerate(chosen):
            incoming = sum(u not in rows[i] for i in range(j))
            target = [i for i in range(j+1, t) if chosen[i] not in rows[j]]
            outgoing = len(target)
            if outgoing > 1 or (incoming >= 2 and degree[u] < 3):
                raise ValueError("branch count")
            if incoming >= 2 and outgoing and desc[u] > r:
                raise ValueError("descendant count")
            if incoming >= 2 and outgoing and desc[u] == r:
                nxt, = target
                if any(v not in rows[nxt] for v in chosen[nxt+1:]):
                    raise ValueError("branch does not point to sink")
                if r <= 2 and incoming != 2:
                    raise ValueError("branch degree above three")

        total = 1
        for step in ((0, 1) if rng is None else (rng.randrange(2),)):
            if not step:  # ordinary star
                total += visit(rows[1:], r)
            else:         # ordinary subdivided star
                total += visit([a - {x} for a, x in zip(rows[:-1], chosen)], r+1)
        return total

    # Place each original rank on its own label and the root at n.
    rows = [set(range(i, n+1)) - {i, p[i]} for i in range(1, n-1)]
    return visit(rows, 0)


def main():
    for n in range(3, 10):
        total = sum(audit(parents("(" + f + ")")) for f in forests(n-1))
        print("first tree order", n, "states", total)
    rng = Random(20261216)
    for n in range(10, 61):
        w = "()"
        for _ in range(n-1):
            i = rng.randrange(1, len(w))
            w = w[:i] + "()" + w[i:]
        audit(parents(w), rng)
    print("larger seeded tests passed")
    # Increasing ranks without depth-first order. Rank 3 is a branching
    # nonsink of the forbidden tree although no subdivision intervened.
    try:
        audit([0, 4, 4, 5, 6, 6, 0])
    except ValueError as err:
        if str(err) != "lost diagonal":
            raise
    else:
        raise ValueError("negative control passed unexpectedly")
    print("non-depth-first control rejected")


if __name__ == "__main__":
    main()
