"""Independent check of T_n via partitions of [n], rounded Schur without constant normalization."""
from math import factorial, comb


def need(test):
    if not test:
        raise ArithmeticError("independent check failed")


def check(N=79):
    # Each coefficient of n! [z^n](E_q-1)^k/k! counts set partitions and is <= n^n.
    # Four spare bytes keep every limb nonnegative and disjoint.
    width=(N**N).bit_length()//8+4
    stride=8*width
    cn=[[0]*(comb(n,2)+1) for n in range(N+1)]
    row=[1]+[0]*N
    for k in range(1,N+1):
        # group by the size of the block of element 1
        row=[0]*k+[sum(comb(n-1,r-1)*row[n-r] << (stride*comb(r,2)) for r in range(1,n-k+2)) for n in range(k,N+1)]
        factor=(-1)**(k-1)*factorial(k-1)
        for n in range(k,N+1):
            data=row[n].to_bytes(width*(1+comb(n-k+1,2)), 'little')
            for t in range(0,len(data),width):
                cn[n][t//width]+=factor*int.from_bytes(data[t:t+width],'little')
    for n in range(2,N+1):
        T=cn[n]
        for step in range(n-1):
            carry=0
            for j in range(len(T)-1,-1,-1):
                carry+=T[j]
                T[j]=carry
            need(not T[0])
            T=T[1:]
        need(T[0]==factorial(n-1) and T[-1]==1 and min(T)>=0 and sum(T)==n**(n-2))
        # First and second moments, avoiding the quoted telescoping derivation.
        mu=sum(j*t for j,t in enumerate(T))
        var=sum(j*j*t for j,t in enumerate(T))*sum(T)-mu**2
        M=n**n
        Q=sum(factorial(n)//factorial(n-p)*n**(n-p) for p in range(1,n+1))
        need(2*n*mu==Q-2*M+M//n)
        need(36*var*n**4==15*M*M*n**3-(3*Q+M)**2*n**2+M**2*n**2-3*M**2*(n-1))
        bits=3*n+64
        a=[(t<<bits)+(T[0]>>1) for t in T]
        a=[t//T[0] for t in a]
        history=[]
        while len(a)>1:
            u,v=a[0],a[-1]
            need(u>abs(v))
            # B = A - (v/u) A^*, round each coefficient to nearest integer
            history.append((u,abs(v),len(a)//2))
            if v:
                b=u>>1
                a=[x-(v*y+b)//u for x,y in zip(a[:-1],a[:0:-1])]
            else:
                a.pop()
        L=a[0]
        for u,v,cost in reversed(history):
            # Circle lower bound L for rounded B implies (L-cost)/(1+|v/u|) for A.
            L=(L-cost)*u//(u+v)
            need(L>0)
        need(L>(len(T)+1)//2)
        if n in (2,20,40,60,79): print(n,'degree',len(T)-1,'lower bound',L,'at scale 2^'+str(bits),flush=True)
    print('All 78 orders and exact moments passed.')


if __name__ == '__main__':
    check()
