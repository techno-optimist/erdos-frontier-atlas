"""Exact grid inequality for separation.md. Python 3.9+, standard library."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from pathlib import Path

K = 300
N = 10**15
S = 10**32
R = Q(51, 50)
P = Q(52, 25)
F = Q(15399, 10000)
LOG2_LOW = sum(Q(2, (2*j+1)*3**(2*j+1)) for j in range(26))
I = range(-K, K+1)


def require(ok, note):
    if not ok:
        raise ValueError(note)


def lower(x):
    """A lower bound on S exp(x log 2). Round positive terms down."""
    y = int(S * x * LOG2_LOW)
    term = total = S
    for j in range(1, 73):
        term = term * y // (S*j)
        total += term
    return total


def multipliers():
    return [[lower(p * R**i / F) for i in I] for p in (P, 1)]


def verify(weights):
    """Check each grid vertex against every permitted pair of grid children."""
    require(len(weights) == 2 and all(len(w) == len(I) for w in weights), "table size")
    require(all(0 < v <= N for w in weights for v in w), "weight outside (0,1]")
    require(LOG2_LOW/F > Q(2, 5), "uniform exponential rate")
    require(R**K > 360 and R**(K//2) > 18, "tail cutoffs")
    require(2*N < lower(144) // S, "large child inequality")
    exp = multipliers()
    pairs = 0
    for s in (0, 1):
        parent, child = weights[s], weights[1-s]
        for i in I:
            v = parent[K+i]
            if i >= K//2:
                require(5*v*R**(2*i) <= 2*N, "tail envelope")
            left = v * exp[s][K+i]
            require(left >= (N+1)*S, "leaf, unary or large child")
            for j in I:
                k = -i-j
                if -K <= k <= K:
                    require(left >= (child[K+j]+child[K+k])*S, "binary step")
                    pairs += 1
                elif k < -K:
                    require(left >= (child[K+j]+N)*S, "tiny child")
    require(F / (1 + (R-1)**2/8) > Q(153982, 100000), "rounded lower")
    require(27*P**2 / 32 < Q(153974, 100000)**3, "alternating upper")
    print("PASS", sum(map(len, weights)), "weights,", pairs, "ordered grid triples")


def derive():
    """Optional integer fixed-point search. The proof only needs verify()."""
    exp = multipliers()
    weights = [[0]*len(I) for _ in range(2)]
    for step in range(5000):
        changed = False
        for s in (0, 1):
            v, u = weights[s], weights[1-s]
            for i in range(2*K+1):
                target = 3*K-i
                need = N+1
                if i > K:
                    need = max(need, N+max(u[target+1:]))
                for j in range(max(0, target-2*K), target//2+1):
                    cost = u[j]+u[target-j]
                    if cost > need:
                        need = cost
                new = (need*S + exp[s][i]-1) // exp[s][i]
                require(new <= N, "search exceeded unit bound")
                if new > v[i]:
                    v[i] = new
                    changed = True
        if not changed:
            print("Converged in", step+1, "passes")
            return weights
    raise RuntimeError("iteration limit reached")


def read():
    rows = Path(__file__).with_name("separation.txt").read_text(encoding="ascii").splitlines()
    return [list(map(int, row.split())) for row in rows]


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--derive", action="store_true", help="also recompute both tables")
    args = parser.parse_args()
    verify(read())
    if args.derive:
        rebuilt = derive()
        verify(rebuilt)
        require(rebuilt == read(), "tables differ")
