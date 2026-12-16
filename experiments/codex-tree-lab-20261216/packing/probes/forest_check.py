"""Direct block deletion versus marks.py on unlabelled rooted forests."""

import argparse
from functools import lru_cache
from pathlib import Path
import runpy


def forests(n, least=1, last=""):
    """Use increasing (size, word) order at every sibling list."""
    if n == 0:
        yield ""
        return
    for k in range(least, n + 1):
        for children in forests(k - 1):
            tree = "(" + children + ")"
            if k == least and tree < last:
                continue
            for tail in forests(n - k, k, tree):
                yield tree + tail


def forest_counts(limit):
    """Coefficient recurrence for F(x) = product (1-x^d)^(-f[d-1])."""
    f = [1]
    a = [0]
    for n in range(1, limit + 1):
        a.append(sum(d * f[d - 1] for d in range(1, n + 1) if n % d == 0))
        total = sum(a[i] * f[n - i] for i in range(1, n + 1))
        if total % n:
            raise ArithmeticError(n)
        f.append(total // n)
    return f


def deletions(word, piece):
    for i in range(len(word)):
        if word.startswith(piece, i):
            yield word[:i] + word[i + len(piece):]


@lru_cache(2048)
def clear(word, paid=0):
    """Try every legal next step. paid counts preliminaries in this block."""
    if not word:
        return paid == 0
    center = "(" + "()" * (paid + 1) + ")"
    for rest in deletions(word, center):
        if clear(rest):
            return True
    # One more leaf, then at least a center with paid + 2 children.
    if len(word) >= 2 * (paid + 4):
        for rest in deletions(word, "()"):
            if clear(rest, paid + 1):
                return True
    return False


def marking_test(source):
    marks = runpy.run_path(str(source))

    @lru_cache(512)
    def table(word):
        if not word:
            return marks["EMPTY"]
        depth = 0
        for i, letter in enumerate(word):
            depth += 1 if letter == "(" else -1
            if depth == 0:
                head = marks["add_root"](table(word[1:i]))
                return marks["aggregate"](head, table(word[i + 1:]))
        raise ValueError("unbalanced forest")

    def test(word):
        best, exact = table(word)
        # Zero marked roots, plus property 1 or property 2 with enough marks.
        return 0 in exact or 4 * best.get((0, True), -1) >= len(word)

    return test


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path,
                        default=Path(__file__).with_name("marks.py"))
    args = parser.parse_args()
    marked = marking_test(args.source)
    expected = forest_counts(14)
    print("order forests impossible")
    for n in range(0, 15, 2):
        total = failed = 0
        for word in forests(n):
            direct = clear(word)
            if direct != marked(word):
                raise ValueError(("disagreement", word, "direct", direct))
            total += 1
            failed += not direct
        if total != expected[n]:
            raise ValueError(("wrong forest count", n, total, expected[n]))
        print(n, total, failed, flush=True)


if __name__ == "__main__":
    main()
