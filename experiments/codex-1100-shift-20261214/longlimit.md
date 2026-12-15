# A growth rate for every fixed run length

For fixed $r\ge2$ let $g_r(k)$ be the maximum number of runs of $r$
consecutive, **pairwise coprime** divisors of a squarefree integer
with $k$ prime factors. Count starting positions, so overlaps are
allowed. Then
$$
 \gamma_r=\lim_{k\to\infty}g_r(k)^{1/k}
$$
exists. In fact define
$$
 D(k)=1+\lfloor(1+k/2)\log_2 k\rfloor,\qquad Q=10rk,\qquad
 P_r(k)=\big[D(k)(2kQ^2)^r\big]^{r-1}.
$$
For all integers $k,t\ge1$ we get
$$
 g_r(tk+r)\ge\left(\frac{g_r(k)}{P_r(k)}\right)^t,
 \qquad g_r(k)\le P_r(k)\gamma_r^k .                            \tag{1}
$$

The point of the construction is that gaps inside one run may be on
wildly different scales. Coarse rounding can tie an interior target
with many outsiders. We first separate the targets by their residues,
then process gaps from largest to smallest scale, keeping all
unresolved groups aligned.

## 1. Data on a single copy

As in Section 1 of [limit.md](limit.md), represent a maximizing order
by positive integer weights $w_i\le k^{k/2}$, with distinct subset
sums $w(X)$. This uses Cramer's rule on successive comparisons.
Conversely every such strict order, even with larger integer weights,
can be realized by prime logarithms via Bertrand's postulate.
The targets of a run are consecutive subsets $X_1,\ldots,X_r$ of
the $k$ atoms, pairwise disjoint. If there is no such run, the first
bound in (1) is immediate.

For every gap $1\le a<r$ let $h_a$ be the power of two with
$$
 h_a\le w(X_{a+1})-w(X_a)<2h_a.
$$
There are at most $D(k)$ choices per gap by the weight bound.
Define two additive rows of integers for each gap. Their entries on
atom $i$ are
$$
 L_{ai}=\left\lfloor4kw_i/h_a\right\rfloor,\qquad
 H_{ai}=L_{ai}\bmod Q\quad (0\le H_{ai}<Q).
$$
Use $L_a(X),H_a(X)$ for **sums** of these entries on $X$, without
reducing the sums. Three facts will be useful.

1. The error in $L_a(X)-L_a(Z)$ as an approximation to
   $4k(w(X)-w(Z))/h_a$ is strictly less than $k$. Thus equality of
   the $L_a$ sums implies a weight difference of less than $h_a/4$.
2. If $H_a(X)=H_a(Z)$, the difference of $L_a$ sums is a multiple
   of $Q$. Every nonzero difference then has the correct sign.
3. The vectors $(H_a(X_j))_{a<r}$ distinguish all targets. Indeed,
   for $j<l$ choose a largest $h_a$ among their intervening gaps.
   Their weight difference lies between $h_a$ and $2(r-1)h_a$.
   The difference $L_a(X_l)-L_a(X_j)$ lies strictly between $0$
   and $Q$, so their $H_a$ sums differ.

Process the $r-1$ gaps in decreasing order of $h_a$, taking the
smaller index first in a tie. Starting with $[1,r]$, at step $a$
cut the current interval containing positions $a,a+1$ between them.
The intervals just before this cut are the consecutive groups defined
by all previous cuts.

Before each cut record an offset for **every** position $j$. If its
current interval is $[l,u]$, the offset is
$$
                    t_{a,j}=L_a(X_j)-L_a(X_l).
$$
This applies even to an interval that will not be split at this step.
Every gap in every current interval has scale at most $h_a$, so
the offsets have absolute value less than $Q$ by fact 1 and the
bound $w(X_u)-w(X_l)<2(r-1)h_a$.

Group the runs by their $h_a$, the $H_a(X_j)$ for all gaps and
targets, and all the step offsets. The $h_a$ already specify the
splits. Each $H_a(X_j)$ has at most $kQ$ possible values and each
offset at most $2Q$. Hence at most $P_r(k)$ classes occur. Retain
one class of size $m\ge g_r(k)/P_r(k)$.

## 2. Weights for many copies

Take $t$ copies of the ordinary atoms and $r$ extra atoms called
markers, one for each position $j$ in the run. For each ordered
$t$-tuple of retained runs, form $r$ targets $T_j$ by taking
$X_j$ in every corresponding copy, together with marker $j$.
The $T_j$ are pairwise disjoint.

Give the atoms a list of integer coordinates, comparing subset sums
lexicographically. All entries below depend only on the retained
class, never on which tuple has been chosen. When a row is specified
per copy, repeat it once for each copy with ordinary coefficients
zero on the other copies.

1. Count the number of markers.
2. For every gap $a$ use a row $H_a$ per copy. Give marker $j$
   entry $-H_a(X_j)$ in this row.
3. For each gap $a$ in the specified order use a row $L_a$ per
   copy. Give marker $j$ entry $-t_{a,j}$. Immediately after those
   rows add a row on markers alone, giving marker $j$ the bit
   $\mathbf1_{j>a}$.
4. Use the original weight row $w$ per copy, zero on markers.
   Finally append the individual indicator coordinates of every
   atom to break any ties.

These rows give positive integer weights in a sufficiently large
radix. For example take one plus the maximum row sum of absolute
entries. All later rows together then affect a comparison by less
than one unit of the first differing row. Each atom's first nonzero
entry is positive, including for the markers.

The targets tie in the first two steps. At each cut the targets
in **each** current interval tie on the new $L_a$ rows because of
the offsets. The new marker bit separates exactly the two parts
of the interval being split. Inductively the targets are ordered
as required, with a common prefix in each unresolved interval.

## 3. No rival can intervene

Consider any subset whose position lies in the closed interval
from $T_1$ to $T_r$. It has one marker $j$ and matches the target
values in all the $H_a$ rows. In each copy its ordinary subset
$Z$ therefore satisfies $H_a(Z)=H_a(X_j)$ for all $a$. By fact 3
and consecutivity in the original run it is either $X_j$, strictly
below $X_1$, or strictly above $X_r$ in that copy.

At the first split all targets still tie on the $L_a$ rows, so
the rival must match them as well. If $j\le a$ then no copy can
have $Z$ above $X_r$, since $w(X_r)-w(X_j)\ge h_a$ and fact 1
would fail. If $j>a$ then no copy can have $Z$ below $X_1$.

Suppose first that $j$ lies to the left of this first cut.
As long as $j$ and $1$ belong to the same interval, the rival
must continue to match $T_1$ in all rounded rows. Indeed assume
that it matches through the previous step. For the next gap $a$,
the targets $T_j$ and $T_1$ still agree on the new $L_a$ rows,
even if the cut will be in a different interval. In every copy
the rival's new row is at most the target value by fact 2, since
$Z=X_j$ or $Z$ is below $X_1$. A strict decrease would put the
rival below $T_1$. Thus all these rows must tie. Unless the new
cut separates $j$ and $1$, their marker bits coincide too,
which completes the induction.

If $j>1$, at the first cut separating $j$ from $1$ we have
$w(X_j)-w(X_1)\ge h_a$ in every copy. By the equalities just
proved and fact 1 no $Z$ below $X_1$ remains possible. The rival
is exactly $T_j$. If $j=1$ all cut rows tie, and the original
weight rows finally exclude every strict decrease.

On the right use the reverse inequalities against $T_r$.
Any strict increase while $j$ and $r$ are still together would
put the rival above $T_r$. At the first separating cut the
distance to $X_r$ excludes all larger outsiders. If $j=r$
the original weight rows exclude them. This proves consecutivity.

## 4. Consequences and checks

The tuple is determined by $T_1$, since in each copy its first subset
identifies the original run. Thus we have $m^t$ distinct runs,
giving the first inequality in (1). The maximum is nondecreasing
in the number of atoms by adjoining a sufficiently large weight.
For fixed $k$ take $t=\lfloor(n-r)/k\rfloor$ and let $n$ tend to
infinity. This gives
$$
 \liminf_n g_r(n)^{1/n}\ge (g_r(k)/P_r(k))^{1/k}.
$$
Since $P_r(k)^{1/k}\to1$ for fixed $r$, taking a limsup in $k$
proves existence of the limit and the second inequality in (1).

The same statement holds if one instead prescribes any fixed list
of conditions of the form $\gcd(d_j:j\in S)=1$ or
$\gcd(d_j:j\in S)>1$ on the positions, for $|S|\ge2$.
Indeed the ordering argument uses only consecutivity. Intersection
of the supports in $S$ for the lifted targets is the disjoint union
of the corresponding intersections in the ordinary copies. No
marker is shared. In particular one can impose coprimality only
between successive positions.

~~~sh
python3 -IB longlimit.py
~~~

The replay sorts all subset sums of each tested lift. It checks
306 strict input lists of increasing weights in $[1,11]$ on at
most four atoms, 1,861 lifted classes and 1,927 predicted starts.
It also checks a repeated class with two different original triples,
a six-position run with refinements at both ends, and three kinds of failures.
Omitting the residue rows permits a reversal by rounding. Keeping
the residue rows but omitting the later rounded rows allows an
outsider to precede an interior target.


In particular it is necessary here to align intervals even at a
cut **elsewhere**. For ordinary weights $2^{25}$ plus
$0,260,65796,65925,68356$ respectively, take the four singleton
targets on the first four atoms and two copies. After the middle
cut the next cut is on the left. Giving the right interval zero
offsets for this cut allows the subset with marker 3 and singleton
choices 3 and 5 in the two copies to lie strictly between $T_3$
and $T_4$. The replay rejects that change on two examples.
