"""Construct and test three compatible point derivatives. Python 3.9+ and C++17."""
from itertools import combinations
from math import comb
from pathlib import Path
import os
import subprocess
import tempfile

RESIDUES = set(range(17))
MARKS = set(range(17,20))
# Choose the smallest unused nonzero residue, then match it to this entry.
STARTERS = [
    [2, 5, 9, 12, 14, 16, 13, 15],
    [3, 6, 12, 10, 13, 11, 16, 15],
    [4, 7, 9, 14, 16, 12, 11, 15],
    [6, 9, 11, 8, 7, 16, 15, 14],
    [8, 4, 14, 9, 15, 10, 16, 13],
    [13, 5, 10, 15, 14, 8, 11, 16],
    [14, 11, 6, 10, 12, 9, 13, 16],
    [12, 16, 15, 14, 13, 8, 11, 10],
    [5, 12, 4, 9, 16, 14, 15, 13],
    [7, 15, 12, 11, 6, 10, 14, 16],
    [9, 13, 8, 7, 15, 10, 12, 16],
    [10, 3, 6, 16, 12, 15, 13, 14],
    [11, 14, 16, 13, 8, 7, 15, 12],
    [15, 10, 7, 16, 11, 13, 9, 14],
    [16, 8, 13, 5, 11, 15, 12, 14],
]
# Zero-based ranks in combinations(range(17), 3). Keys are omitted marks.
TRIPLES = {
    (0,1): [2,24,36,57,73,75,102,116,165,170,195,198,209,219,229,238,278,
            291,295,314,325,342,350,387,389,406,423,443,446,466,473,484,
            514,536,549,576,596,614,637,661],
    (0,2): [9,20,40,47,54,79,98,114,146,160,171,201,208,215,225,259,267,
            290,300,303,339,363,374,380,400,413,418,428,458,481,487,511,
            533,542,561,571,595,601,663,673],
    (1,2): [5,17,35,51,67,90,106,113,133,166,175,194,197,213,235,248,280,
            297,301,317,334,352,362,393,396,417,433,456,464,478,492,515,
            543,554,572,588,608,635,651,668],
}


def need(ok):
    if not ok:
        raise ValueError("inconsistent construction")


def starters():
    pairs = []
    for row in STARTERS:
        unused = RESIDUES - {0}
        bucket = []
        for b in row:
            a = min(unused)
            unused.remove(a)
            need(b in unused)
            unused.remove(b)
            bucket.append((a,b))
        need(not unused and {min(b-a,17+a-b) for a,b in bucket} == set(range(1,9)))
        pairs.append(bucket)
    need(len(pairs)==15 and len(set().union(*pairs)) == 120)
    return pairs


def construct():
    pairs = starters()
    triples = list(combinations(range(17), 3))
    zero = [(0,17,18,19)]
    for i in range(3):
        zero.extend(edge + tuple(sorted(MARKS-{17+i})) for edge in pairs[i])
    for (i,j), entries in TRIPLES.items():
        need(0 <= i < j < 3 and len(entries)==40)
        zero.extend(triples[h]+(17+3-i-j,) for h in entries)
    coloring = {}
    assigned = set()
    for block in zero:
        for t in range(17):
            q = tuple(sorted((x+t)%17 if x<17 else x for x in block))
            need(q not in coloring)
            coloring[q] = t
            for face in combinations(q,3):
                need((face,t) not in assigned)
                assigned.add((face,t))
    need(len(coloring) == comb(20,4)-comb(17,4))
    # Every triple through a mark must have exactly 17 distinct extensions.
    for face in combinations(range(20),3):
        count = sum((face,t) in assigned for t in range(17))
        need(count == (17 if face[-1]>=17 else 3))
    return coloring


def one_factorization(coloring, i, j):
    factors = [{} for _ in range(17)]
    for quad, t in coloring.items():
        if i not in quad or j not in quad:
            continue
        a,b = sorted(set(quad)-{i,j})
        need(a not in factors[t] and b not in factors[t])
        factors[t][a] = b
        factors[t][b] = a
    need(all(len(row)==18 for row in factors))
    return factors


def fingerprint(factors):
    def cycles(a,b):
        todo = set(a)
        lengths = []
        while todo:
            v = root = min(todo)
            n = 0
            while True:
                todo.remove(v)
                todo.remove(a[v])
                v = b[a[v]]
                n += 2
                if v == root:
                    break
            lengths.append(n)
        return tuple(sorted(lengths))
    return tuple(sorted(cycles(a,b) for a,b in combinations(factors,2)))


def rigid(factors):
    # Normalize the edge from the third mark to x to have color x.
    # Count all possible isomorphisms fixing the third mark and the residue 0.
    mark, = set(factors[0])-RESIDUES
    table = {}
    for t, factor in enumerate(factors):
        need(factor[mark] == t)
        for x in RESIDUES:
            y = factor[x]
            table[x, x if y==mark else y] = t
    need(len(table)==17**2)
    def count(image):
        while True:
            old = list(image)
            for x in old:
                for y in old:
                    v = table[x,y]
                    w = table[image[x],image[y]]
                    if v in image and image[v]!=w:
                        return 0
                    image[v] = w
            if len(set(image.values())) != len(image):
                return 0
            if len(image)==len(old):
                break
        if len(image)==17:
            return 1
        v = min(RESIDUES-set(image))
        return sum(count({**image,v:w}) for w in RESIDUES-set(image.values()))
    need(count({0:0}) == 1)


def align(coloring):
    shared = set()
    ordinary = set()
    for i,j in combinations(sorted(MARKS),2):
        factors = one_factorization(coloring,i,j)
        shared.add(fingerprint(factors))
        rigid(factors)
    for i in MARKS:
        other = {fingerprint(one_factorization(coloring,i,j)) for j in RESIDUES}
        need(len(other)==1)
        ordinary.update(other)
    need(len(ordinary)==len(shared)==3 and shared.isdisjoint(ordinary))


def residual(coloring):
    used = [t for q,v in coloring.items() if v==0 for t in combinations(q,3)]
    need(len(used)==len(set(used))==580)
    open_triples = sorted(set(combinations(range(20),3))-set(used))
    need(len(open_triples)==560 and all(t[-1]<17 for t in open_triples))
    ids = {t:i for i,t in enumerate(open_triples)}
    rows = []
    for q in combinations(range(17),4):
        faces = list(combinations(q,3))
        if all(t in ids for t in faces):
            rows.append(tuple(ids[t] for t in faces))
    need(len(rows)==1021)
    return rows


def replay():
    coloring = construct()
    align(coloring)
    rows = residual(coloring)
    print("Verified", len(coloring), "colored quadruples and the alignment constraints", flush=True)
    with tempfile.TemporaryDirectory(prefix="atlas-835-") as d:
        exe = Path(d)/"extend"
        subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3",
                        str(Path(__file__).with_name("extend.cpp")),"-o",str(exe)],check=True)
        def solve(n, data):
            body = f"{n} {len(data)}\n"+''.join(' '.join(map(str,row))+'\n' for row in data)
            return subprocess.check_output([str(exe)], input=body, text=True).strip()
        small = [(0,1,2,3),(3,4,5,6),(0,4,6,7)]
        need(solve(8,small).startswith("NO "))
        need(solve(8,small+[(4,5,6,7)]).startswith("YES "))
        result = solve(560,rows)
        print("Extension search (answer, nodes, max depth)", result)
        need(result == "NO 94947906 84")


if __name__ == "__main__":
    replay()
