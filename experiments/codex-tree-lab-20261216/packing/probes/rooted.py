"""Exact finite coverage for the prescribed-root ordering problem."""
from argparse import ArgumentParser
from itertools import product
from math import factorial


def tables(t):
    """One bit per maximal list of forbidden higher nonroot ranks.

    Positions 0,...,t-2 have radices t-1,...,1 in that order, with position
    zero least significant. Rank t is the prescribed root.
    """
    count = factorial(t-1)
    full = (1 << count)-1
    allowed, stride = [], 1
    for i in range(t-1):
        radix = t-1-i
        # Repeat a run of stride ones once per complete radix period.
        block = (1 << stride)-1
        width = radix*stride
        while width < count:
            block |= block << width
            width *= 2
        allowed.append({j: full ^ ((block << ((j-i-1)*stride)) & full)
                        for j in range(i+1, t)})
        stride *= radix
    return full, allowed


def shape(parent):
    """Canonical parenthesized rooted branches. Children precede parents."""
    children = [[] for _ in range(len(parent)+1)]
    for i, p in enumerate(parent):
        children[p].append('('+''.join(sorted(children[i]))+')')
    return tuple(sorted(children[-1]))


def check_masks(t, full, allowed):
    if t > 8:
        return
    all_lists = product(*(range(i+1, t) for i in range(t-2, -1, -1)))
    for bit, word in enumerate(all_lists):
        for i, forbidden in enumerate(reversed(word)):
            for j, mask in allowed[i].items():
                if ((mask >> bit) & 1) != (j != forbidden):
                    raise ArithmeticError('radix table')
    if full.bit_length() != factorial(t-1):
        raise ArithmeticError('word length')


def classify(t):
    full, allowed = tables(t)
    check_masks(t, full, allowed)
    seen, complete, coverage = set(), set(), {}
    for p in product(*(range(i+1, t+1) for i in range(t))):
        key = shape(p)
        seen.add(key)
        if key in complete or '()' not in key:
            # The top nonroot rank must be a leaf in the forbidden star.
            continue
        if t >= 2 and p[t-2] == t-1:
            # Rank t-1 is the only possible forbidden choice at rank t-2.
            continue
        missing = coverage.get(key, full)
        hit = missing
        for i, j in enumerate(p):
            if j != t:
                hit &= allowed[i][j]
                if not hit:
                    break
        if hit:
            missing ^= hit
            if not missing:
                complete.add(key)
                coverage.pop(key, None)
            else:
                coverage[key] = missing
    centered = {k for k in seen if '()' in k and
                all(len(branch) <= t+1 for branch in k)}
    if not centered <= complete:
        raise ArithmeticError('counterexample to finite centroid claim')
    return len(seen), len(complete), len(centered)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--ten', action='store_true', help='include order t=10')
    args = parser.parse_args()
    print('t rooted universal centroid_with_leaf')
    for t in range(1, 11 if args.ten else 10):
        print(t, *classify(t), flush=True)


if __name__ == '__main__':
    main()
