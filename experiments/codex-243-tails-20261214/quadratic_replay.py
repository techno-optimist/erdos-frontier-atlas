"""Exact finite checks for the quadratic reciprocal-tail argument."""
from math import isqrt

def require(condition):
    if not condition:
        raise ValueError('failed arithmetic check')

for offset, expected in [(0, [-8,4]), (-4, [16,44,52])]:
    hits = []
    for d in range(-15, 10000):
        if d*d + offset <= 0:
            continue
        N = (4*d**3+48*d*d-63 if offset == 0 else
             4*d**3-48*d*d-24*d+257)
        if N >= 0 and isqrt(N)**2 == N:
            hits.append(d)
    require(hits == expected)
    print('offset',offset,'signed d',hits,'A',[d*d+offset for d in hits])

for A,b,p,r in [(3,1,7,1), (16,-1,29,24), (64,-1,17,8),
                (252,-1,19,6), (1932,-1,11,5), (2700,-1,37,26)]:
    def P(i):
        return (A*i*(i+1)+b) % p
    require(P(r) == 0 and all(p%j for j in range(2,isqrt(p)+1)))
    S = {(-P(r+1))%p}
    trace = [sorted(S)]
    for i in range(r-1,r-4,-1):
        target = {P(i)*y%p for y in S}
        S = {x for x in range(p) if x*(x+P(i+1))%p in target}
        trace.append(sorted(S))
        if not S:
            break
    require(not S)
    print(A,b,p,r,trace)
