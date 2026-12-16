"""Star-compatible height-two schedules. Usage: python3 -IBO fan.py."""
from pathlib import Path
from random import Random
from collections import defaultdict
import sys


def blocks(t, f):
    base = 2*f+3
    J = base
    while (4*f+2)*J <= t:
        for h in range(t//((4*f+2)*J)):
            yield h, J
        J *= base


def block(f, h, J, j):
    """Yield parent positions p and gaps g, with f gaps per position."""
    a = J//(2*f+3)
    P, G = 2*h*(f+1)*J, 2*h*f*J
    plus, minus = (a-j) % J, (-a-j) % J
    carry = int(minus > plus)
    for side in (0, 1):
        for l in range(1, f+1):
            y = (2*l+side)*a
            for k in range(f+1):
                neg = k < l if side == 0 else k > f-l
                s = minus if neg else plus
                d = y + (a if neg else -a)
                for b in (0, 1):
                    if side:
                        L = k-int(neg)+b*f
                    elif not carry:
                        L = k-int(not neg)+b*f
                    elif neg:
                        L = k+f-l+(1-b)*f
                    else:
                        L = k-l+b*f
                    p = P+(k+b*(f+1))*J+s
                    g = G+d+L*J
                    yield p, g


def groups(f, j, t, cap):
    rows = defaultdict(list)
    for h, J in blocks(t, f):
        for p, g in block(f, h, J, j):
            if p >= t-cap:
                rows[t-p].append(t-p-g)
    return rows


def guaranteed(t, f):
    base = 2*f+3
    N = t//(4*f+2)
    d, w = 0, N
    while w:
        w, r = divmod(w, base)
        d += r
    return 2*(N-d)


def check(ok):
    if not ok:
        raise ArithmeticError('schedule failed')


def local():
    # Work modulo J in the column direction. The template is J-periodic.
    count = 0
    for f in range(1, 17):
        base = 2*f+3
        for J in (base, base**2):
            a = J//base
            h = 3
            P, G = 2*h*(f+1)*J, 2*h*f*J
            targets = bytearray(4*f*(f+1)*J)
            for j in range(J):
                plans = list(block(f, h, J, j))
                count += len(plans)
                check(len(plans) == 4*f*(f+1))
                check(len({g for p,g in plans}) == len(plans))
                check(len({p+g for p,g in plans}) == len(plans))
                check(len({p for p,g in plans}) == 4*(f+1))
                for p,g in plans:
                    check(P <= p < P+2*(f+1)*J and G < g < G+2*f*J)
                    check((p+j)%J in (a,J-a))
                    check((p+j+g)%J in range(2*a,J-a,a))
                    check(g%J in range(a,J,a))
                    # A target slot is determined modulo the period by
                    # its position p and coordinate sum (p+j+g) % J.
                    key = (p-P)*(2*f) + ((p+j+g)%J)//a-2
                    check(not targets[key])
                    targets[key] = 1
            check(all(targets))
    print('individual exchanges',count)
    for f in (1,2,3,7,20):
        for t in (300,3000,30000):
            check(guaranteed(t,f) == 4*(f+1)*sum(1 for _ in blocks(t,f)))
            print('f',f,'t',t,'parents',guaranteed(t,f),'tips',f*guaranteed(t,f))


def direct():
    # The exchange program checks every physical edge. Substitute only the
    # row assignment. 'parity' enables ordinary-star deletions in this test.
    here = Path(__file__).resolve().parent
    if not (here/'exchange.py').is_file():
        here = here.parent/'release'/'packing'/'probes'
    sys.path.insert(0, str(here))
    import exchange
    rng = Random(67)

    def label(parent, r, j, t, used, mode, depth, cap):
        a = len(parent)-1
        check(cap <= a <= t and parent[0] == -1)
        assignment = [0]*(a+1)
        children = defaultdict(list)
        for v,u in enumerate(parent[1:], 1):
            check(0 <= u < v)
            if u:
                check(parent[u] == 0)
                children[u].append(v)
        choices = iter(groups(f,j,t,cap).items())
        for u, kids in children.items():
            check(len(kids) <= f)
            b, tips = next(choices)
            check(len(tips) == f)
            assignment[u] = r+b
            for v, i in zip(kids,tips):
                assignment[v] = r+i
        remaining = iter(sorted(set(range(r+1,r+a+1))-set(assignment)))
        for v in range(1,a+1):
            if not assignment[v]:
                assignment[v] = next(remaining)
        check(sorted(assignment[1:]) == list(range(r+1,r+a+1)))
        return assignment

    exchange.label_rows = label
    for f in (1,2,3,5):
        for n in (900,901):
            for mixed in (False,True):
                cap = (lambda t: 4*t//5) if mixed else (lambda t:t)
                def requests():
                    j = 0
                    for order in range(n, 1, -2):
                        if mixed and rng.randrange(7)==0:
                            yield None
                            continue
                        t = (order-1)//2
                        a = cap(t)
                        m = len(groups(f,j,t,a))
                        if not mixed:
                            check(m == guaranteed(t,f))
                        tips = [i+1 for i in range(m)
                                for _ in range(rng.randint(1,f) if mixed else f)]
                        parent = [-1]+[0]*(a-len(tips))+tips
                        check(a-len(tips) >= m)
                        yield parent, exchange.strict_tail(order-2*a,rng)
                        j += 1
                edges = exchange.replay(n,'parity',requests(),cap=cap)
                print('f',f,'n',n,'mixed',mixed,'edges',edges)


if __name__=='__main__':
    local()
    direct()
