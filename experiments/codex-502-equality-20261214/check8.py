"""Check identities for the 45-point two-distance set of Lisoněk."""
from fractions import Fraction as F
from itertools import combinations, product

n=8
N=45
d=9
idx=range(d)
gamma=3
q=2
u=F(2*q,n+2)
# The points lie in the zero-sum hyperplane in R^9.
X=[[F(int(i in pair))-F(2,9) for i in idx] for pair in combinations(idx,2)]
X += [[F(1,9)-int(i==j) for i in idx] for j in idx]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def check(test):
    if not test:
        raise ValueError('an identity failed')
P=[[int(i==j)-F(1,9) for j in idx] for i in idx]
G=[[dot(x,y) for y in X] for x in X]
h=[G[i][i] for i in range(N)]
check({h[i]+h[j]-2*G[i][j] for i,j in combinations(range(N),2)}=={2,4})
s=sum(h)/N
c=gamma-2*s
h=[a-s for a in h]
H=dot(h,h)
check(s==F(64,45) and c==F(7,45) and H==n*u)
check(all(sum(col)==dot(col,h)==0 for col in zip(*X)))
a=F(8)
for i,j in product(idx,repeat=2):
    b=[x[i]*x[j] for x in X]
    check(sum(b)==a*P[i][j] and dot(b,h)==u*P[i][j])
    check(dot(b,[t*t for t in h])==((q+u)**2/a-q*c)*P[i][j])
check((q+u)**2/a+(n+4)*u*a/N==2*u*(gamma-s)+q*c)
L={}
for i,j,k in product(idx,repeat=3):
    b=[x[i]*x[j]*x[k] for x in X]
    L[i,j,k]=sum(b)/a
    check(dot(b,h)==(q+u)*L[i,j,k])
for i,j in product(idx,repeat=2):
    check(sum(L[i,k,l]*L[j,k,l] for k,l in product(idx,repeat=2))==((q+2*u)/a-c)*P[i][j])
for x,t in zip(X,h):
    for i in idx:
        check(sum(L[i,j,k]*x[j]*x[k] for j,k in product(idx,repeat=2))==(t+(q+u)/a-c)*x[i])
check(2*s*s*F(n+1,2*n)-gamma*s+q-u/N==0)
check(gamma*gamma*(n+8)==(n+4)**2)
# Two-layer calculation.
v=n+1
r1,r2=F(14,9),F(8,9)
h0=r1+r2-gamma
delta=r1-r2
B=v*h0+gamma
check(B==-2)
check(B**2==(v+3)*(v-gamma*gamma)+4)
check(delta**2==F(4*(v+1-gamma*gamma),v))
m1,m2=36,9
tau1,tau2=m1*r1/n,m2*r2/n
check((tau1,tau2)==(7,1))
D=(q+(h0+delta)*tau1)*(q+(h0-delta)*tau2)-h0*h0*tau1*tau2
check(4*D/q==v+3-2*gamma*gamma-gamma*B==0)
print("Verified 45 points in dimension 8, covariance 8 I, h norm squared",H)
print("Two concentric spheres",r1,r2,"layer moments",tau1,tau2,"determinant",D)
