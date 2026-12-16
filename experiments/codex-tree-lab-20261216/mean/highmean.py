"""Small exact controls for hub, field, stack, rotate and third. Python 3.9+, slots.py."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, prod
from pathlib import Path
from runpy import run_path

slots = run_path(str(Path(__file__).with_name("slots.py")))
catalogue, stats, subdivision, sizes = (
    slots[name] for name in ("catalogue", "stats", "subdivision", "sizes"))


def require(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def check_maximal(tree):
    # Include vs exclude any vertex still unprocessed. At the end count
    # exactly those independent sets that dominate every vertex.
    rows = []

    def label(node, parent):
        i = len(rows)
        rows.append(1 << i)
        if parent >= 0:
            rows[i] |= 1 << parent
            rows[parent] |= 1 << i
        for child in node:
            label(child, i)
    label(tree, -1)
    full = (1 << len(rows))-1

    def count(todo, dominated, weight):
        if not todo:
            return weight if dominated == full else 0
        bit = todo & -todo
        row = rows[bit.bit_length()-1]
        return (count(todo ^ bit, dominated, weight)
                + count(todo & ~row, dominated | row, weight//2))
    require(0 < count(full, 0, full+1) <= full+1, "maximal-set inequality")


def weighted(poly, activity):
    terms = [x*activity**i for i, x in enumerate(poly)]
    return sum(terms), Q(sum(i*w for i, w in enumerate(terms)), sum(terms))


def check_budgets(tree):
    # Compare the three update identities to direct polynomial differentiation.
    # They are linear in h and M, so test the two basis vectors at activity 3.
    for h, M in ((1, 0), (0, 1)):
        def node(t):
            children = [node(s) for s in t]
            _, out, full = stats(t)
            a0, a = len(out)-1, len(full)-1
            delta = a-a0
            k = sum(c[0] for c in children)
            require(delta == int(k == 0), "gain")
            Z, mu = weighted(full, 3)
            Z0, m0 = weighted(out, 3)
            m1 = (Z*mu-Z0*m0)/(Z-Z0)
            u, v, w = (h*a-M*(j-m) for j, m in ((a, mu), (a0, m0), (a, m1)))
            require(v == h*delta + sum(c[1] for c in children), "vacant")
            require(w == h*delta + sum(c[2] for c in children) - M*(k+delta-1),
                    "occupied")
            require(Z*u == Z0*(v-M*delta) + (Z-Z0)*w, "total")
            return delta, u, v
        node(tree)


def check_trees():
    count = 0
    for n, trees in catalogue(12).items():
        for t in trees:
            check_maximal(t)
            check_budgets(t)
            # The root-vacant coefficient one short in the terminal.
            _, out, full = stats(subdivision(t))
            require(len(full) == n+1 and full[n] == 1, "full choice")
            require(len(out) == n and out[-1] == sizes(t)[0], "one short")
            count += 1
    print(f"PASS {count} rooted representatives, maximal sets, budgets, terminals")


def check_hubs():
    count = 0
    for degree in range(2, 5):
        for arms in product((1, 2, 3), repeat=degree):
            tree = tuple((((),),)*x for x in arms)
            _, out, full = stats(tree)
            require(len(full) == 1+degree+sum(arms), "hub maximum")
            for lam in (1, 3, 17):
                z = weighted(full, lam)[0]
                z0 = weighted(out, lam)[0]
                w = [Q(1+2*lam, 1+lam)**x/lam for x in arms]
                require(Q(z-z0, z0) == lam*prod(y/(1+y) for y in w), "hub odds")
                count += 1
    print(f"PASS {count} hub comparisons")


def check_stack():
    # Choose an exact rational target in units h. Check bottom-up fields
    # independently at every node, including the full counting identity.
    count = 0
    for d, s in ((2, 5), (3, 3), (5, 2), (7, 1), (12, 1)):
        K = d**(2*s+1)
        for numerator in (0, 1, 5, 8, 12):
            D = d**3
            c = Q(1, d-1)
            n0 = 32*d*D + (D-1)//(d-1)
            target = n0 + D*Q(numerator, 13)
            zstar = (target+c)/d
            L = (d+1)*zstar
            sizes = [n0+D*(((i+1)*numerator)//13-(i*numerator)//13)
                     for i in range(K)]
            values = [L-x-c for x in sizes]
            p = q = 0
            for j in range(1, 2*s+2):
                values = [L-sum(values[i:i+d]) for i in range(0, len(values), d)]
                require(all(abs(v-zstar) <= D for v in values), "balanced fields")
                if j % 2:
                    q += len(values)
                else:
                    p += len(values)
            require(len(values) == 1, "top root")
            a = sum(sizes)+p
            b = K+p-q
            require(b*(d+1) == d*K-1, "shortfall")
            require(a == b*(L-c)+values[0]-c, "root accounting")
            count += 1
    print(f"PASS {count} balanced terminal trees")


def check_rotations():
    # Use units log 2 for log fields, with integral guards chosen to include
    # exact resonances A=P, as well as rotations immediately on either side.
    count = adjusted = 0
    for B in (1, 3, 10, 29):
        for P in (10*B, 25*B, 127*B):
            D = P+1
            for A in (8*B, P-1, P, P+1, 2*P-1, 2*P, 10*P+1):
                L = A+D
                U = A
                k = lost = 0
                correction = False
                for J in range(1, 257):
                    extra = -((U-P+B)//A)
                    raw = U-P+extra*A
                    require(-B <= raw < A-B and 0 <= extra <= D-1, "rotation")
                    require(not correction or extra >= 1, "charge")
                    removed = max(0, B-raw)
                    correction = removed > 0
                    adjusted += int(correction)
                    V = L-U-extra*A
                    U = L-V-(D-1-removed)
                    require(B <= U < A-B and V >= B and removed < D-1, "guard")
                    k += extra
                    lost += removed
                    require(lost <= (2*B+1)*(1+k), "adjustment cost")
                    S = D*(1+k)+(D-1)*J-lost
                    require(L-U == S-k*L, "affine count")
                    count += 1
                if A == P:
                    require(lost > 0, "zero-field resonance went undetected")
            L = 9*D
            A = L-D
            steps = (A-2*P)//P
            base = A-steps*P
            U = base
            for k in range(1, 257):
                V = L-U-base
                U = L-V-P
                steps += 1 + (A-2*P)//P
                require(V > B and 3*P <= U < 5*P, "merge")
                while U >= 3*P:
                    U -= P
                    steps += 1
                require(2*P <= U < 3*P and U == (1+k)*A-steps*P, "reduction")
                count += 1
    print(f"PASS {count} path and merge steps, {adjusted} guarded adjustments")


def check_rounding():
    # The periodic minimum in log 2 units. Multiplying the difference
    # between consecutive candidate values by 2^x leaves the sign of
    # log 2 * 2^x - 1. The following comparisons encode e^t=2^k exactly
    # in the derivative of G, taking L/b rational.
    count = 0
    for power in range(7, 15):
        L = 2**power
        for shift in range(-3, 4):
            k = power+shift
            require((2**k >= L) == (shift >= 0), "sign of derivative")
            # At L/b=2^power, the continuous and lattice minimizers coincide.
            # Compare (1+2^-k)^L (1+2^k), the exponential of L*G(k log 2).
            ratio = Q(1+2**k, 2**k)**L * (1+2**k)
            best = Q(1+L, L)**L*(1+L)
            require((ratio == best) if shift == 0 else (ratio > best), "lattice")
            count += 1
    # Test the soft correction independently of numerical logs. Use
    # log 2 units and substitute rational values of z-t in the identities.
    for L in (4096, 8192, 16384):
        t = L.bit_length()-1
        for eta in (Q(1, L), Q(2, L), Q(3, 2*L)):
            z, m = t+eta, L-t
            B = 12*t
            P = L-4*B
            U, k = z, 0
            for J in range(1, 301):
                extra = ceil((P+B-U)/z)
                V = L-U-extra*z
                U = L-V-P
                require(extra > 0 and V >= B and B <= U < B+z, "soft guard")
                k += extra
                S = m*(k+1)+P*J
                require(S == k*L+(L-U)+(k+1)*eta, "soft term")
                require(S != k*L+(L-U), "uncorrected control")
                count += 1
    print(f"PASS {count} lattice-minimum and corrected path identities")


if __name__ == "__main__":
    check_trees()
    check_hubs()
    check_stack()
    check_rotations()
    check_rounding()
