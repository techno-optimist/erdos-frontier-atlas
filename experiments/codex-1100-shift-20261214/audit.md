# Independent check of the radix-14 construction

Use $g(k)$ for the maximum count of coprime pairs of consecutive
divisors of a squarefree integer with $k$ prime factors, as in
[the problem statement](https://erdosproblems.ai/wiki/problems/divisors/E1100).
The proposed lower bound passes this check. I did not use the search
program to obtain the counts below.

For $t\ge1$ take $k=4t+1$, $Q=16^t$, $M=2Q$, and
$T=3\sum_{0\le j<t}14^j$. For each position $j$ take four weights
$M14^jw+16^jv$, with $(w,v)=(1,8),(2,4),(4,2),(6,1)$.
The remaining weight is $MT-Q>0$.

The ordinary subset sums have the form $MA+r$, where $0\le r<Q$
is a complete bit encoding of the ordinary subset, with the four
bit positions per digit determined by $v$. In particular they are
distinct. The possible codes for the leading digit values $0$ through
$13$ in one position are

    0  8  4  12  2  10  {1,6}  {9,14}  5  13  3  11  7  15

There are no carries in computing $A$ from an ordinary subset.
In any block of leading value $B$, sums involving the special atom
occupy $[MB-Q,MB-1]$ and ordinary ones $[MB,MB+Q-1]$. Blocks are
disjoint and ordered. Whenever $B=A+T<14^t$, the last shifted sum
of that block and the first ordinary sum of that block are consecutive.
Their ordinary bit codes are obtained by independently maximizing
each digit code for $A$ and minimizing each for $B$. Their disjointness
amounts to bitwise disjointness of those two codes at each position.

For incoming carry $i$ and outgoing carry $j$, put $b=a+3+i-14j$.
Restrict $a,b$ to $0,\ldots,13$. The accepted $a$ are

| $i$ | $j$ | $a$ |
|---|---|---|
| 0 | 0 | 0,1,2,3,4,5 |
| 0 | 1 | 11,12 |
| 1 | 0 | 0,2,4 |
| 1 | 1 | 10 |

The resulting matrix $D=\left(\begin{smallmatrix}6&2\\3&1\end{smallmatrix}\right)$
satisfies $D^2=7D$. The initial carry and terminal carry must both be
zero, so the number of distinct accepted pairs is
$(D^t)_{00}=6\cdot7^{t-1}$. Different strings give different blocks.

For each weight $u$ choose a prime strictly between $2^{ku}$ and
$2^{ku+1}$ by Bertrand's postulate. The weights are positive distinct
integers, so the prime intervals are disjoint. Each subset product has
base-two logarithm between $k$ times its sum and strictly less than
that number plus $k$, including for the empty subset. Thus every
ordering comparison is preserved. Coprimality follows from disjoint
subsets. Further primes larger than the current product preserve
all old adjacencies. This proves $g(k)\gg7^{k/4}$ for general $k$,
with $7>(7+3\sqrt5)/2=\varphi^4$.

## Direct finite check

I sorted the complete lists of subset sums with integer weights. The
columns after $t$ give all disjoint consecutive pairs, those at a
shifted-to-ordinary boundary of the same leading value, the formula,
and the minimum adjacent weight gap.

    1 11 6 6 5
    2 62 42 42 5
    3 368 294 294 5
    4 2360 2058 2058 5

```python
from itertools import product
digits=[[] for i in range(14)]
for v in range(16):
    digits[sum(w for i,w in enumerate((6,4,2,1)) if v>>i&1)].append(v)
print(digits)
for carry,out in product(range(2),repeat=2):
    L=[]
    for a in range(14):
        c,b=divmod(a+3+carry,14)
        if c==out and max(digits[a]) & min(digits[b])==0:L.append(a)
    print((carry,out),L)
for t in range(1,5):
    M=2*16**t
    W=[M*14**j*w+(v*16**j) for j in range(t) for w,v in [(6,1),(4,2),(2,4),(1,8)]]
    shift=M*sum(3*14**j for j in range(t))-16**t
    K=[0]
    for z in W+[shift]:
        K += [q+z for q in K]
    ordered=sorted(range(len(K)),key=K.__getitem__)
    pairs=[(a,b) for a,b in zip(ordered,ordered[1:]) if not a&b]
    print(t,len(pairs),sum(a>=16**t and b<16**t and (K[a]+16**t)//M==K[b]//M for a,b in pairs),6*7**(t-1),min(K[b]-K[a] for a,b in zip(ordered,ordered[1:])))
```
