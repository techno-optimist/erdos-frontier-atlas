"""Rational Bernstein checks for the two angular cutoffs."""
from math import comb, factorial
from fractions import Fraction as F


def add(*ps):
    return [sum(p[i] for p in ps if i < len(p)) for i in range(max(map(len,ps)))]


def sc(c,p):
    return [c*x for x in p]


def mul(p,q):
    v = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j,y in enumerate(q):
            v[i+j] += x*y
    return v


def check(c,k,T,j):
    w = [1]
    power = [1]
    for a in range(1,j+1):
        power = mul(power,[0,-2*c,2])
        w = add(w,sc(F(1,factorial(a)),power))
    b = [1,-c]
    v2 = add(w,sc(-1,mul(b,b)))
    num = add([0,c*c],mul([c,-2],add(w,sc(-1,b))))
    test = add(sc(4*k*k,[0,0]+v2),sc(-1,mul(num,num)))
    if test[:4] != [0]*4:
        raise ArithmeticError('cancellation failed')
    p = test[4:]
    n = len(p)-1
    terms = [a*T**i/comb(n,i) for i,a in enumerate(p)]
    coeff = [sum(comb(z,i)*terms[i] for i in range(z+1)) for z in range(n+1)]
    print(c,k,T,j,n,min(coeff)//1)
    return min(coeff)>0


def main():
    for c,k,T in ((F(2),F(5),F(2,5)),(F(21,10),F(32,5),F(13,25))):
        for j in (11,12):
            if not check(c,k,T,j):
                raise ArithmeticError('invalid angular estimate')
    if check(F(2),F(4),F(2,5),12):
        raise ArithmeticError('weak cutoff accepted')
    print('All angular tests and control passed.')


if __name__=='__main__':
    main()
