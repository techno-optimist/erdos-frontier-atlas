"""Check the bound on the ratio of square-root increments in acute.md."""
from fractions import Fraction as Q
from math import isqrt


def root(x):
    return Q(isqrt((x*2**60)//1), 2**30)


def up(x):
    return root(x)+Q(1,2**30)


def boxes():
    total = depth = 0
    pending = [(Q(0),Q(1), Q(0),Q(1), Q(0),Q(1), 0)]
    while pending:
        l,h,m,t,n,u,k = pending.pop()
        U = min(u,up((1-l*l)/(1-l*l*t*t)))
        L = max(n,root((1-h*h)/(1-h*h*m*m)))
        if L > U:
            continue
        b = root(1-h*h*t*t)
        B = up(1-l*l*m*m)
        W = up(1+B*B*U*h*(1-m*L)*h*t/(1+l))
        K = min(Q(1),U+h*(1-m*L)*h*t)
        val = t*up(1-m*L)*(up(U)+up(K))/root(1+l)
        val *= (1+W)/(1+root(l))/(1+root(1-U*U/(1+l)))
        val *= (up(h)/(1+b)+1/(1+root(1-h*t*t)))
        val /= (1/(1+up(1-l))+1/(W+B*up(U*K/(1+l))))
        if val <= (Q(4,5) if h<=Q(1,2) else Q(9,16)):
            total += 1
            depth = max(depth,k)
            continue
        if k>45:
            raise ArithmeticError((l,h,m,t,n,u,k,val))
        if h-l>=t-m and h-l>=U-L:
            x=(h+l)/2
            pending.extend(((l,x,m,t,n,u,k+1),(x,h,m,t,n,u,k+1)))
        elif t-m >= U-L:
            x=(t+m)/2
            pending.extend(((l,h,m,x,n,u,k+1),(l,h,x,t,n,u,k+1)))
        else:
            x=(u+n)/2
            pending.extend(((l,h,m,t,n,x,k+1),(l,h,m,t,x,u,k+1)))
    print("Certified",total,"boxes. Maximum depth",depth)


if __name__ == '__main__':
    boxes()
