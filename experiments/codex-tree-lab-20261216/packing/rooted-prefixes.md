# Indexing root lists by nested prefixes

Consider all prescribed root positions, up to reversing each path,
on $P_1,\ldots,P_{2m}$. The total number of lists is $(m!)^2$.
How many can one fixed path decomposition realize?

Write $r=\lfloor m/2\rfloor$, $s=\lceil m/2\rceil$ and
$F(t)=\lfloor t/2\rfloor!\lceil t/2\rceil!$.

**Proposition.** A single unrooted decomposition of $K_{2m}$ realizes
at least
$$
             L_m=m F(s)^2 F(r) F(r+1)
$$
distinct lists. There are equally many indexed examples for each
spanning root. One can go straight from any index $0\le i<L_m$
to the prescribed positions and a [rooted packing](rooted.md).
There is no requirement that a complementary pair contain an
endpoint root.

In particular
$$
       \frac{L_m}{(m!)^2}
       =\frac{m(r+1)}
       {\binom mr^2 C_s^2 C_r C_{r+1}}
       \ \ge\ \frac{m(r+1)}{2\cdot16^m},\qquad
                C_j=\binom j{\lfloor j/2\rfloor}.
$$
This follows from $F(j)=j!/C_j$ and $C_j\le2^j$.
Thus the logarithm of the number realized has the same leading
term $2m\log m$ as for all lists. The guaranteed fraction can
still decay exponentially. For a different question about lists
with prescribed endpoint conditions see the [coverage estimate](rooted-pair-rate.md).

## The rows

Take Hamilton paths on $\mathbb Z_{2m}$ whose labels at distance
$t$ from the start $x$ are
$$
           x+g(t),\qquad g(2a)=a,\quad g(2a-1)=-a .
$$
Using one start per residue modulo $m$ gives the Walecki
decomposition. Indeed increasing a start by $m$ reverses its row,
and the consecutive edges in row $x$ exhaust the pairs with sums
$2x-1$ and $2x$ modulo $2m$.

For $j=1,\ldots,m$, give row $j$ start $x=g(j-1)$ and split it
into orders $j$ and $2m+1-j$, sharing a cut vertex. The starts run
once through $-r,\ldots,s-1$. Use integer representatives
$-m,\ldots,-1$ and $0,\ldots,m-1$ for the labels, calling the two
halves negative and nonnegative.

* For $j=2a-1$, the first $j$ vertices are the set $[0,j-1]$.
* For $j=2a$, the first $j$ vertices are the set $[-j,-1]$.

These equalities follow by adding $a-1$ or $-a$ to the initial
segment of $g$. Each longer fragment contains the entire opposite
half. For $j=1$ use the full row as the spanning path and allow
the singleton to take any unused label.

## The choices

Choose any spanning root up to reversal. Its two positions have
labels differing by $m$, so use the nonnegative one. Now take
the short fragments $j=2,\ldots,m$ in increasing order.

For $j=2a-1\ge3$, at most $a-2$ previous short roots and the
spanning root can occupy its $2a-1$ labels. At least $a$ labels
remain. For $j=2a$ at most $a-1$ previous roots can occupy its
$2a$ labels, leaving at least $a+1$.

There remain $s$ negative and $r$ nonnegative labels. For each
long partner of an odd short fragment other than the singleton
use a negative label. There are $s-1$ such partners, giving
$s,s-1,\ldots,2$ available choices successively. For each long
partner of an even short fragment use a nonnegative label, giving
$r,r-1,\ldots,1$ choices. Give the singleton the unused label.

With $b$ available labels on a path we have at least $\lceil b/2\rceil$
different prescriptions up to reversal. At each stage retain exactly
this many using the guaranteed value of $b$, taking one actual label
per retained prescription. Different branches of this procedure
give different lists, since the first differing choice already
distinguishes them. Multiplying the branch counts and using
$$
             \prod_{a=1}^t\lceil a/2\rceil=F(t)
$$
gives $L_m$. The argument also covers $m=1$ by empty products.

## Replay

Use `python3 -IB rooted_prefixes.py`. The [indexer](rooted_prefixes.py)
uses indices in mixed radix, with the spanning position determined
by $i\bmod m$. Reading each path takes linear time in its order.
It tests all 1,142 indices through order 14 for distinctness and
135 boundary or seeded examples through order 200. The
[packing verifier](walecki.py) checks every output.

For example, here is index 1,138 of the 6,144 lists at order 16.
The arguments are $m$ and the zero-based index.

~~~sh
python3 -IB rooted_prefixes.py 8 1138
~~~

It gives positions `0 0 1 0 2 1 2 3 2 4 2 5 2 4 5 2` in increasing
order. Both $P_3$ and its partner $P_{14}$ have interior roots.
