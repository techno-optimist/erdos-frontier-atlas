"""Generate an online strategy for one pair. The saved masks are on actual edges."""
import argparse
from itertools import combinations
from pathlib import Path
import json
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
online = runpy.run_path(str(BASE / "online.py"))
small = runpy.run_path(str(BASE / "tail7.py"))
peel = runpy.run_path(str(BASE / "tail9.py"))["peel7"]
helpers = online["helpers"]
need = helpers["need"]
shape = small["shape"]
PAIR = (165577, 23735)
WORD = b"ECABJDFOGMHIKLNPQRSAMBLKNGJOHPSIRQFEDCEDRFAGICHBJKQPONMLS"
HOST = frozenset(e for e in combinations(range(19), 2) if sum(e) < 19)


def start(runner):
    data = ("%d %d\n" % PAIR).encode()
    ref = tuple(map(int, subprocess.check_output([runner, "--trees", "/dev/stdin"], input=data).split()))
    graph = online["recover"](WORD, ref)
    tail = dict(size=4, key=online["encode_type"],
                ONLINE=set(map(int, (BASE / "keys.txt").read_bytes().split())))
    trace = {}
    helpers["play"]({PAIR: [(graph, WORD)]}, runner, BASE.parent / "paths", tail, trace)

    def image(edges, start=0):
        labels = WORD[start:start+19]
        return frozenset(tuple(sorted((labels.index(x+65), labels.index(y+65)))) for x, y in edges)

    top = [image(helpers["edges"](ref[:19]), 19), image(helpers["edges"](ref[19:]), 38)]
    return top, {image(g): [image(p), image(s)] for g, (p, s) in trace.items()}


def menu(n):
    first = [small["path"](n), small["star"](n)]
    if n > 9:
        return first
    return first + sorted(small["catalogue"](n) - set(first))


def five_ok(edges):
    found = set()
    for t in combinations(sorted(edges), 4):
        if shape(edges.difference(t)):
            found.add(shape(t))
    return found.issuperset(FIVE)


FIVE = set(menu(5))


def find(edges, n, names):
    found = {}
    for t in combinations(sorted(edges), n-1):
        if len({v for e in t for v in e}) != n:
            continue
        key = shape(t)
        if not key or key in found:
            continue
        rest = edges.difference(t)
        if n == 9:
            try:
                if peel(set(rest)) not in small["ONLINE"]:
                    continue
            except ValueError:
                continue
        elif not (five_ok(rest) if n == 7 else shape(rest)):
            continue
        found[key] = frozenset(t)
        if len(found) == len(names):
            break
    need(set(found) == set(names), ("missing shape", n, set(names)-set(found)))
    return [found[k] for k in names]


def build(runner):
    top, trace = start(runner)
    need(len(HOST) == 90 and all(shape(t) for t in top), "upper shapes")
    need(len(HOST - top[0] - top[1]) == 56, "upper packing")
    levels = []
    states = [HOST - top[0] - top[1]]
    for n in (15, 13, 11, 9, 7, 5):
        names = menu(n)
        masks, following = [], []
        for graph in states:
            moves = trace[graph] if n > 9 else find(graph, n, names)
            need([shape(t) for t in moves] == names, "branch labels")
            for move in moves:
                need(move <= graph and len(move) == n-1, "invalid move")
                mask = sum(1 << i for i, e in enumerate(sorted(graph)) if e in move)
                # The first three levels use more than 32 bits in the browser.
                masks.append(str(mask) if n >= 11 else mask)
                following.append(graph - move)
        print(n, len(states), "positions,", len(names), "requests each", flush=True)
        levels.append(masks)
        states = following
    need(len(states) == 12408 and all(len(s) == 2 and shape(s) for s in states), "last paths")
    print("PASS", len(states), "complete odd partitions")
    return dict(pair=PAIR, top=[sorted(t) for t in top], turns=levels)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path, help="compiled weave_stream")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = build(args.runner.resolve())
    data = "const book = " + json.dumps(output, separators=(",", ":")) + ";\n"
    name = HERE / "choices.js"
    if args.check:
        need(name.read_bytes() == data.encode("ascii"), "different strategy")
    else:
        name.write_bytes(data.encode("ascii"))
