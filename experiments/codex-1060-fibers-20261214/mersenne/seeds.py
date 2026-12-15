"""Certify exact preimage counts using factored seeds and a prime extension lemma."""
from math import prod, isqrt, lcm
import sys
import pathlib as _pathlib
import json
from functools import lru_cache

# Exponents from https://www.mersenne.org/primes/ checked 14 December 2026.
# We cite primality of the corresponding Mersenne numbers as external input.
EXP = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091, 756839, 859433, 1257787, 1398269, 2976221, 3021377, 6972593, 13466917, 20996011, 24036583, 25964951, 30402457, 32582657, 37156667, 42643801, 43112609, 57885161, 74207281, 77232917, 82589933, 136279841]
HERE = _pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import family


def need(ok, error):
    if not ok:
        raise ValueError(error)


def prime(p):
    return p >= 2 and all(p%d for d in range(2, isqrt(p)+1))


def invert(factors, only_odd=False):
    """Try all powers per base. A suffix's product of local lcms is a multiple
    of every attainable suffix image. It need not be attainable itself.
    """
    n = prod(p**a for p,a in factors)
    options = {}
    for p,a in factors:
        if p==2 and only_odd:
            continue
        row = [(1,1)]
        power = total = 1
        for _ in range(a):
            power *= p
            total += power
            h = power*total
            if n%h==0:
                row.append((power,h))
        if len(row)>1:
            options[p] = row
    # Eliminate primes with the fewest possible contributing bases first.
    # All entries in rows must eventually be tried unless a divisor test fails.
    todo = set(options)
    bases = []
    while todo:
        sets = []
        for q,_ in factors:
            contributors = [p for p in todo if any(v%q==0 for x,v in options[p])]
            if contributors:
                sets.append((len(contributors),-q,contributors))
        need(sets,'empty contributor list')
        _,_,group = min(sets)
        bases.extend(sorted(group,reverse=True))
        todo.difference_update(group)
    cap = [1]*(len(bases)+1)
    for i in range(len(bases)-1,-1,-1):
        cap[i] = cap[i+1]*lcm(*(v for x,v in options[bases[i]]))

    @lru_cache(20000)
    def solve(i,m):
        if m==1:
            return (1,)
        if cap[i]%m:
            return ()
        return tuple(x*k for x,v in options[bases[i]] if m%v==0
                     for k in solve(i+1,m//v))
    answers = sorted(solve(0,n))
    solve.cache_clear()
    need(len(set(answers))==len(answers),'repeated preimage')
    for k in answers:
        need((not only_odd or k%2) and n%k==0,'invalid input')
        t = k
        result = k
        for p,_ in factors:
            pp = 1
            while t%p==0:
                pp *= p
                t //= p
            result *= (p*pp-1)//(p-1)
        need(t==1 and result==n,'bad preimage')
    return answers


def prove(row):
    factors = row['factors_of_C']
    need([q for q,a in factors]==sorted(set(q for q,a in factors)) and
         factors[0][0]==2 and all(prime(q) and a>0 for q,a in factors),
         'bad prime factorization')
    n = prod(p**a for p,a in factors)
    a = factors[0][1]
    M = [p for p in EXP if p>=row.get('start',13)]
    need(M[0]*M[1]-M[0]-M[1] > a+1, 'two-omission inequality')
    odd = [q**i*((q**(i+1)-1)//(q-1))
           for q,e in factors if q>2 for i in range(1,e+1)]
    for p in M:
        if p<=max(x.bit_length() for x in odd):
            need(all(x%(2**p-1) for x in odd), 'a new prime is supplied by an old component')
        for b in range(2*p,p+a+2,p):
            need(n*(2**p-1)%(2**b-1)!=0, 'overlong singleton')
    base = invert(factors)
    new = invert([[2,a+1]]+factors[1:],True)
    need(len(base)==row['f'] and len(new)==row['g'], 'incorrect count')
    return (base, new), [len(base)+j*len(new) for j in range(len(M)+1)]


def main():
    need(len(EXP)==52 and sorted(set(EXP))==EXP and all(prime(p) for p in EXP),
         'exponent list error')
    rows = json.loads((HERE/'family.json').read_text())
    reference = family.verify()
    need(len(rows)==len(reference)==6, 'number of seeds')
    # The half-product lemma gives 1 through 6 using the first six primes.
    attained = set(range(1,7))
    for i,row in enumerate(rows):
        need((row['start'],row['f'],row['g'])==(13,7+i,6), 'spectrum index')
        inputs, got = prove(row)
        need(inputs==reference[i], 'input lists disagree')
        attained.update(got)
        print('seed', row['f'], '+', row['g'], 't up to', max(got))
    first_missing = next(i for i in range(1,max(attained)+2) if i not in attained)
    need(attained==set(range(1,301)), 'incomplete interval')
    print('initial interval',first_missing-1,'maximum',max(attained))
    for damage, reason in [
        (dict(rows[0],g=7), 'incorrect count'),
        (dict(rows[0],start=5), 'two-omission inequality'),
        (dict(rows[0],factors_of_C=[[2,6],[9,2]]), 'bad prime factorization')
    ]:
        try:
            prove(damage)
        except ValueError as err:
            need(str(err)==reason, 'wrong failure')
        else:
            raise ValueError('mutated seed accepted')
    print('Two inversions agree on all twelve input lists. Three damaged seeds rejected.')
    print(json.dumps({'interval':[1,300], 'external_Mersenne_primes':len(EXP),
                      'assumes_infinite_Mersenne_primes':False}))


if __name__=='__main__':
    main()
