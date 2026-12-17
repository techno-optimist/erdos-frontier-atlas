"""Independent counts of two shape classes at odd orders by centroid multisets."""
from collections import Counter
from math import comb


def inventory(n, bound):
    if n < 3 or n % 2 == 0:
        raise ValueError("a unique centroid requires an odd order here")
    # keys are (total vertices, leaves, number of branches)
    forests = Counter({(0, 0, 0): 1})
    for size in range(1, n//2 + 1):
        rooted = Counter()
        for (v, leaves, k), count in forests.items():
            # The branch root also has an edge to its parent.
            if v == size-1 and k < bound:
                rooted[leaves + int(k == 0)] += count
        for leaves, kinds in rooted.items():
            for (v, l, k), count in list(forests.items()):
                for copies in range(1, min(bound-k, (n-1-v)//size) + 1):
                    total = v+copies*size, l+copies*leaves, k+copies
                    forests[total] += count * comb(kinds+copies-1, copies)
    counts = Counter()
    for (v, leaves, k), count in forests.items():
        if v == n-1:
            if k < 2:
                raise ValueError("invalid centroid")
            counts[leaves] += count
    return counts


def counts(n):
    all_trees, cubic = inventory(n, n-1), inventory(n, 3)
    few = sum(all_trees[l] for l in range(2,6))
    overlap = sum(cubic[l] for l in range(2,6))
    low = sum(cubic.values()) + few - overlap
    small = sum(v for l, v in all_trees.items() if n-l <= 5)
    return sum(all_trees.values()), sum(cubic.values()), few, overlap, low, small


if __name__ == "__main__":
    expected = {19: (317955, 23846, 3712, 2678, 24880, 2257),
                17: (48629, 5098, 1782, 1222, 5658, 1290)}
    for n, target in expected.items():
        row = counts(n)
        if row != target:
            raise ValueError((n, row))
        print(n, *row)
