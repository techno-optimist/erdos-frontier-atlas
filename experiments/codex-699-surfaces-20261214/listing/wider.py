"""Exact modular minors and integer vertex bounds for the large multiplier range."""
from fractions import Fraction
from math import comb

PRIME = 65537
SCALE = 3000000  # Integers encode exponents with this common denominator.
X0, U0, P = 19999*30, 11330*30, 19998*30
FIRST = (17, 6)
SECOND = (20, 10)


def check(flag, message):
    if not flag:
        raise ArithmeticError(message)


def prefixes(m, cap, reverse):
    """Each column pivot certifies a nonsingular minor for the current prefix."""
    rows = sorted((P*j+(SCALE+X0)*k, j, k)
                  for k in range(cap+1) for j in range(3*m+cap-k+1))
    rows = [(j,k) for _,j,k in rows[:(m+1)*(cap+1)+16]]
    order = range(m,-1,-1) if reverse else range(m+1)
    used = []
    pivots = {}
    for i in range(cap+1):
        for h in order:
            v = [comb(i,k)*comb(3*h+i-k,j) % PRIME if i>=k else 0
                 for j,k in rows]
            for z in range(len(v)):
                x = v[z]
                if x==0:
                    continue
                if z in pivots:
                    v[z:] = [(a-x*b) % PRIME for a,b in zip(v[z:],pivots[z])]
                else:
                    inv = pow(x,-1,PRIME)
                    pivots[z] = [(a*inv) % PRIME for a in v[z:]]
                    used.append(rows[z])
                    break
            else:
                raise ArithmeticError("deficient column rank")
            yield (m,i,h), tuple(used)


def minors(degrees, reverse=False):
    D,I = degrees
    return {key:minor for m in range(D+1)
            for key,minor in prefixes(m,I,reverse)}


def corners():
    L = SCALE-3*X0-U0-P
    check(L>0 and L%30==0, "inexact endpoints")
    base = {"O": (X0,U0,0), "X": (X0+2*L//5,U0-L//5,0),
            "G": (X0,U0,L//3)}
    top = (X0,U0+L,0)
    mid = {"M"+name: tuple((a+b)//2 for a,b in zip(v,top))
           for name,v in base.items()}
    return base,mid,{"U":top}


def exponents(point):
    x,u,g = point
    alpha = SCALE-x-u-g
    sigma = SCALE-3*x-2*u-3*g
    beta = sigma+u
    chi = SCALE+x-g
    return u,alpha,sigma,beta,chi


def column_sum(D,I,alpha,beta):
    """Twice the sum of the column exponents."""
    return (D+1)*(I+1)*(D*beta+I*alpha)


def upper(point,degrees):
    _,alpha,_,beta,chi = exponents(point)
    D,I = degrees
    costs = sorted(P*j+chi*k for k in range(I+1)
                   for j in range(3*D+I-k+1))
    return column_sum(D,I,alpha,beta)-2*sum(costs[:(D+1)*(I+1)])


def projected(point, full, selected, degrees=SECOND, truncate=True):
    u,alpha,sigma,beta,chi = exponents(point)
    D,I = degrees
    vol = upper(point,degrees)
    for m in range(FIRST[0]+1):
        for J in range(1,FIRST[1]+1):
            d,i = D-m,I-J
            n = (d+1)*(i+1)
            lm = column_sum(d,i,alpha,beta)
            lm -= 2*sum(P*j+chi*k for j,k in full[d,i,d])
            for h in range(m+1):
                rows = selected[m,J,h] if truncate else full[m,J,m]
                W = max(P*j+chi*k for j,k in rows)
                lf = J*alpha+(m-h)*u+h*sigma-W
                yield vol-lm-2*n*lf,m,J,h


def biggest(point, *args, **kwargs):
    data = list(projected(point,*args,**kwargs))
    check(len(data)==1026, "wrong number of factors")
    return max(data)


def display(x):
    return Fraction(x,2*SCALE)


def main():
    check(all(PRIME%n for n in range(2,257)), "composite modulus")
    check(P<X0 and X0*6<SCALE+X0, "cutoffs")
    full = minors(SECOND)
    rev = minors(FIRST, True)
    check((len(full),len(rev))==(2541,1197), "minor counts")
    print("Prefix minors",len(full),len(rev))
    base,mid,top = corners()
    for name,v in {**base,**top}.items():
        b = upper(v,FIRST)
        print("First",name,display(b))
        check(b<0, "first volume")
    for side,points,which in (("ascending",{**base,**mid},full),
                              ("descending",{**mid,**top},rev)):
        for name,v in points.items():
            val,m,J,h = biggest(v,full,which)
            print(side,name,display(val),(m,J,h))
            check(val<0, "second volume")
    for label,(val,*_) in [
            ("same degrees", biggest(base["O"],full,full,FIRST)),
            ("ascending at U", biggest(top["U"],full,full)),
            ("unrestricted factor", biggest(base["O"],full,full,truncate=False))]:
        check(val>0, "unexpected negative control: "+label)
        print("Rejected",label,display(val))


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mean", action="store_true", help="use the parameters from mean.md")
    if ap.parse_args().mean:
        X0, U0, P = 19900*30, 12000*30, 19898*30
    main()
