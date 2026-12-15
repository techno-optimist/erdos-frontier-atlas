"""Exact recurrence for covers by at most six Fibonacci ranks."""
from math import gcd, lcm


def need(ok):
    if not ok:
        raise ArithmeticError("Fibonacci cover check failed")


def ranks():
    out = []
    F = [0, 1]
    for j in range(2, 97):
        F.append(F[-1]+F[-2])
        x = j
        for p in (2, 3, 5):
            while x % p == 0:
                x //= p
        if x != 1:
            continue
        x = F[j]
        for _, p in out:
            while x % p == 0:
                x //= p
        p = 2
        while p*p <= x:
            if not x % p:
                out.append((j,p))
                while x % p == 0:
                    x //= p
            p += 1
        if x > 1:
            out.append((j,x))
    return out


def search(cap=96):
    available = ranks()
    seen = [0]*7
    max_rank = [0]*6
    solutions = {}

    def visit(L,U,first,chosen):
        # Bit i of U marks an index still uncovered modulo L.
        k = len(chosen)
        seen[k] += 1
        if U == 0:
            solutions[chosen] = solutions.get(chosen,0)+1
            return
        if k == 6:
            return
        rmax = 2*(6-k)*L // bin(U).count("1")
        max_rank[k] = max(max_rank[k], rmax)
        need(rmax <= cap)
        for j in range(first,len(available)):
            r,p = available[j]
            if r > rmax:
                break
            g = gcd(L,r)
            M = L*r//g
            ones = (1 << M)-1
            V = U*(ones//((1 << L)-1))
            pattern = ones//((1 << r)-1)
            for h in range(g):
                blocked = (pattern << h) | (pattern << ((h+1)%r))
                rem = V & ~blocked
                if rem == V:
                    continue
                visit(M,rem,j+1,chosen+(p,))

    visit(1,1,0,())
    return seen,max_rank,solutions


def first_rank(p):
    x, y = 0, 1
    for r in range(1, p*p+1):
        x, y = y, (x+y) % p
        if not x:
            return r
    raise ArithmeticError("missing prime rank")


def starts(primes, upper):
    M = lcm(*(first_rank(p) for p in primes))
    found = []
    for b in range(2,upper+1):
        for a in range(1,b):
            if gcd(a,b) != 1:
                continue
            x,y = a,b
            for _ in range(M):
                if all(x % p and y % p for p in primes):
                    break
                x,y = y,x+y
            else:
                found.append((a,b))
    return found


def main():
    A = (2,3,5,11,61,41)
    B = (2,3,7,47,23,1103)
    C = (3,7,47,2207,1087,4481)
    D = (2,3,7,23,5,11,41,31)
    seen, max_rank, solutions = search()
    need(seen == [1,6,52,685,7382,55524,114844])
    need(max_rank == [12,30,48,72,96,96])
    need(solutions == {A:4, B:16, C:1})
    small = [p for p in range(2,61) if all(p % q for q in range(2,p))]
    need([first_rank(p) for p in small] ==
         [3,4,5,8,10,7,9,18,24,14,30,19,20,44,16,27,58])
    need(starts(A,149) == [(4,149)] and not starts(B,149) and not starts(C,149))
    need(starts(D,68) == [(9,68)])
    try:
        search(95)
    except ArithmeticError:
        pass
    else:
        raise ArithmeticError("missed inadequate rank table")
    print("rank caps", max_rank)
    print("nodes by depth", seen)
    print("terminal patterns", solutions)
    print("minimum starts (4,149) and (9,68) verified")


if __name__ == "__main__":
    main()
