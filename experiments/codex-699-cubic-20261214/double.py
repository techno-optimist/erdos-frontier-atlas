"""Cross-check every candidate row without writing an intermediate factor table."""
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from math import comb, gcd
from pathlib import Path
import argparse
import json
import runpy

HERE = Path(__file__).resolve().parent
one = runpy.run_path(str(HERE / "sweep.py"))
two = runpy.run_path(str(HERE / "recheck.py"))
reduction = runpy.run_path(str(HERE / "cover.py"))
cover = reduction["cover"]
one_shell = reduction["shell"]
check = two["check"]
X = 10**22
H_MAX = 55


def block(rows):
    cnt = hits = 0
    digest = sha256()
    for n in rows:
        D = (n-1)//gcd(n-1, 3)
        fac = one["factors"](D)
        u = n // (n & -n)
        v = u // gcd(u, 3)
        M = n//2-1
        candidates = list(one["columns"](n, D, fac))
        accepted = [(j, j*(j-1)*(j-2) % M == 0) for j in candidates if j % v == 0]
        other = list(two["inspect"](n, fac))
        check(sorted(accepted) == sorted(other), ("disagreement", n))
        check(not any(ok for j, ok in accepted), ("unresolved", n, accepted))
        digest.update((' '.join(map(str,[n]+fac))+'\n').encode('ascii'))
        cnt += len(candidates)
        hits += len(accepted)
    return [len(rows), cnt, hits, digest.hexdigest()]


def extra():
    # For each fixed h through H_MAX, v^3 < 27H regardless of X.
    # Prove there are no covered rows above X with any such valuation.
    for h in range(2, H_MAX+1):
        for g in (1, 3):
            H = (1 << (h-1))*g
            V = 1
            while V**3 < 27*H:
                if 2*H*(2*V-1) > X:
                    check(V >= 64 and V**4 > 27*H, ("unsearched direct shell", H, V))
                    a = list(one_shell(H, V))
                    b = list(two["recovered"](H, V))
                    check(not a and not b, ("extra candidates", H, V, a, b))
                V *= 2


def compute(jobs):
    rows = sorted(cover(X))
    check(rows[:21] == list(range(8,29)), "small rows missing")
    small = 0
    for n in rows[:21]:
        for j in range(4, n//2+1):
            d = gcd(comb(n,3), comb(n,j))
            check(d & (d-1), ("small failure",n,j))
            small += 1
    two["small"](X)
    rows = rows[21:]
    check(rows == two["rows"](X), "row sets disagree")
    print("Candidate rows above 28:",len(rows),flush=True)
    extra()
    print("Checked larger rows up to 2-adic valuation",H_MAX,flush=True)
    # Interleave large/small rows across jobs. Keep the partition fixed.
    chunks = [rows[i::64] for i in range(64)]
    totals = [0,0,0]
    digest = sha256()
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for i, result in enumerate(pool.map(block, chunks)):
            check(result[0] == len(chunks[i]), "incomplete block")
            for k in range(3):
                totals[k] += result[k]
            digest.update(bytes.fromhex(result[-1]))
            if (i+1)%8 == 0:
                print("Checked",i+1,"of 64 blocks",flush=True)
    check(totals[0] == len(rows), "incomplete set")
    return dict(limit=X, excluded_valuations_through=H_MAX, small_pairs=small,
                factored_rows=totals[0], crt_columns=totals[1],
                after_row_divisor=totals[2], unresolved=0, factor_digest=digest.hexdigest())


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--jobs",type=int,default=2,choices=range(1,17))
    args = ap.parse_args()
    data = compute(args.jobs)
    print(json.dumps(data,sort_keys=True),flush=True)
    receipt = HERE / "RESULT.json"
    check(json.loads(receipt.read_text()) == data, "receipt differs")
    print("PASS")
