"""Third check of #699. Python 3.9+, run with python3 -I -B third.py.
No repository imports. The only external mathematical dependency for the
primality tests is Sorenson and Webster, Math. Comp. 86 (2017).
"""
from math import gcd, isqrt, comb, prod
from hashlib import sha256
from time import monotonic

X = 10**22
H_MAX = 55
PS = [p for p in range(2,601) if all(p%d for d in range(2,isqrt(p)+1))]
t0 = monotonic()

def need(ok, why):
    if not ok:
        raise ArithmeticError(why)

def lower_neighbor(aH,s,N):
    """Largest r <= (aH/s)^(1/3) with denominator at most N.
    Farey walk using exact integer comparisons. Binary search along
    each maximal run of updates to one of the two neighbors.
    """
    def below(x,y):
        return s*x**3 <= aH*y**3
    b,d = 1,1
    l,u = 0,1
    while below(u,1):
        l,u = u,u*2
    while u-l > 1:
        m=(u+l)//2
        if below(m,1):
            l=m
        else:
            u=m
    while b+d <= N:
        if below(l+u,b+d):
            lo,hi = 1,2
            bound=(N-b)//d
            while hi<=bound and below(l+hi*u,b+hi*d):
                lo,hi=hi,2*hi
            hi=min(hi,bound+1)
            while hi-lo>1:
                m=(lo+hi)//2
                if below(l+m*u,b+m*d):
                    lo=m
                else:
                    hi=m
            l+=lo*u
            b+=lo*d
        else:
            lo,hi = 1,2
            bound=(N-d)//b
            while hi<=bound and not below(u+hi*l,d+hi*b):
                lo,hi=hi,2*hi
            hi=min(hi,bound+1)
            while hi-lo>1:
                m=(lo+hi)//2
                if below(u+m*l,d+m*b):
                    hi=m
                else:
                    lo=m
            u+=lo*l
            d+=lo*b
    need(u*b-l*d==1 and b+d>N and max(b,d)<=N and below(l,b) and not below(u,d), 'Farey certificate')
    return l,b

def rows():
    data=[]
    tries=hits=outside=0
    for h in range(2,X.bit_length()):
        for g in [3,1]:
            H=g<<(h-1)
            V=1
            while V**3<27*H and (2*H*V<=X or h<=H_MAX):
                if V<64 or V**4<=27*H:
                    for v in range(V,2*V):
                        n=2*H*v
                        if n<=28 or v%2==0 or gcd(3,g*v)!=g or v**3>=27*H:
                            continue
                        if h<=H_MAX:
                            need(n<=X,'unchecked direct row')
                        if n<=X:
                            data.append(n)
                else:
                    s=1
                    while s*V**3<27*H:
                        a=1
                        while a*a*s*V**3<27*H:
                            tries+=1
                            if h<=H_MAX and 2*H*(2*V-1)>X:
                                outside+=1
                            B,v=lower_neighbor(a*H,s,2*V-1)
                            if V<=v and 3*B>a*v*v:
                                n=2*H*v
                                if (n-2)%(2*B)==0 and s*B**3+3*B==a*v*v*(H*v-1):
                                    hits+=1
                                    if h<=H_MAX:
                                        need(n<=X,'valuation exception')
                                    if n<=X and v%2 and gcd(3,v*g)==g:
                                        data.append(n)
                            a+=1
                        s+=1
                V*=2
    print('Farey trials',tries,'including trials in h<=55 shells reaching above X',outside,'raw hits',hits,flush=True)
    data.sort()
    need(all(data[i]<data[i+1] for i in range(len(data)-1)), 'repeated row')
    return data

def probable(n):
    need(600<n<318665857834031151167461,'trial range')
    d=n-1
    while d%2==0:
        d//=2
    for p in PS[:12]:
        t=pow(p,d,n)
        k=d
        while k<n-1 and t!=1 and t!=n-1:
            t=t*t%n
            k*=2
        if not ((k==d and t==1) or (k<n-1 and t==n-1)):
            return False
    return True

def divisor(n):
    for c in (11,23,31,41,53,67,89,97):
        y=5
        for phase in range(21):
            fixed=y
            length=1<<phase
            block=min(length,64)
            for start in range(0,length,block):
                q=1
                for _ in range(block):
                    y=(y*y+c)%n
                    q=q*(fixed-y)%n
                d=gcd(q,n)
                if 1<d<n:
                    return d
                if d==n:
                    break
            if d==n:
                break
    raise ArithmeticError(('split',n))

def factors(m):
    fs=[]
    for p in PS:
        if p*p>m:
            break
        while m%p==0:
            fs.append(p)
            m//=p
    work=[m] if m>1 else []
    while work:
        x=work.pop()
        if x<=600 or probable(x):
            need(x>600 or x in PS,'bad terminal')
            fs.append(x)
        else:
            d=divisor(x)
            need(x%d==0,'bad split')
            work.extend([d,x//d])
    return sorted(fs)

def main():
    small=0
    for n in range(8,29):
        for j in range(4,1+n//2):
            small+=1
            need(any(comb(n,3)%p==0==comb(n,j)%p for p in PS[1:]),'small exception')
    need(not probable(3825123056546413051),'pseudoprime')
    # Exact synthetic successes irrespective of whether H is a power of two.
    for v in (65,127,129,255,257,513,65537,2**53+1):
        B=v*v+1
        s=(-3*B-v*v)*pow(B**3,-1,v**3)%v**3+v**3
        H=(s*B**3+3*B+v*v)//v**3
        need((B,v)==lower_neighbor(H,s,(1<<v.bit_length())-1),'positive control')
    ns=rows()
    print('small pairs',small,'rows',len(ns),'elapsed',round(monotonic()-t0,2),flush=True)
    hashes=[sha256() for _ in range(64)]
    ctr=after=0
    for ix,n in enumerate(ns):
        u=n
        while u%2==0:
            u//=2
        v=u//gcd(3,u)
        D=(n-1)//(3 if n%3==1 else 1)
        M=n//2-1
        fs=factors(D)
        need(prod(fs)==D,'wrong product')
        hashes[ix%64].update((' '.join(map(str,[n]+fs))+'\n').encode('ascii'))
        blocks={}
        for p in fs:
            blocks[p]=blocks.get(p,1)*p
        units=[1]
        for z in blocks.values():
            units += [z*x for x in units]
        for L in units:
            R=D//L
            j=L*pow(L,-1,R)
            while j<=n//2:
                if j>=4:
                    ctr+=1
                    if j%v==0:
                        after+=1
                        m=j-1
                        need(m*(m*m-1)%M!=0,('survivor',n,j))
                j+=D
        if (ix+1)%50000==0:
            print(ix+1,'elapsed',round(monotonic()-t0,2),flush=True)
    print('CRT columns',ctr,'after v',after,'unresolved 0')
    print('digest',sha256(b''.join(x.digest() for x in hashes)).hexdigest())
    print('elapsed seconds',round(monotonic()-t0,2))

if __name__=='__main__':
    main()
