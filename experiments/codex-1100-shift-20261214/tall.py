"""Integer proof of the prime-size inequalities in tall.md. Python 3.9+."""
from fractions import Fraction as Q

N = 512
S = 100*N*N*30000


def check(ok):
    if not ok:
        raise ArithmeticError("size bound failed")


def params(j):
    # Common denominator S. The three quadratic laws are exact.
    check(S % (100*N*N) == 0)
    def law(a,b,c):
        return (a*N*N+b*j*N+c*j*j)*(S//(100*N*N))
    return law(100,282,292),law(29,-18,23),law(89,-79,28)


def cost(A,b,z):
    """Upper bound for S*(log(1+exp(-x))+b*x) with x=A*z in real units."""
    x = A*z//S
    w = S
    for i in range(20,0,-1):
        w = S + x*w//(i*S)  # lower bound for S exp(x)
    # log(1+exp(-x)) = 2 atanh(1/(2 exp(x)+1)).
    y = S*S//(2*w+S)+1
    check(0 < 3*y < S)
    yy = y*y//S+1
    total = 0
    for i in range(11,-1,-1):
        total = S//(2*i+1)+1+total*yy//S+1
    # Taylor tail past y^23 is < 1/S.
    return 2*y*total//S + 2 + b*A*z//(S*S)+1


def nlog(b):
    """Lower bound for -S log(b/S) by a positive series."""
    check(0 < b < S)
    y = S*(S-b)//(S+b)
    t = 0
    for i in range(39,-1,-1):
        t = S//(2*i+1)+t*y*y//(S*S)
    return 2*y*t//S


def entropy(b):
    r = S-2*b
    return ((S-r)*nlog(b)+r*nlog(r))//S


def verify(target=1622,alter=False):
    check(2*S*9 < 8*25*3**25)
    rows = []
    G = W = 0
    prev = S
    for j in range(1,N+1):
        A,b,z = params(j)
        check(A>prev and 0<2*b<S and z>0)
        prev = A
        left = S*S - (S**3+A-1)//A
        for a,d,c in rows:
            left -= c*cost(a,d,z)
        diag = cost(A,b,z)
        c = (left-1)//diag
        if alter and j==1:
            c += 1
        check(0<c and c*diag<left)
        rows.append((A,b,c))
        G += c*entropy(b)
        W += c*A
    check(G>S*S and W>0 and (G-S*S)*10000 > target*W)
    return G,W


def one():
    # Positive lower and upper enclosures for g and phi at .2368.
    b = Q(2368,10000)
    def series(t):
        y = (1-t)/(1+t)
        a = 2*sum(y**i/i for i in range(1,61,2))
        return a, a+2*y**61/(61*(1-y*y))
    g = 2*b*series(b)[0]+(1-2*b)*series(1-2*b)[0]
    h = b*series(b)[1]+(1-b)*series(1-b)[1]
    z = Q(7296,100000)
    check(g>h+z and (g-h-z)**2>4*h*z)


if __name__=='__main__':
    one()
    G,W = verify()
    print(N, "groups, lower G and exact W in units of 1/S^2", G,W)
    print("Coefficient exceeds", (G-S*S)*10**8//W, "hundred-millionths")
    for test in ({"target":1623},{"alter":True}):
        try:
            verify(**test)
        except ArithmeticError:
            continue
        raise ArithmeticError("control accepted")
    print("PASS one group, 512 groups and two negative controls")
