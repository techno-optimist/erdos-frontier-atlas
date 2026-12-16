# Trading donor edges for a double star

In the [star construction at order 19](leaves19.md), the star on
17 vertices can always be replaced by either $D(1,14)$ or $D(2,13)$.
Here $D(a,b)$ joins two centers and gives them $a,b$ extra leaves.
The switch works on **every** packed smaller instance of the
prescribed form.

There is a sharp obstruction to extending the same switch at this
order. For each $3\le d\le7$ there is a packed smaller instance
where neither orientation of $D(d,15-d)$ works by this rule.
There are nevertheless sufficient conditions giving $d=3,4,5$,
and at general odd orders the rule guarantees all small values
of $d$ in a growing range.

## 1. The setup and the switch

Write $N=2m+1$, $m\ge3$. On $0,\ldots,2m$, let $H_N$ have edges
between distinct labels with sum less than $N$. Take a decomposition
of $H_N$ by one tree of each odd order $3,5,\ldots,2m+1$.
Call the first $m-1$ trees the donors. Keep the spanning tree fixed.
Add a fresh vertex $x$ and give it a star to all old labels except
one label $w$. We want to replace this star by another tree of the
same order $N$, preserving all the required donor shapes.

This applies in either restoration of [the order-19 proof](leaves19.md).
The two restored edges stay fixed. In the first construction $x$ is
the new vertex at 0, in the second it is the new vertex at 1.
In both, $w$ is the old vertex joined to $x$ by a restored edge.

For each old $v\ne w$ make a list of positive degrees of $v$ in
donors where it is **not** adjacent to $w$. Every subset sum $d$
gives the required $D(d,2m-1-d)$ with centers $v,x$.
In each selected donor replace $v$ by $x$ throughout.
The donor takes the corresponding edges of the star. Its former
edges at $v$ go to the double star. The surrendered neighborhoods
are disjoint by edge-disjointness, and $x$ was in no donor.
The edge $xv$ stays in the star, as required.

**Leaf exception.** We may include also a donor where $v$ is
adjacent to $w$ and $w$ is a leaf. At most one donor can use $vw$.
The label $2m$ occurs in no donor, since the spanning tree must
take its only incident edge. Replace $v$ by $x$ and $w$ by $2m$
in that donor. The needed spoke $x(2m)$ is available and was
requested by no other donor. The new double star now uses $w$
as a leaf and omits $2m$. In this exception $w\ne2m$ is automatic.

### Theorems

1. At $m\ge6$, the basic rule always gives both $d=1$ and $d=2$.
   At $m=5$ the basic rule can fail for $d=2$. Allowing the leaf
   exception always suffices at $m=5$, but can fail at $m=4$.
2. At $m=8$ the rule even with the leaf exception can fail for
   each $3\le d\le7$, in separate instances. It always gives a
   double star with smaller side $3,4,5$ respectively when the
   **total donor degree at $w$** is at most $6,9,5$ respectively.
3. At general $m$, for $2\le d\le m-1$ the basic rule gives $d$
   whenever at least one of these tests holds, with
   $z=\max\{j\ge0:j(j+1)\le2m-2\}$ over integers.
   $$
   \begin{array}{rl}
   d\text{ even}: &4m(d-1)<(m-1)(m-2),\\[2pt]
   d\text{ arbitrary}: &(d-1)(4d+7)<m-1-z .
   \end{array}                                                       \tag{1}
   $$
   Thus for any fixed $\epsilon>0$ it gives every even $d$ up to
   $(1/4-\epsilon)m$ and every $d$ up to
   $(1/2-\epsilon)\sqrt m$ for sufficiently large $m$.

The large-order statements are conditional on an input decomposition
of $H_N$. The failures are local to a fixed decomposition. They
give no impossibility for the original packing problem.

## 2. Counting eligible occurrences

For now use the basic rule. A vertex occurrence in a donor is
eligible if its degree goes into the list. Let $D$ be the total
donor degree at $w$. We have $D\le2m-2$. Indeed only 0 has degree
$2m$ in $H_N$, and the spanning tree uses at least two edges
there since it must connect the edge to $2m$ to the rest.

Call a donor centered if it is a star with center $w$. If there are
$j$ such donors, they cost at least $2+4+\cdots+2j=j(j+1)$ degree
at $w$. Thus $j\le z$. Every other donor supplies an eligible leaf.
If $w$ is present, take a vertex farthest from it, at distance
at least two. Otherwise take any leaf. This proves the $d=1$ claim.

In a donor of order $t$ the sum of $3-\deg$ is $t+2$. Writing
$c$ for its degree at $w$, zero for an absent vertex, the excluded
occurrences contribute at most $3+c$. Indeed $w$ contributes at
most $3-c$ and its $c$ neighbors at most $2c$.
For every donor that is not centered we save at least one more unit.
Either $w$ is absent or one of its neighbors has degree at least two.
Thus the sum over eligible occurrences is at least
$$
  \sum_t (t-1)-D+(m-1-z)
      \ \ge\ (m-1)(m-2)+(m-1-z).                                    \tag{2}
$$

For even $d$ suppose no label realizes $d$. At a label let $a,b$
count eligible occurrences of degrees 1 and 2. Then $a+2b<d$,
since when $a>0$ we can make every sum through $a+2b$, and when
$a=0$ we can make every even sum there. The contribution at this
label to (2) is at most $2a+b\le2(d-1)$.
There are at most $2m$ active labels. This proves the first test
in (1).

For $d=2$ this already suffices for $m\ge7$.
At $m=6$ we have $z=2$ and the right side of (2) is 23.
Unless $w=2m$, at most 11 labels are active, bounding the sum by 22.
If $w=2m$ use $D=0$ in the first expression of (2), giving a
lower bound of 33 against an upper bound of 24.

### The next smaller host with the leaf exception

Take $m=5$ and allow the leaf exception. Suppose no list gives
$d=2$, so there is no eligible occurrence of degree two and each
label has at most one eligible leaf. The order-three donor must
then be centered at $w$. Otherwise its middle vertex is eligible,
including when $w$ is one endpoint. This donor uses two of the
at most eight degree units available at $w$.

For a remaining donor of order $t=5,7,9$ and degree $c$ at $w$,
the number of eligible leaves is at least $(t+3)/2-c$.

* If $c=0$, all vertices are eligible, so the sum of $3-\deg$
  over them is $t+2$. Round up after dividing by two.
* If $c=1$, the same sum is $t$ because only $w$ is excluded.
* If $c\ge2$ and the donor is not centered, the sum is at least
  $t-c$ by the saving of one in (2). Rounding up after division
  by two suffices for $c=2$, and for $c\ge3$ even the unrounded
  bound suffices. In the centered case the claimed bound is
  nonpositive.

Hence there are at least $4+5+6-6=9$ eligible leaves on exactly nine
available labels, excluding $w$ and 10. Equality is necessary, and
$D=8$. Thus $w=0$ or $1$. Label 9 must be an eligible leaf in
some donor. Its only neighbors in the host are 0 and 1, and the
spanning tree uses at least one of these edges.

If that donor edge joins 9 to $w$, both ends would have to be
leaves for eligibility under the exception, impossible. So the
spanning tree uses $9w$ and 9 is a leaf there. If $w=1$, its
only spanning edge is $9w$, disconnecting the tree. If $w=0$
the only additional spanning edge there goes to the leaf 10,
again a contradiction. This proves the strengthened guarantee.

## 3. A weighted count for odd targets too

Return to the basic rule, without the leaf exception.
Let $\ell_v$ count eligible leaves at $v$, and let
$L=\sum_v\ell_v\ge m-1-z$.
Write $E$ for the sum over **all** donor occurrences of
$(\deg-2)_+$. Then
$$
                              E\le L.
$$
In fact in each donor this excess equals its number of leaves
minus two. Ineligible leaves in that donor number at most its
degree at $w$. If $w$ itself is a leaf, its only neighbor cannot
also be a leaf. Thus the total ineligible count is at most
$D\le2(m-1)$.

Suppose no basic list realizes $d$. At each $v$ with $\ell_v>0$,
we have $\ell_v\le d-1$. Process the list in increasing order,
starting with all sums from zero through the number of ones.
Continue to extend this interval, accepting each entry if it
is at most one plus the current upper endpoint. When we stop,
the sum of accepted entries is at most $d-1$.
Every remaining entry $b$ is at least $\ell_v+2$, so
$$
               \ell_v b\le(\ell_v+2)(b-2)\le(d+1)(b-2).
$$
At $v$ there is at most one further donor occurrence not on the
list, namely one using $vw$. Count its first two degree units at
cost at most $2\ell_v$ and its excess with multiplier at most $d+1$.
Writing $D_v$ for the total donor degree at $v$, this gives
$$
             \sum_v\ell_v D_v \le (d+1)L+(d+1)E\le2(d+1)L.            \tag{3}
$$

We need a lower estimate in the same weights. On any set $S$ of
$s\ge1$ vertices let $b$ be the largest host degree in the set.
Every neighbor of a vertex in $S$ is in $\{0,\ldots,b\}$, by the
threshold definition of $H_N$. Orient the spanning tree from a
root in $S$. It has $s-1$ edges ending in $S$ and at most
$b+1$ edges starting there, since each child has only one parent.
An internal edge contributes to both counts as required.
The host degrees in increasing order are
$1,\ldots,m,m,\ldots,2m$. Among vertices occurring in donors the
degree-one vertex is absent, so the $i$th smallest host degree
is at least $i$. Consequently for any set of such vertices,
$$
      \sum_{v\in S} D_v\ge b+\frac{s(s-1)}2-(s+b)
                    = \frac{s^2-3s}2 .                              \tag{4}
$$
Empty sets satisfy the bound as well.

Apply (4) to $\{v:\ell_v\ge i\}$ for $1\le i\le d-1$.
Their sizes sum to $L$. By Cauchy–Schwarz the left side of (3)
is at least $L^2/(2(d-1))-3L/2$.
We get $m-1-z\le L\le(d-1)(4d+7)$, proving the second test.

## 4. Further guarantees on 17 labels

Return to $m=8$ and allow the leaf exception. There are
$3+5+\cdots+15=63$ donor occurrences. A donor where $w$ has
positive degree $c$ excludes one occurrence if $c=1$, otherwise
$c+1$. In either case this is at most $3c/2$. The lists have
combined length at least $63-\lfloor3D/2\rfloor$.

The donor degree at each label is bounded by its host degree
minus one, and at label 0 by its host degree minus two.
Call the resulting bounds $u_v$. They are
$$
             14,14,13,12,11,10,9,8,7,7,6,5,4,3,2,1,0 .
$$

For $d=3,4,5$, let $f_d(u)$ be the maximum length of a list of
at most seven positive integers with sum at most $u$ and with
**neither** $d$ nor $15-d$ among its subset sums. The following
table gives the values for $0\le u\le14$ in order.
The short enumeration in [the checker](rooted_donors.py)
starts with the empty list and extends by one entry at least as
large as the previous one. It discards a list once either forbidden
sum occurs, since extending the list cannot remove that sum.

| $d$ | $f_d(0),\ldots,f_d(14)$ | $\sum_v f_d(u_v)$ |
|---:|---|---:|
| 3 | 0,1,2,2,2,2,3,3,4,4,5,5,5,5,5 | 56 |
| 4 | 0,1,2,3,3,3,3,3,4,4,4,4,4,4,4 | 53 |
| 5 | 0,1,2,3,4,4,4,4,4,4,4,4,4,4,4 | 58 |

If the desired double star cannot be formed, the combined length
is at most $\sum_v f_d(u_v)-f_d(D)$, since $w$ is excluded
and $D\le u_w$. Comparing with the lower bound gives the announced
guarantees at $D\le6,9,5$, respectively. For side 3 even $D=7$
suffices if $w\le7$, since then $f_3(u_w)\ge4$ and
$63-\lfloor21/2\rfloor>56-4$.

For example a pendant path of length two as in the first
order-19 restoration gives the bound
$D\le17-\deg_{T_{19}}(w)$, since $w$ loses one incident edge on
shortening. Thus a degree of at least $11,8,12$ at that attachment
point suffices respectively for smaller side $3,4,5$. These are
sufficient conditions, and the actual host degree at $w$ may yield
better ones.

## 5. Fixed-layout obstructions

[The replay](rooted_donors.py) contains seven explicit decompositions.
In each, $w=0$. The arrays in the script give one line per odd order
starting at three, ending with the spanning tree. Each two-character
word is an edge with labels read as digits in base 17. These layouts
were found by trying interchanges of edges in two trees, keeping both
trees valid and favoring moves that reduce the number of unwanted
subset sums. Only the displayed evidence in the script is needed.

| Host | Smaller side to block | Rule | All attainable directed sums |
|---|---:|---|---|
| $H_9$ | 2 | With leaf exception | 0,1,3,4 |
| $H_{11}$ | 2 | Basic | 0,1,3,4 |
| $H_{17}$ | 3 | With leaf exception | 0,1,2,4,5,6,8,9,10 |
| $H_{17}$ | 4 | With leaf exception | 0,1,2,3,5,6,7,8,9,12 |
| $H_{17}$ | 5 | With leaf exception | 0,1,2,3,4,6,8,9,12 |
| $H_{17}$ | 6 | With leaf exception | 0,1,2,3,4,5,7,8,10 |
| $H_{17}$ | 7 | With leaf exception | 0,1,2,3,4,5,6,9,12 |

The $H_{17}$ layouts can all be used as prescribed initial
decompositions in the pendant-path restoration. Just grow the
two-edge path at old label 0 of the spanning tree.

### What if a donor can trade only part of a neighborhood?

For smaller sides $5,6,7$ the obstructions survive a more flexible
search. Require the centers to be $x,v$. Keep the spanning tree
fixed. Every old edge of a donor that does not enter the double
star must stay in that donor. But allow an arbitrary subset of each
donor's edges to enter the double star, and allow arbitrary
redistribution of the available edges at $x$ to the donors,
subject to retaining the donor shapes.

To see that the verification is exhaustive, let $S$ be the set
of labels to which $v$ gives up old donor edges for the double star.
Try both $|S|=d$ and $|S|=15-d$. These edges must all be at $v$,
since every other edge of the double star is at $x$. The double
star omits exactly one old label $z$. If $w\notin S$, then
$z=w$ as $xw$ is unavailable. If $w\in S$, try every
$z\notin S\cup\{v\}$. The spokes going to the donors must end at
exactly the labels
$$
                        (S\cup\{z\})\setminus\{w\}.
$$
Each donor must receive as many as it gave up. The checker tries
all distributions of those endpoints of the right sizes, keeping
only isomorphic trees. This is necessary and sufficient under
the stated restriction. Both the smaller-side 3 and
4 examples do admit a partial trade. Whether this more flexible
rule always works for them is left open here.

### Replay

Run `python3 -IB rooted_donors.py`. It checks the capacity table,
every decomposition and every claimed blocked target in both
orientations. It also checks the weighted inequalities where
applicable. Trying all $w$ on the seven layouts, it restores and
verifies 2,376 trades, one per directed sum under each rule.
For smaller sides $5,6,7$ the partial search rejects respectively
13,911, 8,338 and 20,783 choices of $(v,S,z)$.
