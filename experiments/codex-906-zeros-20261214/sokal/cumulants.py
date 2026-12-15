"""Small graph laws by exact extraction with a stabilization check."""
from math import factorial, isqrt, prod
from fractions import Fraction


def need(test):
    if not test:
        raise ArithmeticError("graph law diagnostic failed")


def exact(a,b):
    q,r = divmod(a,b)
    need(not r)
    return q


def tables(M):
    # C_n = -n [x^n] log E_q(-x). Use x E' = -E sum C_n x^n.
    # The prime on E here denotes differentiation of E_q(-x) in x.
    terms = [(k,k*(k-1)//2,(-1)**k*factorial(k))
             for k in range(1,isqrt(2*M)+3) if k*(k-1)//2<=M]
    scale = [prod(k**(j//b) for k,b,_ in terms if b) for j in range(M+1)]
    shifted = [(k,b,[exact(scale[j],scale[j-b]*d) for j in range(b,M+1)])
               for k,b,d in terms]
    table = []
    for n in range(1,M+2):
        v = [0]*(M+1)
        for k,b,mul in shifted:
            if k<n:
                w = table[n-k-1]
                for j,x in enumerate(mul,b):
                    v[j] -= x*w[j-b]
            if k==n:
                v[b] -= n*mul[0]
                break
        need(v[0]==1)
        table.append(v)
    return scale,table


def extract(n,v,scale,products):
    # n C A' = C' A, C (log C)' = C'.  Store A at scale s[j] n^j j!.
    # Store q(log C)' at scale s[j].
    powers = [1]
    a = [1]
    l = [0]
    for j in range(1,len(v)):
        powers.append(powers[-1]*j*n)
        sa = 0
        sl = j*v[j]
        for i in range(1,min(j,n*(n-1)//2)+1):
            w = v[i]*products[j][i]
            sa += (i-n*(j-i))*w*a[j-i]*(powers[j-1]//powers[j-i])
            sl -= w*l[j-i]
        a.append(sa)
        l.append(sl)
    return ([Fraction(-x,s*d) for x,s,d in zip(a,scale,powers)],
            [Fraction(x,s*n) for x,s in zip(l,scale)])


def main():
    M = 200
    scale,table = tables(M)
    products = [[exact(scale[j],scale[i]*scale[j-i]) for i in range(j+1)]
                for j in range(M+1)]
    b,lim = extract(M+1,table[M],scale,products)
    need(b[1:4]==[Fraction(1,2),Fraction(1,4),Fraction(1,12)])
    for n in list(range(2,25))+[30,36,40]:
        p,log = extract(n,table[n-1],scale,products)
        need(p[:n]==b[:n] and log[:n]==lim[:n])
        need(b[n]-p[n]==Fraction(1,(1<<n)*n))
        need(log[n]-lim[n]==Fraction(1,1<<n))
        need(min(p[1:])>0 and all(x>y for x,y in zip(log[n:],lim[n:])))
        signs = [(x>y)-(x<y) for x,y in zip(p[n:],b[n:])]
        jumps = [m for m in range(n+1,M+1) if signs[m-n]!=signs[m-n-1]]
        if n==2:
            need(signs[3:6]==[1,-1,1] and jumps==[5,6,7])
            need([p[m]-b[m] for m in (5,6,7)]==
                 [Fraction(5,768), -Fraction(35,9216), Fraction(35,6144)])
        elif n==3:
            need(signs[2:5]==[0,-1,1] and jumps==[5,6,7])
        else:
            need(len(jumps)==1 and signs[0]==-1 and signs[-1]==1)
        print(n, jumps)
    print("Checked coefficients through",M)


if __name__=="__main__":
    main()
