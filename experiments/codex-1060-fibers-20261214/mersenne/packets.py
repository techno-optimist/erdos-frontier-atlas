"""Finite arithmetic in the load-two completion proof for h(n)=n*sigma(n)."""
from math import prod, isqrt
from fractions import Fraction as F


def require(test, reason):
    if not test:
        raise ValueError(reason)


def prime(p):
    return p >= 2 and all(p%i for i in range(2,isqrt(p)+1))


def odd_part(z):
    return z//(z & -z)


def check_bounds():
    # Include every exponent j >= 14 in the tail, even if 2^j-1 is composite.
    mers = prod(F(2**j, 2**j-1) for j in (2,3,5,7,13)) * F(8192,8191)
    require(mers < F(793,500), 'Mersenne alpha bound')
    require(2**11-1 == 23*89, 'exponent 11')
    # Non-Mersenne primes from 5 through 73 and the unrestricted prime powers.
    non_mers = [p for p in range(5,74,2) if prime(p) and (p & (p+1))]
    require(len(non_mers)==17, 'small prime count')
    whole=2*prod(F(2**j-2,2**j-1) for j in range(2,20)
                if not prime(j) or j==11)
    require(whole*prod(F(p,p-1) for p in non_mers)<4, 'prime power bound')
    mers = F(793,500)
    require(mers*F(3,4)*F(7,8)*F(24,23) < F(9,8), 'single factor 3')
    require(mers*F(12,11)*F(22,21) < 2, 'large single y prime')
    require(mers*F(6,5) < 2, 'small single y prime')
    require(mers*F(14,13)*F(18,17)*F(26,25)*F(34,33) < 2, 'two large y primes')
    require(mers*F(6,5)*F(20,19)*F(127,128)*F(302,301)*F(602,601) < 2,
            'large q with one missing supporting prime')
    require(prod(F(p+1,p) for p in (3,5,7,19,31,127))>F(2048,1023),
            'large q with all supporting primes')
    require((4*5*300)**15 < 2**195,'b bound')


def check_four_ratios():
    from math import gcd
    def U(p,r):
        return F((p+1)*(r+1),p*r+1)
    def alpha(*ps):
        return prod(F(p+1,p) for p in ps)
    def factors(t):
        return [p for p in range(3,t+1,2) if t%p==0 and prime(p)]
    cases=[]
    for B in range(7,151):
        ps=factors(B)
        q=2*B-1
        if B%3==0 or B!=prod(ps) or not prime(q):
            continue
        od=odd_part(prod(p+1 for p in ps))
        if 5%od==0:
            require(gcd(3*B,5*q)==1,'cofactor not coprime')
            cases.append((B,q,5*q//od,2/alpha(3,5,q,*ps)))
    require(cases==[(7,13,65,F(65,64)), (19,37,37,F(37,32)),
                    (31,61,305,F(305,256)), (79,157,157,F(157,128))],
            'wrong small ratio table')
    m=F(793,500)*F(3,4)
    require(m*F(314,313)<F(157,128),'157')
    require(m*F(31,32)*F(80,79)*F(122,121)<F(305,256),'61')
    require(m*F(7,8)*F(74,73)<F(37,32)<U(7,31),'37 start')
    require(m*F(31,32)*F(592,591)<F(37,32)==U(7,73),'37 end')
    v=m*F(7,8)*F(31,32)
    require(F(32,31)>F(65,64)*F(94,93),'13 start')
    require(v*F(260,259)<F(65,64)<U(103,127),'13 middle')
    require(max(v*F(640,639)**2,v*F(127,128)*F(80,79)*F(640,639))<F(65,64),'13 end')
    require(pow(2,9,19)==18 and all(not prime(p) for p in
            [147,295,129,159,319,25,51,207,415]),'small exclusions')


def possible_parts(b, q):
    # Remove every potential Mersenne prime factor of M_b.
    # A candidate M_l dividing M_b can itself be composite, so use subsets.
    M = (1<<b)-1
    exps = [l for l in range(2,b+1) if b%l==0 and prime(l)]
    if len(exps)>2:
        return
    for mask in range(1<<len(exps)):
        factors = [(1<<l)-1 for i,l in enumerate(exps) if mask & (1<<i)]
        if M%prod(factors):
            continue
        r=M//prod(factors)
        # Enumerate allowable p=odd*2^a-1 for a single non-Mersenne prime.
        if odd_part(r+1) in (5,q,5*q):
            yield factors+[r]
        # The two non-Mersenne primes must have odd sigma parts 5 and q.
        for a in range(1,b):
            p=5*(1<<a)-1
            if r%p==0 and odd_part(r//p+1)==q:
                yield factors+[p,r//p]


def small_factors(m):
    return [p for p in range(2,m+1) if m%p==0 and prime(p)]


def check(last_b=195):
    check_bounds()
    cases=[]
    for q in range(13,301,4):
        if not prime(q):
            continue
        y=5*q
        C=3*(q+1)//2
        F0=small_factors(C)
        if C!=prod(F0):
            continue
        for b in range(3,last_b+1,2):
            M=(1<<b)-1
            x=C*M
            for F1 in possible_parts(b,q):
                ps=F0+F1
                if prod(p+1 for p in ps)==(1<<(b-1))*y:
                    cases.append((b,x,y,ps))
    return cases
def squarefree_h(n):
    factors = small_factors(n)
    require(prod(factors)==n, 'not squarefree')
    return n * prod(p+1 for p in factors)


def packet(b,x,y):
    require(all(x%p for p in small_factors(y)), 'shared prime')
    require(squarefree_h(x)==(1<<(b-3))*((1<<b)-1)*squarefree_h(y),
            'wrong completion')


def main():
    check_four_ratios()
    cases=check()
    require(cases==[(9,29127,185,[3,19,7,73])], 'unexpected survivors')
    for b,x,y in ((4,5,1),(9,29127,185),(10,341,1)):
        packet(b,x,y)
    require(not check(8), 'damaged cutoff retained the case')
    for altered in ((9,29127,37),(10,341,11)):
        try:
            packet(*altered)
        except ValueError:
            pass
        else:
            raise ValueError('damaged witness survived')
    print('c=2 verified b=4,9,10. Final case',cases)
    print('Wrong residual, shared prime and shortened search all rejected.')


if __name__ == '__main__':
    main()
