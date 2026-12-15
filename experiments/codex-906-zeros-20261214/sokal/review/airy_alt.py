"""Pure rational brackets for the first four positive zeros of Ai(-x)."""
from fractions import Fraction as F
from math import factorial


def need(test):
    if not test:
        raise ArithmeticError("independent check failed")


def main():
    # Ai(-x)/Ai(0) = f(x), f(0)=1, f'(0)=I_1/I_0, I_j=integral_0^infty t^j exp(-t^3/3) dt
    need(sum(F(9**j,factorial(j)) for j in range(20))>5000)
    need(F(4*9+1,81*5000)<F(1,10000))
    def bound(k,n):
        return sum(F((-1)**j * 3**(2*j+k+1),(3*j+k+1)*factorial(j)) for j in range(n+1))
    def low(k): return bound(k,39)
    def high(k): return bound(k,40)+F(1,10000)
    a,b=F(72,100),F(74,100)
    need(low(0)>0 and low(1)>0 and a<low(1)/high(0) and high(1)/low(0)<b)
    def partial(r,x,m):
        s=0
        for j,base in [(0,F(1)),(1,r*x)]:
            term=base
            for k in range(m+1):
                s+=term
                term=-term*x**3/((j+3*k+3)*(j+3*k+2))
        return s
    for t,sgn in [(23,1),(24,-1),(40,-1),(41,1),(55,1),(56,-1),(67,-1),(68,1)]:
        x=F(t,10)
        need(x**3<(3*25+2)**2)
        L=min(partial(r,x,25) for r in (a,b))
        U=max(partial(r,x,26) for r in (a,b))
        need(sgn*L>0 and sgn*U>0)
        print(t,float(L),float(U))
    # Consecutive zeros in [0,6.8] are separated by at least pi/sqrt(6.8)>1.2.
    # This excludes any additional zero before 2.4 (would give three by parity).
    # It also excludes any extra zero between two consecutive sign brackets.
    need(F(314,100)**2 > F(12,10)**2 * F(68,10))


if __name__ == '__main__':
    main()
