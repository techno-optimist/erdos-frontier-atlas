"""Independent rational enclosure of tall.md costs for the actual c vector."""
from pathlib import Path
import runpy

R = 10**31
def require(test):
    if not test:
        raise ArithmeticError("incorrect")

def upper(a,b,z):
    # Recurrence from below for e^x. For x>0 the remainder always has good sign.
    x=a*z//R
    w=term=R
    for n in range(1,37):
        term=term*x//(n*R)
        w+=term
    # Round exp(-x) upward before taking the log by positive terms.
    t=R*R//w+1
    require(0<t<R)
    # Use log(1+t)=2 atanh(t/(2+t)).
    y=R*t//(2*R+t)+1
    require(0<3*y<R)
    v,term=0,y
    for n in range(1,64,2):
        v+=2*term//n+1
        term=term*y*y//(R*R)+1
    v+=term # tail bound 2/65*(1-y²)^-1 < 1
    return v + (a*b*z)//(R*R)+1

def lowlog(t):
    y=R*(R-t)//(R+t)
    require(0<y<R)
    v,term=0,y
    for n in range(1,161,2):
        v+=2*term//n
        term=term*y*y//(R*R)
    return v

def checks():
    p=runpy.run_path(str(Path(__file__).with_name('tall.py')))
    S,N=p['S'],p['N']
    require(N==512 and S==100*N*N*30000)
    A=[];b=[];c=[]
    worst=None
    G=W=0
    for j in range(1,N+1):
        a1,b1,z1=p['params'](j)
        require(a1==30000*(100*N*N+282*N*j+292*j*j))
        require(b1==30000*(29*N*N-18*N*j+23*j*j))
        require(z1==30000*(89*N*N-79*N*j+28*j*j))
        budget=(S*S*a1-S**3)//a1
        for i in range(j-1):
            budget-=c[i]*p['cost'](A[i],b[i],z1)
        c.append((budget-1)//p['cost'](a1,b1,z1))
        require(c[-1]>0)
        A.append(a1);b.append(b1)
        # Inputs lie on the chosen mesh.
        require(all((t*R)%S==0 for t in [a1,b1,z1]))
        gap=((a1-S)*R*S)//a1
        for i in range(j):
            u=upper(A[i]*R//S,b[i]*R//S,z1*R//S)
            require(u*S <= p['cost'](A[i],b[i],z1)*R)
            gap-=c[i]*u
        require(gap>0)
        worst=gap if worst is None else min(gap,worst)
        entropy=2*b1*lowlog(b1*R//S)+(S-2*b1)*lowlog((S-2*b1)*R//S)
        require(entropy>=p['entropy'](b1)*R)
        G+=entropy*c[-1]
        W+=c[-1]*a1*R
    print('slack',worst/(R*S),'G',G/(R*S*S),'W',W/(R*S*S),'ratio',(G-R*S*S)/W)
    require(worst*10**15>490*R*S)
    require((G-R*S*S)*10**4>1622*W)
if __name__=='__main__':
    checks()
