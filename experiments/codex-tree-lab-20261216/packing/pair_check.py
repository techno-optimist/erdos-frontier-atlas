"""Small independent check by explicit injections and subsets of edges."""
import argparse
from itertools import combinations, permutations
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chain import half
from chain_check import key, catalogue


def image(edges, labels):
    return {tuple(sorted((labels[u], labels[v]))) for u, v in edges}


def connected(n, edges):
    seen = {edges[0][0]}
    while True:
        old = len(seen)
        for u, v in edges:
            if u in seen or v in seen:
                seen.update((u, v))
        if len(seen) == old:
            return len(seen) == n


def reindex(n, edges):
    present = sorted({v for e in edges for v in e})
    if len(present) != n or not connected(n, edges):
        raise ArithmeticError("not a tree")
    return [(present.index(u), present.index(v)) for u, v in edges]


def independent(n, larger, smaller):
    """No twin quotient. Try every subset of the residual of the right size."""
    host = set(combinations(range(n), 2)) - half(n-2)
    targets = set()
    for p in permutations(range(n), n-3):
        sub = image(half(n-3), p)
        if sub <= host:
            targets.add(frozenset(host - sub))
    red_ids = {key(n, t): i for i, t in enumerate(larger)}
    blue_ids = {key(n-1, t): i for i, t in enumerate(smaller)}
    covered = set()
    for g in targets:
        for red in combinations(g, n-1):
            if not connected(n, red):
                continue
            blue = tuple(g.difference(red))
            if not connected(n-1, blue):
                continue
            red_id = red_ids[key(n, red)]
            blue_id = blue_ids[key(n-1, reindex(n-1, blue))]
            covered.add(red_id * len(smaller) + blue_id)
    return covered


def check_example(n, larger, smaller, i, j, record):
    def block(name):
        return {tuple(sorted(e)) for e in record[name]}

    edges = set(combinations(range(n), 2))
    if record["n"] != n or record["pair"] != [i, j]:
        raise ArithmeticError("wrong request")
    p = record["second_map"]
    if len(p) != n-3 or len(set(p)) != n-3 or not set(p) <= set(range(n)):
        raise ArithmeticError("invalid map")
    red, blue = block("red"), block("blue")
    parts = [red, blue, block("first"), image(half(n-3), p)]
    if (len(red) != n-1 or len(blue) != n-2 or parts[2] != half(n-2)
            or set.union(*parts) != edges or sum(map(len, parts)) != len(edges)):
        raise ArithmeticError("not an edge partition")
    if (key(n, reindex(n, tuple(red))) != key(n, larger[i])
            or key(n-1, reindex(n-1, tuple(blue))) != key(n-1, smaller[j])):
        raise ArithmeticError("wrong tree shape")


def run(executable):
    for n in (6, 7, 8):
        a, b = catalogue(n), catalogue(n-1)
        expect = independent(n, a, b)
        with TemporaryDirectory() as tmp:
            f = Path(tmp)/"covered.bin"
            log = json.loads(subprocess.check_output([executable, str(n), "--bits", str(f)]))
            bits = f.read_bytes()
        got = {i for i in range(len(bits)*8) if bits[i//8] >> (i % 8) & 1}
        if got != expect or log["covered"] != len(expect):
            raise ArithmeticError("pair mismatch")
        print(n, "full set agrees", len(got), "of", len(a)*len(b), flush=True)

    witness = json.loads(subprocess.check_output([executable, "8", "--example", "1", "1"]))
    check_example(8, a, b, 1, 1, witness)
    for field in ("red", "second_map"):
        bad = {**witness, field: witness[field].copy()}
        bad[field][0] = bad[field][1]
        try:
            check_example(8, a, b, 1, 1, bad)
        except ArithmeticError:
            continue
        raise ArithmeticError("damaged witness accepted")
    no = json.loads(subprocess.check_output([executable, "8", "--example", "0", "8"]))
    if no != {"found": False} or 8 in expect:
        raise ArithmeticError("missing example")
    print("Witness accepted. Both corruptions rejected. Known obstruction absent.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("executable", type=Path)
    run(str(ap.parse_args().executable.resolve()))
