"""Finite spot checks by direct sums at dyadic points. No quadrature.
This is a diagnostic. The interval certificates are needed for full coverage.
"""
from pathlib import Path
import runpy
import cmath
from math import pi


def mult(a,b):
    u,v=a
    x,y=b
    return u*x-v*y,u*y+v*x


def trial(t):
    if t<32:
        return 95,192
    return (160,288) if t<64 else (280,448)


def moments(t,q,z):
    # Evaluate multipliers on the z series in fixed-point,
    # with falling eigenvalues encoded by m_j=(z d/dz)^j E_q.
    N,p=trial(t)
    S=1<<p
    X,Y=int(z.real*S),int(z.imag*S)
    a,b=S,0
    R=[S]+[0]*6
    I=[0]*7
    qx,qy=int(q.real*S),int(q.imag*S)
    # use exact t instead of the rounded q
    g,h=t.as_integer_ratio()
    qx=(g*g-h*h)*S//(g*g+h*h)
    qy=-2*g*h*S//(g*g+h*h)
    for k in range(1,N+1):
        a,b=(a*X-b*Y)//(k*S),(a*Y+b*X)//(k*S)
        j=1
        for d in range(7):
            R[d]+=a*j
            I[d]+=b*j
            j*=k
        X,Y=(X*qx-Y*qy)//S,(X*qy+Y*qx)//S
    return [complex(x/S,y/S) for x,y in zip(R,I)]


def advance(t,q,z):
    for _ in range(12):
        M=moments(t,q,z)
        err=M[0]/M[1]
        if abs(err)<2e-14:
            break
        z*=1-err
    else:
        raise ValueError((t,q,z,err))
    def b(j):
        return (M[j+2]-M[j+1])/2
    def bb(j):
        return (b(j+2)-b(j+1))/2
    x=-b(0)/M[1]
    y=-(bb(0)+2*x*b(1)+x*x*M[2])/M[1]
    zz=-((bb(2)-bb(1))/2+3*x*bb(1)+3*x*x*b(2)+x**3*M[3]+3*y*(b(1)+x*M[2]))/M[1]
    return z,x,y,zz


def main():
    src=runpy.run_path(str(Path(__file__).resolve().parent.parent/'ratio'/'exterior.py'))
    def corr(L,q):
        return sum(c*(q**j).real for j,c in enumerate(src[L],1))/100
    z1,z2=-pi/4,3*pi/4
    M={}
    seq=[j/128 for j in range(128)]+[j/16 for j in range(16,512)]+[j/2 for j in range(64,257)]
    for t in seq:
        q=(t-1j)/(t+1j)
        z1,x,y,w=advance(t,q,z1)
        z2,r,s,d=advance(t,q,z2)
        if not 0<abs(z1)<abs(z2) or (q*z2).real>=0:
            raise ArithmeticError("unexpected root orientation")
        F2=(z1/z2)*(y-s+(x-r)**2)
        eta3=(-2/(q*z2))*(-(1+r)**3+3*(1+r)*s-d)
        first3=(-1/z1)*(-x**3+3*x*y-w)
        mix=eta3-10*first3/9
        v=corr('COS',q)-F2.real
        m=corr('RECIP',q)+mix.real
        if min(v,m)<=0:
            raise ArithmeticError((t,v,m))
        M["F"]=min(M.get("F",(float("inf"),)),(v,t))
        M["mix"]=min(M.get("mix",(float("inf"),)),(m,t))
        h=(-cmath.phase(q))**(1/3)
        if h<=13/32:
            if not -h**4*F2.real>9/128 or not h**4*mix.real>.75:
                raise ArithmeticError((t,F2,eta3,h))
            M["direct4F"]=min(M.get("direct4F",(float("inf"),)),(-h**4*F2.real,t))
            M["direct4mix"]=min(M.get("direct4mix",(float("inf"),)),(h**4*mix.real,t))
            M["direct4eta2"]=min(M.get("direct4eta2",(float("inf"),)),(h**4*eta3.real,t))
    print("Analytic derivative at",len(seq),"dyadic t. Diagnostic minima (value,t)")
    for k in M:
        print(k,M[k])


if __name__=="__main__":
    main()
