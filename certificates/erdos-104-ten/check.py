"""Second implementation of the rhombus test and an independent isomorphism check.

Uses only Python 3.9+ standard library. The rules are from §§1–2 of PROOF.md
at https://github.com/fransys-code/unit-circles-nine-points . The optional
external 16-case comparison uses CC BY 4.0 data from the same repository.
"""
import argparse
from contextlib import contextmanager
import hashlib
import os
import tempfile
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import random
import subprocess


def add_to(row, other, scale):
    for col, value in other.items():
        row[col] = row.get(col, 0) + scale * value
        if not row[col]:
            del row[col]


def nullspace(m, graph, different):
    # Build every square in the current graph and solve the collected system
    # afresh. Eliminate greatest-index variables first using exact fractions.
    pivots = {}
    for i, j in sorted(different):
        for a, b in combinations(sorted(graph[i] & graph[j]), 2):
            if i > a or (a, b) not in different:
                continue
            equation = {i: 1, j: 1, a: -1, b: -1}
            while equation:
                pivot = max(equation)
                coeff = equation.pop(pivot)
                if pivot not in pivots:
                    pivots[pivot] = {k: Fraction(-v, coeff) for k, v in equation.items()}
                    break
                add_to(equation, pivots[pivot], coeff)
    free = sorted(set(range(m)).difference(pivots))
    symbols = []
    for i in range(m):
        row = {}
        if i in pivots:
            for j, value in pivots[i].items():
                add_to(row, symbols[j], value)
        else:
            row[i] = Fraction(1)
        symbols.append(row)
    denom = lcm(*(x.denominator for row in symbols for x in row.values()))
    return [tuple(int(row.get(k, 0)*denom) for k in free) for row in symbols]


def direction(v, w):
    diff = tuple(x-y for x, y in zip(v, w))
    factor = gcd(*diff)
    if not factor:
        return (), 0
    sign = 1 if next(x for x in diff if x) > 0 else -1
    return tuple(x*sign//factor for x in diff), factor


def reference(n, triples):
    m = n + len(triples)
    pairs = list(combinations(range(m), 2))
    different = {(i,j) for i,j in pairs if (i < n) == (j < n)}
    graph = [set() for _ in range(m)]
    for i, triple in enumerate(triples, n):
        for j in triple:
            graph[i].add(j)
            graph[j].add(i)
            different.add((j, i))
    rounds = 0
    while True:
        rounds += 1
        rows = nullspace(m, graph, different)
        lengths = {}
        for i in range(m):
            for j in graph[i]:
                if i < j:
                    key, scale = direction(rows[i], rows[j])
                    if not scale or lengths.setdefault(key, scale) != scale:
                        return None
        changed = False
        for i, j in pairs:
            key, scale = direction(rows[i], rows[j])
            if not scale and (i, j) in different:
                return None
            if key in lengths:
                if (i,j) not in different:
                    different.add((i,j))
                    changed = True
                if lengths[key] == scale and j not in graph[i]:
                    graph[i].add(j)
                    graph[j].add(i)
                    changed = True
        if not changed:
            return len(rows[0])-1, len(lengths), rounds


def fingerprints(n, triples):
    # A cheap permutation invariant (not a canonical form): for each vertex,
    # record closed-walk counts in the weighted codegree graph, then the
    # vertex signatures on each triple. Equal fingerprints are inconclusive.
    a = [[0]*n for _ in range(n)]
    for tri in triples:
        for i, j in combinations(tri, 2):
            a[i][j] += 1
            a[j][i] += 1
    for i in range(n):
        a[i][i] = sum(a[i])//2
    walks = [[] for i in range(n)]
    power = a
    for _ in range(5):
        for i in range(n):
            walks[i].append(power[i][i])
        power = [[sum(x*y for x,y in zip(row,col)) for col in a] for row in power]
    colors = [tuple(w) for w in walks]
    return tuple(sorted(tuple(sorted(colors[i] for i in tri)) for tri in triples))


def isomorphic(n, left, right):
    # Direct backtracking on point relabelings constrained only by vertex
    # degree, pair multiplicity, and containment of completed triples.
    def tabulate(triples):
        d = Counter(i for tri in triples for i in tri)
        p = Counter(tuple(sorted(e)) for tri in triples for e in combinations(tri,2))
        return d, p, {tuple(sorted(t)) for t in triples}
    a, codeg_a, A = tabulate(left)
    b, codeg_b, B = tabulate(right)
    freq = Counter(a[i] for i in range(n))
    order = sorted(range(n), key=lambda i: (freq[a[i]],i))
    def visit(image):
        if len(image) == n:
            return True
        i = order[len(image)]
        for x in set(range(n)).difference(image.values()):
            if a[i] != b[x]:
                continue
            if any(codeg_a[tuple(sorted((i,j)))] != codeg_b[tuple(sorted((x,y)))]
                   for j,y in image.items()):
                continue
            if any((tuple(sorted((i,j,k))) in A) != (tuple(sorted((x,image[j],image[k]))) in B)
                   for j,k in combinations(image,2)):
                continue
            if visit({**image, i:x}):
                return True
        return False
    return visit({})


def canonicalize(exe, jobs):
    data = "".join(f"{n} {len(s)} " + " ".join(str(i) for t in s for i in t) + "\n"
                   for n,s in jobs)
    result = subprocess.run([exe,"--check"], input=data, capture_output=True,
                            check=True, text=True)
    return [json.loads(s) for s in result.stdout.splitlines()]


def random_incidence(n, rng):
    target = rng.randint(2,n*(n-1)//3)
    bag = list(combinations(range(n),3))
    rng.shuffle(bag)
    triples = []
    mult = Counter()
    for t in bag:
        if max(mult[p] for p in combinations(t,2)) < 2:
            triples.append(t)
            mult.update(combinations(t,2))
            if len(triples) == target:
                break
    return triples


def relabel(n, s, rng):
    perm = list(range(n))
    rng.shuffle(perm)
    out = [sorted(perm[i] for i in t) for t in s]
    rng.shuffle(out)
    return out


def validate(args):
    n = args.n
    data = [json.loads(s) for s in args.file.read_text().splitlines()]
    if not data:
        raise ValueError("empty input")
    profile = Counter()
    seen = defaultdict(list)
    comparisons = 0
    for number, s in enumerate(data):
        if len(set(map(tuple,s))) != len(s) or not all(0<=i<j<k<n for i,j,k in s):
            raise ValueError(f"invalid triple at {number}")
        if max(Counter(p for t in s for p in combinations(t, 2)).values()) > 2:
            raise ValueError(f"pair capacity exceeded at {number}")
        outcome = reference(n,s)
        if not outcome:
            raise ValueError(f"reference filter rejected record {number}")
        profile[(len(s),*outcome)] += 1
        key = fingerprints(n,s)
        for previous in seen[key]:
            comparisons += 1
            if isomorphic(n,data[previous],s):
                raise ValueError(f"duplicate classes at {previous}, {number}")
        seen[key].append(number)
    print("Reference acceptance and nonisomorphism:", len(data))
    print("Direct backtracking comparisons after invariant:", comparisons)
    print("(triples, translated dimension, edge directions, closure rounds): counts")
    for k, value in sorted(profile.items()):
        print(k, value)
    if args.external:
        originals = json.loads(args.external.read_text())
        rows = canonicalize(args.exe,[(n,s) for s in originals])
        indices = [data.index(r) for r in rows]
        if len(set(indices)) != len(originals):
            raise ValueError("duplicate external case")
        if not all(isomorphic(n,s,data[i]) for i,s in zip(indices,originals)):
            raise ValueError("external relabeling check failed")
        print("External cases at zero-based indices:",indices)
    rng = random.Random(104)
    jobs = [(n,relabel(n,s,rng)) for s in data]
    if canonicalize(args.exe,jobs) != data:
        raise ValueError("permutation invariance failure")
    print("Shuffled, relabeled input matches:",len(data))
    jobs = [(k,random_incidence(k,rng)) for k in range(5,11) for _ in range(args.samples)]
    outcomes = canonicalize(args.exe,jobs)
    if len(jobs) != len(outcomes):
        raise ValueError("incomplete check")
    for (k,s),row in zip(jobs,outcomes):
        if bool(reference(k,s)) != (row is not None):
            raise ValueError(f"disagreement on {k} {s}")
    print("Extra random inputs matched:",len(jobs),"pass:",sum(x is not None for x in outcomes))


@contextmanager
def census_binary():
    """Build a fresh generator, even if a previous binary is present."""
    with tempfile.TemporaryDirectory(prefix="circle-census-") as tmp:
        exe = Path(tmp) / "census"
        source = Path(__file__).resolve().with_name("census.cpp")
        subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-std=c++17",
                        str(source), "-o", str(exe)], check=True)
        yield exe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="?")
    parser.add_argument("file", type=Path, nargs="?")
    parser.add_argument("--exe", default="./census")
    parser.add_argument("--external", type=Path)
    parser.add_argument("--samples", type=int, default=100)
    args = parser.parse_args()
    if (args.n is None) != (args.file is None):
        parser.error("supply both n and file, or neither for the full ten-point census")
    if args.file is not None:
        validate(args)
        return
    with census_binary() as exe:
        args.exe = str(exe)
        args.n = 10
        args.file = exe.with_name("n10m26.jsonl")
        with args.file.open("wb") as out:
            subprocess.run([args.exe, "10", "26", "8"], stdout=out, check=True)
        expected = "b05660e36dd9ec5e1b68d7bb8275ddb8cd7b502ccee9126bf985df67111844a2"
        if hashlib.sha256(args.file.read_bytes()).hexdigest() != expected:
            raise ValueError("unexpected ten-point census")
        validate(args)


if __name__ == "__main__":
    main()
