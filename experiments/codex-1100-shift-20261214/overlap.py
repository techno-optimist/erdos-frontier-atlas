"""Rational, state and direct subset checks for the overlap construction."""
from fractions import Fraction as Q
from itertools import permutations, product

M = (
    (5, 8, 8, 3),
    (4, 9, 7, 3),
    (3, 5, 5, 1),
    (3, 5, 5, 2),
)
# (0,0) means no optional carry, (1,c) means both are available.
NONE, LOW, HIGH = (0,0), (1,0), (1,1)
STATES = (
    (NONE, NONE, 0),
    (LOW, NONE, 0),
    (NONE, HIGH, 0),
    (NONE, NONE, 1),
)


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def choices(state, x, odd=42, omit=False):
    available, carry = state
    next_flag = int(x<=15 or (x==16 and available and not omit))
    for out in range(next_flag+1):
        # Choose the optimal predecessor among all *possible* prefix carries.
        n = max((x+48*out-c for c in range(available+1) if 0<=x+48*out-c<=63),
                key=lambda q:q^odd)
        if n==x+48*out-carry:
            yield n, (next_flag,out)


def transfer(odd=42, omit=False, show=False):
    for h,(a,b,i) in enumerate(STATES):
        digits = [[] for _ in STATES]
        for x in range(48):
            y = (42-i-x)%48
            j = (x+y+i-42)//48
            for (p,c),(q,d) in product(choices(a,x,odd,omit),choices(b,y,odd,omit)):
                if p & ~q:
                    continue
                check((c,d,j) in STATES, "transition outside the four states")
                digits[STATES.index((c,d,j))].append(x)
        check(tuple(map(len,digits))==M[h], "incorrect matrix")
        if show:
            print("Row",h,digits)


def characteristic():
    coeff = [0]*5
    for perm in permutations(range(4)):
        inv = sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        v = [(-1)**inv]
        for i,j in enumerate(perm):
            out = [0]*(len(v)+1)
            for k,x in enumerate(v):
                out[k] -= x*M[i][j]
                if i==j:
                    out[k+1] += x
            v = out
        for i,x in enumerate(v):
            coeff[i] += x
    check(coeff==[2,-15,33,-21,1], "characteristic polynomial")
    def f(x):
        return sum(a*x**i for i,a in enumerate(coeff))
    lo,hi = Q("19.3329229329"),Q("19.3329229330")
    check(f(lo)<0<f(hi), "Perron root enclosure")
    check(Q("1.6382603484")**6<lo<hi<Q("1.6382603485")**6, "sixth root")


def direct(r, expected):
    # Enumerate all ordinary subsets, with no recurrence for optimal digits.
    total = 63*sum(48**i for i in range(r))
    target = 2*total//3
    radix = 48**r
    Q0 = 64**r
    full = Q0-1
    best = [None]*(total+1)
    atoms = [2*Q0*48**j*2**i + 64**j*(-2)**i for j in range(r) for i in range(6)]
    special = 2*Q0*(total-target)-Q0
    check(min(atoms+[special])>0, "nonpositive weight")
    check_order = r<=2
    if check_order:
        sums = [0]*Q0
        for h,atom in enumerate(atoms):
            for i in range(1<<h):
                sums[i+(1<<h)] = sums[i]+atom
        order = sorted(sums+[s+special for s in sums])
        check(all(x<y for x,y in zip(order,order[1:])), "tied actual sums")
        index = {s:i for i,s in enumerate(order)}
    for x in range(Q0):
        lead = 0
        score = 0
        for j in range(r):
            digit = (x>>(6*j)) & 63
            lead += digit*48**j
            score += sum((-2)**i for i in range(6) if digit>>i&1)*64**j
        if best[lead] is None or score>best[lead][0]:
            best[lead] = (score,x)
    check(all(z is not None for z in best), "missing leading value")
    count = all_count = 0
    for x in range(target+1):
        z = target-x
        a,b = best[x][1],full^best[z][1]
        if a & b:
            continue
        all_count += 1
        if check_order:
            check(index[sums[a]+special]+1==index[sums[b]], "nonadjacent")
        # Ending at NONE for both words excludes either optional high carry.
        if max(x,z)<radix and min(x,z)+radix>total:
            count += 1
    check(count==expected, "direct subset count")
    print("Positions",r,"loops",count,"all successful boundaries",all_count)


def main():
    transfer(show=True)
    characteristic()
    vector = [1,0,0,0]
    for r in range(1,4):
        vector = [sum(x*y for x,y in zip(vector,col)) for col in zip(*M)]
        direct(r,vector[0])
    for data in ({"odd":0},{"omit":True}):
        try:
            transfer(**data)
        except ArithmeticError:
            continue
        raise ArithmeticError("damaged state model accepted")
    print("Perron root and two negative controls checked")


if __name__=="__main__":
    main()
