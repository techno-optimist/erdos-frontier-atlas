"""Triangular formal Lagrange inversion, no use of the inverse certificate code."""
from math import factorial, comb


def need(test):
    if not test:
        raise ArithmeticError("independent check failed")


def signs(N=255):
    # F(q,t) = sum_{k>=2}(-1)^k q^(k choose 2) t^(k-1) / k!
    # Equation B = F(q,(1-B)^(-1)). Lagrange inversion in an auxiliary variable multiplying F.
    # prev[n][w] = (n! 2^n) [q^n t^w] F^(r-1).
    terms=[(comb(k,2),k-1,(-1)**k*factorial(k)) for k in range(2,N+2) if comb(k,2)<=N]
    step=[[(b,w,(factorial(n+b)<<b)//(factorial(n)*f))
        for b,w,f in terms if n+b<=N] for n in range(N+1)]
    for n,entries in enumerate(step):
        for (b,w,f),(bb,ww,scale) in zip(terms,entries):
            need(scale*factorial(n)*f == (factorial(n+b)<<b))
    prev=[{0:1}]+[{} for i in range(N)]
    out=[0]*(N+1)
    for r in range(1,N+1):
        cur=[{} for i in range(N+1)]
        choose=[0]+[comb(w+r-2,r-1) for w in range(1,N+1)]
        for n in range(r-1,N):
            for b,k,mul in step[n]:
                nxt=cur[n+b]
                for w,co in prev[n].items():
                    nxt[w+k]=nxt.get(w+k,0)+co*mul
        for n in range(r,N+1):
            t=sum(c*choose[w] for w,c in cur[n].items())
            # scale by an extra n! to make division by r automatically exact
            out[n]+=(factorial(n)//r)*t
        prev=cur
        if r%50==0: print('power',r,flush=True)
    for n in range(1,N+1):
        need(out[n]>0)
        if n in (1,2,3,10,50,100,200,255): print(n,out[n]/(factorial(n)**2<<n), flush=True)
    print('Passed at all degrees through',N)


if __name__ == '__main__':
    signs()
