"""Extrema of the Airy coefficient profile. Exact intervals."""
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import sys
source=next(d for d in Path(__file__).resolve().parents if (d/"crossing.py").is_file())
sys.path.insert(0,str(source))
import crossing as c

S, UNIT = c.S,c.UNIT
beta=c.beta()
words=c.words(c.gaps())
mul,scale,plus,minus,inv,integer=c.mul,c.scale,c.plus,c.minus,c.inv,c.integer

def interval(x):
    a,b=x
    return (a*S).__floor__(),(b*S).__ceil__()

def rt(x):
    return c.cube(int(x[0]*S**3)),c.cube(int(x[1]*S**3))+1

z=F(c.CENTERS[0],10**12)
e=F(1,10**10)
d1=mul(rt((F(1,2),F(1,2))),interval((z-e,z+e)))
C=scale(mul(d1,inv(interval(c.gamma(1)))),10,9)
y=rt((F(3),F(3)))
Ai0=inv(mul(mul(y,y),interval(c.gamma(2))))

def pair(lo,hi):
    if lo>=32*S:
        return [(0,0)]*3
    end=min(hi,32*S)
    al,Al,Bl=c.endpoint(lo,beta)
    ah,Ah,Bh=c.endpoint(end,beta)
    a=al[0],ah[1]
    A=mul(mul(a,a),(Ah[0],Al[1]))
    B=mul(a,(Bh[0],Bl[1]))
    def poly(row):
        y=integer(0)
        for j in row:y=plus(mul(y,(lo,end)),integer(j))
        return y
    def part(left,right):
        lo,hi=plus(mul(poly(left),A),mul(poly(right),B))
        return (lo,hi)
    rows=[part([16,-14],[16,-10]),part([128,-352,140],[128,-320,80]),
          part([1024,-5888,7568,-1820],[1024,-5632,6320,-880])]
    if hi>end:
        return [(min(0,x),max(0,y)) for x,y in rows]
    return rows

def profile(l,r,selected=words):
    widths=[10**10,10**8,10**5]
    sums=[(-S//d,S//d) for d in widths]
    for gl,gh,h in selected:
        low=S*gl**3*r.denominator**2//(UNIT**3*9*r.numerator**2)
        high=1+S*gh**3*l.denominator**2//(UNIT**3*9*l.numerator**2)
        v=pair(low,high)
        sums=[plus(u,scale(x,h.numerator,h.denominator)) for u,x in zip(sums,v)]
    f,g,h=[mul(Ai0,x) for x in sums]
    main=mul(C,rt((1/r**2,1/l**2)))
    value=minus(main,scale(f,1,3))
    slope=minus(minus(scale(main,-2,3),scale(f,2,3)),scale(g,1,9))
    curve=minus(minus(minus(scale(main,10,9),scale(f,2,3)),scale(g,4,9)),scale(h,1,27))
    return value,slope,curve

def tails():
    def lower_exp(x):return sum(F(x)**k/factorial(k) for k in range(151))
    # Word remainder after dividing by Ai(0), b>=32 and t<=3/2.
    for m,B,n in ((1,40,10**10),(2,500,10**8),(3,5000,10**5)):
        c.need(B*32**m*6*n<lower_exp(F(128,3)-9))
    c.need(24*sum(F(factorial(5)*40**i,factorial(i)) for i in range(6))*10**8<2*lower_exp(40))
    c.need(255*127**4*10**8<lower_exp(F(127,2)))
    c.need(255*41**4<lower_exp(F(41,2)))

def check():
    tails()
    c.check_truncation()
    c.need(C[0]>3*S//4 and Ai0[1]<S and Ai0[0]>3*S//10)
    L,R=F(45,100),F(55,100)
    c.need(len(words)==47)
    cells=[0,0]
    def visit(l,r,inside,j=0):
        value,slope,curve=profile(l,r)
        if (curve[0]>0 if inside else value[0]>915*S//1000):
            cells[inside]+=1
            return
        c.need(j<25)
        t=(l+r)/2
        visit(l,t,inside,j+1)
        visit(t,r,inside,j+1)
    visit(F(1,4),L,0)
    visit(L,R,1)
    visit(R,F(3,2),0)
    print('outer and convex cells',cells,flush=True)
    a,b=F("0.49203794"),F("0.49203795")
    value,slope,_=profile(a,a)
    c.need(slope[1]<0<profile(b,b)[1][0])
    # A tangent at a bounds the value below on [a,b].
    c.need(F(value[0],S)+F(slope[0],S)*(b-a)/a>F("0.91162498"))
    c.need(value[1]<F("0.91162499")*S)
    print("minimum in (0.91162498,0.91162499), argument in (0.49203794,0.49203795)")
    count=[0,0,0]
    def cross(l,r,mode,j=0):
        f,g,h=profile(l,r)
        y=plus(f,scale(g,3,2))
        z=plus(plus(scale(f,-2),scale(g,-1,2)),scale(h,3,2))
        if (mode==0 and y[1]<0 or mode==1 and z[0]>0 or mode==2 and y[0]>0):
            count[mode]+=1
            return
        c.need(j<30)
        t=(l+r)/2
        cross(l,t,mode,j+1)
        cross(t,r,mode,j+1)
    a,b=F("0.438563"),F("0.438564")
    cross(F(1,4),a,0)
    cross(a,b,1)
    cross(b,F(3,2),2)
    print("adjacent crossing in",a,b,"cells",count)

    # Omitting higher gaps reverses both delicate slope tests.
    c.need(profile(F("0.49203794"),F("0.49203794"),words[:1])[1][0]>0)
    f,g,_=profile(a,a,words[:1])
    c.need(plus(f,scale(g,3,2))[0]>0)
    print("first-gap-only control rejected at both test points")

if __name__=="__main__":
    check()
