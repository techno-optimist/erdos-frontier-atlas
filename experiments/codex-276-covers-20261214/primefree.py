"""Exact finite-cover checks for Fibonacci-like sequences. Python 3.9+."""
from functools import lru_cache
from math import gcd, isqrt, lcm, prod

COVER = (2, 3, 5, 7, 11, 17, 19, 23, 31, 41, 47, 61, 107, 181, 541, 1103, 2521)
START = (106276436867, 35256392432)
TARGET = 1821895895860356790898731230
CAP = 180
LIMIT = 5000
SMALL = (2, 3, 5, 7, 11, 13, 17, 19)


def need(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)


def primes(n):
    return [p for p in range(2, n+1) if all(p % j for j in range(2, isqrt(p)+1))]


def tables(cutoff=CAP):
    # Keep rank, lower price. LIMIT denotes an unknown prime >= LIMIT.
    f, table = [0, 1], []
    donors = primes(LIMIT-1)
    for r in range(2, cutoff+1):
        f.append(f[-1] + f[-2])
        b = r
        for q in SMALL:
            while b % q == 0:
                b //= q
        if b > 1:
            continue
        v = f[r]
        for i in range(1, r):
            if not r % i:
                while gcd(v, f[i]) > 1:
                    v //= gcd(v, f[i])
        for p in donors:
            if v % p == 0:
                table.append((r, p))
                while v % p == 0:
                    v //= p
        while v >= LIMIT:
            table.append((r, LIMIT))
            v //= LIMIT
    # Every prime with rank > cutoff costs at least cutoff.
    need(all(any(f[i] % p == 0 for i in range(1, cutoff+1)) for p in primes(cutoff-1)))
    return table


def witness(table, pair=START):
    a,b = pair
    need(prod(COVER) == TARGET and min(pair)>max(COVER) and gcd(a,b)==1)
    matches = [(r,p) for r,p in table if p in COVER]
    need(len(matches)==17 and {p for r,p in matches} == set(COVER))
    period = lcm(*(r for r,p in matches))
    need(period==720)
    for i in range(period):
        need(any(a % p == 0 for p in COVER), i)
        a,b = b,a+b


def bits(u):
    return u.bit_count() if hasattr(int, "bit_count") else bin(u).count("1")


@lru_cache(maxsize=400)
def repunit(g, period):
    # Bits 0,g,2g,...,period-g.
    return ((1 << period)-1)//((1 << g)-1)


def canonical(h, g, path):
    # At every q-adic digit, choose a used child or the least unused one.
    for q in SMALL:
        v = q
        while g % v == 0:
            step = v//q
            used = {a % v for r,a in path if r % v == 0}
            if h % v not in used:
                for earlier in range(h % step, h % v, step):
                    if earlier not in used:
                        return False
            v *= q
    return True


def search(table, n, ceiling=None, cutoff=CAP):
    # Search for the cheapest irredundant system of size n. If ceiling is
    # specified, retain systems of product at most ceiling (inclusive).
    unit = lcm(*range(1, cutoff+1))
    calls = [0]*(n+1)
    largest, terminals = [1,0], []

    def visit(period, U, slots, path, cost):
        k = len(path)
        calls[k] += 1
        if ceiling is not None and cost>ceiling:
            return
        if not U:
            need(k==n)
            terminals.append((cost,tuple(path)))
            return
        if k==n:
            return
        m = n-k
        size = bits(U)
        bound = period*m//size
        if ceiling is not None:
            prices = sorted([p for r,p in slots]+[cutoff]*m)
            ceiling_one = ceiling // (cost*prod(prices[:m-1]))
            if prices[m-1] > ceiling_one:
                return
            slots = [(r,p) for r,p in slots if p <= ceiling_one]
        # Maximum number of newly covered residues per original period,
        # measured in units of 1/unit.
        cap, counts = {}, {1:size}
        for r,p in slots:
            if r in cap:
                continue
            g = gcd(period,r)
            if g not in counts:
                mask = repunit(g,period)
                counts[g] = max(bits(U & (mask<<a)) for a in range(g))
            cap[r] = (unit//r)*g*counts[g]
        placeholder = period*(unit//cutoff)
        demand = size*unit
        scores = sorted([cap[r] for r,p in slots]+[placeholder]*m,reverse=True)
        if sum(scores[:m]) < demand:
            return
        for q in SMALL:
            if period % q:
                continue
            power = q
            while period % (q*power)==0:
                power *= q
            req = q-sum(r % power == 0 for r,a in path)
            if req <= 0:
                continue
            if req > m:
                return
            forced = sorted([cap[r] for r,p in slots if not r%power]+
                            [placeholder]*m,reverse=True)
            other = sorted([cap[r] for r,p in slots if r%power]+
                           forced[req:]+[placeholder]*m,reverse=True)
            if sum(forced[:req])+sum(other[:m-req]) < demand:
                return
        largest[1] = max(largest[1],bound)
        need(bound <= cutoff or (ceiling is not None and cost*cutoff**m > ceiling),
             "unhandled next rank", n,path,bound)
        while slots and slots[0][0] <= bound:
            r,p = slots[0]
            g = gcd(period,r)
            M = period*r//g
            largest[0] = max(largest[0],M)
            need(M<=500000)
            lifted = U*repunit(period,M)
            for h in range(g):
                if U & (repunit(g,period)<<h) and canonical(h,g,path):
                    rem = lifted & ~(repunit(r,M)<<h)
                    visit(M,rem,slots[1:],path+[(r,h)],cost*p)
            # Skip this rank. No more expensive multiple can then be used
            # if the skipped slot represents a known prime.
            slots = [(b,t) for b,t in slots if b!=r and
                     (b%r or p==LIMIT or t<p)]

    visit(1,1,table,[],1)
    print(n, sum(calls), largest, len(terminals), sorted(set(t[0] for t in terminals)))
    return terminals


def main():
    table = tables()
    need(tuple(primes(20)) == SMALL and prod(primes(80)[:21]) > TARGET)
    need(len(table) == 239 and sum(p==LIMIT for r,p in table) == 159)
    # For ranks 3,15 the second residue may introduce child 1 modulo 5.
    # The next choice of rank 20 can reuse 1 or take 0, but cannot take 2.
    path = [(3,0),(15,1)]
    need([a for a in range(5) if canonical(a,5,path)] == [0,1])
    witness(table)
    try:
        witness(table,(START[0], START[1]+1))
    except ArithmeticError:
        pass
    else:
        raise ArithmeticError("bad start accepted")
    hits = []
    for n in (16,17,18,19,20):
        hits += search(table,n,None if n==16 else TARGET)
    need(hits and all(cost==TARGET for cost,path in hits))
    print("minimum cardinality 17, minimum product", TARGET)


if __name__ == "__main__":
    main()
