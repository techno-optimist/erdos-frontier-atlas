"""Check the explicit lower patterns from nonspherical.md and fourth.md.
All heights are encoded by an integral rank-one matrix plus bb^T/h.
"""
from itertools import combinations
from fractions import Fraction as F
from math import ceil


def check(q):
    if not q:
        raise ArithmeticError("pattern check failed")


def data(m,rows):
    # Signs w, bits e, and marked supports. In these examples
    # w and b are independent, and the 3-column matrix has rank 3.
    b = []
    forbidden = set()
    for w,e,S in rows:
        check(e in (0,1) and w*w==m-len(S)-2*e)
        b.append(m-(-1)**e*len(S))
        forbidden.update(combinations(sorted(S),2))
    for (w,e,S),(z,f,T) in combinations(rows,2):
        q = w*z+e+f+(-1)**(e+f)*len(S&T)
        check(q in (0,1))
    def det(i,j,k):
        x,y,z = rows[i][0],rows[j][0],rows[k][0]
        d,e,f = rows[i][1],rows[j][1],rows[k][1]
        return x*(b[j]*f-b[k]*e)-y*(b[i]*f-b[k]*d)+z*(b[i]*e-b[j]*d)
    check(any(det(*ij) for ij in combinations(range(len(b)),3)))
    return forbidden


def cycle(*xs):
    return {tuple(sorted(p)) for p in zip(xs,xs[1:]+xs[:1])}


def cost(m,h,rows,leave=None):
    L = data(m,rows)
    d,a = divmod(h-1,m-1)
    z = h*d%m
    vertices = set().union(*(s for w,e,s in rows))
    if a:
        check(leave is None)
        needed = sum(max(0,ceil(F(sum(x in E for E in L)-a,m-1))) for x in vertices)
    else:
        check(leave is not None and L<=leave)
        deg = [sum(x in E for E in leave) for x in set().union(*leave)]
        check(all(t%(m-1)==0 for t in deg))
        needed = sum(deg)//(m-1)
        check(needed%m==z)
    return len(rows)-max(0,ceil(F(needed-z,m)))


def rejected(fn):
    try:
        fn()
    except ArithmeticError:
        return
    raise ArithmeticError("accepted damaged pattern")


if __name__ == '__main__':
    pair = [(1,0,{0}),(-1,0,{0}),(0,1,set())]
    tri = [(1,0,{0,1}),(1,0,{2,3}),(-1,0,{0,2}),(-1,0,{1,3}),(0,1,{4})]
    # Use the shortest witness that attains the required offset.
    edge = [(1,0,{0,1}),(-1,0,{0,1}),(0,1,{2})]
    grid = [(1,0,set(range(3*i,3*i+3))) for i in range(3)]
    grid += [(-1,0,{i,i+3,i+6}) for i in range(3)]
    diag = [tuple(3*j+(i+j)%3 for j in range(3)) for i in range(3)]
    small = grid+[(0,1,{0,4})]
    wide = grid+[(0,1,{9,10})]
    tetra = [(1,0,{1,2,3}),(-1,0,{1,2,4}),(1,1,{3}),(-1,1,{4})]
    offsets = {2:[],3:[],4:[]}
    for h in range(120,132):
        offsets[2].append(cost(2,h,pair,set()))
        if h%6 in (1,3):
            a = cost(3,h,edge,cycle(0,1,2))
        elif h%6==5:
            a = cost(3,h,tri,cycle(0,1,3,2))
        else:
            a = cost(3,h,tri)
        offsets[3].append(a)
        if h%12 in (1,4):
            b = cost(4,h,tetra,set(combinations((1,2,3,4),2)))
        elif h%12 in (7,10):
            lines = data(4,small).union(*(cycle(*D) for D in diag))
            b = cost(4,h,small,lines)
        else:
            b = cost(4,h,wide)
        offsets[4].append(b)
    check(offsets[2]==[3]*12)
    check(offsets[3]==[3,2,3,2,4,4]*2)
    check(offsets[4]==[4,3,4,4,3,5,5,3,4,5,3,5])
    # Same signs, a repeated support within a parallel class, a missing edge.
    rejected(lambda: data(2,[pair[0],pair[0],pair[2]]))
    rejected(lambda: data(4,[wide[0]]+wide))
    rejected(lambda: cost(3,125,tri,cycle(0,1,2)))
    print("Offsets by h mod 12",offsets)
    print("Three damaged witnesses rejected")
