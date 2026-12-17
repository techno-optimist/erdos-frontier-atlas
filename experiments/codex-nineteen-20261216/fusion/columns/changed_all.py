"""All three changed-host constructions, including a unit hub."""
from collections import Counter
from pathlib import Path
import runpy


older = runpy.run_path(str(Path(__file__).with_name("changed_tie.py")))
host, image, need, inspect, perm = (older[k] for k in ("host", "image", "need", "inspect", "perm"))
candidates = older["reader"]["candidates"]


def unit_tie(n, d, b):
    parts = (1, *reversed(b[1:-1]), b[-1], d+1)
    need(parts[1] >= 2 and sum(parts) == n-2, "parts")
    chain, total = [0], 0
    for part in parts:
        total += part
        chain.append(total + int(2*total > n-2))
    inverse = dict(zip(chain[1:], chain))
    copy = image(host(n-2), [inverse.get(v, v) for v in range(1, n-1)])
    need(len(copy) == len(host(n-2)) and copy <= host(n), "copy")
    tree = host(n)-copy
    degree = Counter(v for edge in tree for v in edge)
    u, y = chain[-2], n-1
    need({(0,y), (0,u), (2,u)} <= tree and degree[2] == 1, "unit hub")
    other = [e for e in tree if u in e and 2 not in e and any(degree[i] == 1 for i in e)]
    need(other, "another direct leaf")
    tree -= {(0,y), (0,u), min(other)}
    tree.add((2,y))
    move = {0: 1, 1: 2, 2: 0}
    copy, tree = perm(copy, move), perm(tree, move)
    changed = (host(n)-{(0,n-2)}) | {(2,n-2)}
    need((copy | tree) <= changed and not copy & tree, "overlap or nonedge")
    need(len(changed-copy-tree) == 2, "spares")
    inspect(tree, n, d, b)


def main():
    count = Counter()
    excluded = {}
    for n in range(9, 31):
        for d, b in candidates(n):
            P = sum(b[:-1])
            if P == d+1 and b[0] == 1:
                unit_tie(n, d, b)
                count["unit"] += 1
            elif P <= d or (P == d+1 and b[0] == 2):
                kind = older["build"](n, d, b)
                need(kind in ("center", "tie"), "missing placement")
                count[kind] += 1
            elif P == d+1:
                excluded.setdefault(n, []).append((d, b))
    need(min(excluded) == 17 and excluded[17] == [(5, (3,3,3))], "first loss")
    need(excluded[19] == [(5, (3,3,5))], "order 19 loss")
    print("Through 30", dict(count))
    print("Extra exclusions at 17 and 19", excluded[17], excluded[19])


if __name__ == "__main__":
    main()
