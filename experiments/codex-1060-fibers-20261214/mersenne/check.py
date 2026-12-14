"""Small checks of the exact-multiplicity lemma. No huge integer construction."""
from itertools import combinations, product
from math import prod, isqrt
import json

SEEDS = [
    ({2: 3, 3: 3, 5: 1, 7: 1, 13: 1}, 98280, 5, [180], [315, 351]),
    ({2: 8, 3: 5, 5: 1, 7: 2, 11: 3, 13: 1, 19: 1, 31: 1, 61: 1},
     9474992194187520, 7, [46957680, 53698788], [90980505, 93972879]),
]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def is_prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p)+1))


def factor(n):
    d = {}
    i = 2
    while i*i <= n:
        while n % i == 0:
            d[i] = d.get(i, 0) + 1
            n //= i
        i += 1
    if n != 1:
        d[n] = 1
    return d


def h(n):
    return n * prod(sum(p**i for i in range(e+1)) for p,e in factor(n).items())


def roots(target, support, *, odd=False):
    """Visit all divisors, forming k and sigma(k) multiplicatively."""
    require(all(e > 0 and is_prime(p) for p,e in support.items()), 'bad factor')
    require(prod(p**e for p,e in support.items()) == target, 'wrong product')
    options = []
    for p, e in support.items():
        if odd and p == 2:
            continue
        row = [(1, 1)]
        power = sigma = 1
        for _ in range(e):
            power *= p
            sigma += power
            row.append((power, sigma))
        options.append(row)
    def step(i, k, s):
        if i == len(options):
            if k*s == target:
                yield k
            return
        for pk, ps in options[i]:
            if pk*ps*k*s > target:
                break
            yield from step(i+1, pk*k, ps*s)
    return sorted(step(0, 1, 1))


def table(C, pf, exponents):
    n = C
    pf = pf.copy()
    for p in exponents:
        m = 2**p-1
        require(is_prime(m) and m not in pf, 'new prime missing')
        pf[2] += p
        pf[m] = 1
        n *= (m+1)*m
    return n, roots(n, pf)


def checks():
    tested = 0
    exact = set()
    for pf, C, threshold, normal, new in SEEDS:
        require(roots(C, pf) == normal, 'base preimages')
        pf2 = pf.copy()
        pf2[2] += 1
        require(roots(2*C, pf2, odd=True) == new, 'odd preimages')
        require(all(h(k)==C for k in normal) and all(h(k)==2*C for k in new),
                'individual witness')
        big = max(q for p,e in pf.items() if p != 2 for i in range(1,e+1)
                  for q in factor(h(p**i)))
        require(big == max(pf) < 2**threshold-1, 'odd support reaches new prime')
        require(5*7-5-7 > pf[2]+1, 'two omissions possible')
        # The only overlong singleton candidate is p=7,b=14 in row two.
        for p in range(threshold, pf[2]+2):
            if not is_prime(2**p-1):
                continue
            for b in range(2*p,p+pf[2]+2,p):
                require((C*(2**p-1))%(2**b-1) != 0, 'extra omission works')
        pool = [p for p in (5, 7, 13, 17) if p >= threshold]
        for size in range(len(pool)+1):
            for T in combinations(pool,size):
                n, got = table(C,pf,T)
                M = prod(2**p-1 for p in T)
                expected = [k*M for k in normal]
                expected += [k*2**(p-1)*(M//(2**p-1)) for k,p in product(new,T)]
                require(got == sorted(expected), 'table inversion')
                if C==SEEDS[1][1] and T==(7,13,17):
                    require(n==177556248389044339284600895827534151680 and
                            len(got)==8,'eightfold case')
                tested += 1
        # Cardinality of supplied primes is external, this checks the indexing.
        number = 50 if threshold==5 else 49
        exact.update(len(normal)+len(new)*t for t in range(number+1))
    require(exact == set(range(1,102)), 'gap in claimed range')
    # A collision of supports invalidates the unrestricted extension.
    C = SEEDS[0][1]
    n = C*h(7)
    require(len(roots(n,factor(n))) != 3, 'damaged seed went undetected')
    try:
        table(C, SEEDS[0][0], [3])
    except ValueError as err:
        require(str(err)=='new prime missing', 'wrong rejection')
    else:
        raise ValueError('nonfresh prime accepted')
    # Test the large-prime law on actual primes, without using its case split
    # for inversion. Include n=6, r=127, where the Mersenne term is needed.
    extensions = 0
    for n in range(1,31):
        f = len(roots(n,factor(n)))
        g = len(roots(2*n,factor(2*n),odd=True))
        for r in [101,127,257,521,8191]:
            require(is_prime(r),'prime control')
            if r<=max(3,n*n+2*n):
                continue
            target=n*r*(r+1)
            got=roots(target,factor(target))
            require(len(got)==f+g*int((r&(r+1))==0),'extension law')
            if (n,r)==(6,127):
                require(len(got)>f,'omitting Mersenne term would pass')
            extensions+=1
    return dict(seed_tables=tested,extension_tests=extensions,controls='PASS',
                supplied_prime_count=52,consecutive_multiplicities=max(exact))


if __name__ == '__main__':
    print(json.dumps(checks(), sort_keys=True))
