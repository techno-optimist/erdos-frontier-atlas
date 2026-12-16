"""Verify the five-label conflict and the necessary path inequalities."""
from itertools import combinations, permutations, product


def edge(i, j):
    return min(i, j), max(i, j)


def require(value):
    if not value:
        raise ValueError("root or edge test failed")


TREES = {
    5: ((0, 1), (1, 2), (2, 3), (2, 4)),
    4: ((0, 1), (0, 2), (0, 3)),
    3: ((0, 1), (0, 2)),
    2: ((0, 1),),
    1: (),
}
# The root is vertex 0 of each pattern.
LABELS = range(5)
ALL = set(combinations(LABELS, 2))
ODD = {pair for pair in ALL if sum(pair) < 5}


def placement(k, image):
    return image[0], frozenset(edge(image[i], image[j]) for i, j in TREES[k])


def test_five():
    example = {5: (0, 1, 2, 3, 4), 4: (3, 0, 1, 4),
               3: (4, 0, 1), 2: (2, 0), 1: (1,)}
    roots, used = set(), set()
    for k, image in example.items():
        require(len(set(image)) == len(image) == k)
        r, edges = placement(k, image)
        require(r not in roots and not used & edges)
        roots.add(r)
        used.update(edges)
    require(roots == set(LABELS) and used == ALL)

    options = {}
    for k in TREES:
        board = ODD if k % 2 else ALL - ODD
        options[k] = {(r, e) for image in permutations(LABELS, k)
                      for r, e in [placement(k, image)] if e <= board}
    possible = [parts for parts in product(options[5], options[4], options[3], options[2])
                if set().union(*(e for r, e in parts)) == ALL]
    require(possible and all(len({r for r, e in s}) < 4 for s in possible))
    return len(possible)


def path_test(colors):
    sizes = [0, 0]
    for i, c in enumerate(colors, 2):
        sizes[c] += min(i-1, 2)
        if sizes[c] < i-1:
            return False
    return True


def test_colors():
    cases = 0
    for n in range(4, 17):
        for rest in product((0, 1), repeat=n-2):
            c = (0,) + rest
            cases += 1
            if not path_test(c):
                continue
            changes = [int(a != b) for a, b in zip(c, c[1:])]
            require(changes == sorted(changes, reverse=True))
            if c[:4] != (0, 1, 0, 1):
                require(len(set(c[2:])) == 1 and c[2] in c[:2])
    return cases


if __name__ == "__main__":
    print("PASS", test_five(), "fixed edge partitions with root choices, all collide")
    print("PASS", test_colors(), "color strings with first color fixed")
