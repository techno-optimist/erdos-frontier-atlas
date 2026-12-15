"""Exact controls for cube.md. No external modules and no bad-pair assumption."""
from functools import reduce
from itertools import combinations, product
from math import gcd, isqrt


def check(condition):
    if not condition:
        raise ArithmeticError("failed arithmetic condition")


def ring_ops(D):
    def mul(u, v):
        x, y = u
        w, t = v
        return x*w - D*y*t, x*t + y*w

    def norm(v):
        return v[0]**2 + D*v[1]**2

    def ideal(gens):
        # Z-span of generators and their multiples by sqrt(-D).
        return [x for g in gens for x in (g, mul(g, (0, 1)))]

    return mul, norm, ideal


def index(gens):
    # Index of a rank-two lattice from the gcd of its maximal minors.
    return reduce(gcd, (abs(a*d-b*c) for (a,b), (c,d) in combinations(gens, 2)))


def test_cube(d, H0, s0, z, ell, N, tweak=0):
    D = d*s0
    check(all(D % (p*p) for p in range(2, isqrt(D)+1)))
    mul, norm, ideal = ring_ops(D)
    alpha = (d*ell, z*H0)
    check(norm(alpha) == d*N**3)
    I = [(d, 0), (0, 1)]
    J = [(N, 0), alpha]
    IJ = [mul(u, v) for u, v in product(I, J)]
    check(index(ideal(IJ)) == d*N)
    # Directly cube the generators. Check both inclusions by computing
    # the indices of each lattice and that of their sum.
    cube = ideal([mul(mul(u,v),w) for u,v,w in product(IJ, repeat=3)])
    principal = ideal([mul((d, 0), (alpha[0]+tweak, alpha[1]))])
    check(index(cube) == index(principal) == index(cube + principal) == (d*N)**3)
    # A principal integral ideal of index d*N has a generator of that norm.
    check(all(isqrt(d*N-D*y*y)**2 != d*N-D*y*y
              for y in range(isqrt(d*N//D)+1)))
    return d*N


def discriminant(a, b, c, d):
    return b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d


def test_forms():
    count = 0
    for D in (1,2,3,23,31,930):
        mul, norm, _ = ring_ops(D)
        for a, b in product(range(1,8), repeat=2):
            # Reconstruct the two cubics from alpha * (X+Y*tau)^3.
            F, G = zip(*(mul((a,b), t) for t in
                         [(1,0), (0,3), (-3*D,0), (0,-D)]))
            check(discriminant(*F) == 108*D**3*norm((a,b))**2)
            check(discriminant(*G) == 108*D*norm((a,b))**2)
            count += 2
    return count


def test_grid():
    # For the two-place inequality it suffices to allocate nine quarters
    # if the two nonnegative exponents sum to at least ten quarters.
    pairs = [(k, 9-k) for k in range(10)]
    for i in range(11):
        # At a grid boundary the pair of floors sums to ten.
        # Just to the right it sums to nine.
        for j in (10-i, max(0, 9-i)):
            check(any(x <= i and y <= j for x,y in pairs))
    return len(pairs)


if __name__ == "__main__":
    # These satisfy the norm equation only. Neither is a bad row.
    controls = [(1,1024,23,3,163,601), (3,16,310,1,7,43)]
    print("Nonprincipal ideals with principal cube, indices",
          [test_cube(*args) for args in controls])
    print("Binary cubic discriminants", test_forms())
    print("Quarter-grid choices", test_grid())
    for args in controls:
        try:
            test_cube(*args, tweak=1)
        except ArithmeticError:
            continue
        raise ArithmeticError("wrong principal generator accepted")
    print("Rejected two perturbed generators")
