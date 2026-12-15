"""Direct checks of the binary lift of README.md, using only Python integers."""
from itertools import combinations, product
from random import Random


def second(a):
    return (a * (a - 1) // 2) % 2


def check_pair(a, b, r, x, y):
    n = len(a)
    idx = range(n)
    pairs = list(combinations(idx, 2))
    active = range(r)
    mates = [(i, i + 1) for i in range(0, r, 2)]
    edges = list(combinations(active, 2))
    if any((b[i, j] % 2) != int((i, j) in mates) for i, j in pairs):
        raise ValueError("wrong parity of coefficients")

    def q(z):
        return sum(a[i] * z[i]**2 for i in idx) + sum(b[i, j] * z[i] * z[j] for i, j in pairs)

    def phi(z):
        value = q(z)
        return ([e % 2 for e in z] +
                [(second(z[i]) + value * z[i]) % 2 for i in active] +
                [(z[i] * z[j]) % 2 for i, j in edges])

    def h(z, mod):
        v = z[:n]
        t = z[n:n+r]
        w = dict(zip(edges, z[n+r:]))
        u = [a[i] * v[i] for i in idx] + [w[e] for e in mates]
        value = (sum(second(a[i]) * v[i] for i in idx) +
                 sum(second(b[i, j]) * v[i] * v[j] for i, j in pairs) +
                 sum(t[i] * v[i ^ 1] for i in active) +
                 sum(s * t0 for s, t0 in combinations(u, 2)) +
                 sum(v[i] * v[j] + w[i, j] for i, j in mates) +
                 sum(w[i, k] * w[j, l] + w[i, l] * w[j, k]
                     for (i, j), (k, l) in combinations(mates, 2)))
        if mod:
            value += sum(a[i] * v[i] for i in idx) + sum(v[i] * v[j] for i, j in mates)
        return value % 2

    px, py = phi(x), phi(y)
    for z, p in [(x, px), (y, py), ([s-t for s,t in zip(x,y)], [s^t for s,t in zip(px,py)])]:
        value = q(z)
        for mod in [0, 1]:
            if h(p, mod) != (second(value) + mod * value) % 2:
                raise ArithmeticError((a,b,r,x,y,mod,z))


def run():
    count = 0
    # Exhaust all residues of coefficients and coordinates modulo four in rank two.
    for a0, a1, b01, x0, x1, y0, y1 in product(range(4), repeat=7):
        check_pair([a0,a1], {(0,1): b01}, 2*(b01 % 2), [x0,x1], [y0,y1])
        count += 1
    print("Verified all", count, "rank-two residue cases.")
    gen = Random(503)
    count = 0
    for n in [3,4,5,7,8,9,11,15,23,25,29,31,33,37,39,41,45]:
        for r in sorted({0,2,2*(n//4),2*(n//2)}):
            for _ in range(10):
                a = [gen.randrange(-9,10) for i in range(n)]
                b = {(i,j): 2*gen.randrange(-5,6)+int(j < r and j == (i ^ 1))
                     for i,j in combinations(range(n),2)}
                x,y = ([gen.randrange(-20,21) for i in range(n)] for _ in range(2))
                check_pair(a,b,r,x,y)
                count += 1
    print("Verified", count, "additional fixed-seed tests through dimension 45.")


if __name__ == "__main__":
    run()
