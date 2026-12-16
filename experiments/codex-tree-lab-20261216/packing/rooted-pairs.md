# Choose the anchored path separately in each pair

Give every path $P_1,\ldots,P_{2m}$ a prescribed root. Pair
$$
          P_{2h+1}\quad\text{with}\quad P_{2m-2h},
          \qquad 1\le h<m.
$$
These pairs leave out the singleton and the spanning path.

**Endpoint theorem.** Suppose at least one path of each pair has
its root at an endpoint. The choice of path may change from one
pair to the next. There is a [rooted packing](rooted.md) into
$K_{2m}$ under either of these conditions.

1. The spanning path has an endpoint root.
2. Every odd-order path other than the singleton has its root away
   from its center. The spanning root can now be **anywhere**.

The other root in each pair can vary independently subject to the
stated conditions. Up to path reversal, part 1 gives $m^{m-1}$ lists.
Indeed a pair allows $(h+1)+(m-h)-1=m$ choices. Part 2 removes
one choice per pair and allows $m$ spanning roots. Their union
has $m^{m-1}+(m-1)^m$ lists.

**Common position theorem.** Take $1\le p\le m$.
Suppose one member of each pair and the spanning path have their
roots $p-1$ edges from an end. This also suffices. For any pair
one may use distance $2m-p$ instead, when it fits. Moreover
the spanning root can be arbitrary if $2p\ne m+1$ and
$$
 t=\left\lfloor \frac{\min(p-1,m-p)}2\right\rfloor,
 \qquad t(t+1)/2\ge m-1 .
$$
For example, at $m=40$ we may take $p=19$. The small even orders
then give enough choices to accommodate any spanning root.

This extends the [one-parity construction](rooted-even.md) by
allowing switches between parities across rows. That construction
also gives families where the spanning root is unrestricted.
The statements here leave arbitrary even-order lists open.

## 1. Two sets of distinct classes

The case $m=1$ is immediate. Use the
[signed Walecki paths](rooted-lifts.md) after deleting $\infty$.
There are two copies of every class in $\mathbb Z_m$. Row $i$ runs
through
$$
      i+b_1,\ldots,i+b_m,\ i+b_m,\ldots,i+b_1,\qquad
      b_j=(-1)^{j+1}\lfloor j/2\rfloor\pmod m .
$$
We count positions from 1. At position $u$ the **displacement**
from $i$ is $b_{f(u)}$, where $f(u)=\min(u,2m+1-u)$.

Each pair uses one row, cut after $2h$ edges. Put its designated
root, called the anchor, at position $p$ or $2m+1-p$ from the
outer end of its own fragment. Its physical position in the full
row is also $p$ or $2m+1-p$.
Reverse the other fragment as needed. If the anchor is exactly
at the cut and the other root is an endpoint, put the other root
at its outer end. Call the other root's displacement $D_h$.
Set $p=1$ in the endpoint theorem.

Assign distinct rows $i_h$ so the other roots have distinct classes
$i_h+D_h$. Use row index $h=0$ for the spanning path. If its
root can be an anchor, add a dummy displacement $D_0$ making
$\sum D_h=0$ modulo $m$. Otherwise take $D_0$ to be the actual
spanning root's displacement. In this case we must choose the
$D_h$ for $h>0$ so their sum is $-D_0$. In both cases the
[Hall assignment](path-offsets.md) gives the rows. Anchors have
distinct classes automatically, since all have displacement $b_p$.

Give every anchor sign 0 and all other roots sign 1. The singleton
takes the unused label. We must realize these signs and ensure the
required sum.

## 2. When the signs can be lifted

Use the [independent edge switches](rooted-lifts.md). Each unordered
class edge occurs twice in the first halves of the rows. Its sign
changes on these two occurrences must be complementary. This leaves
one binary variable per class edge. Reverse halves use the opposite
signs.

For each pair let $q$ be the folded position of the other root.
If $q=p$, the roots are the distinct reflected positions and
automatically have opposite signs. Otherwise on the interval
between $p$ and $q$ of the first half require the sum of sign
changes to be 1 for roots physically in the same half and 0
for roots in opposite halves. We can then set the initial sign of
the row to obtain both prescribed signs. The spanning row needs
no interval.

**Even $m$.** An edge in row $i$ is repeated only in its reversed
class path at $i+m/2$. Two nonempty intervals there can have the
same edge set only when both have $q=m+1-p$, since the two anchors
are at reflected positions in the common path. Call this a mirror
hit. The length of such an interval is odd, so complementary edge
changes give opposite interval sums. We therefore allow **one
mirror hit of each type**, same half or opposite halves. If both
occur on reverse rows, their equations agree after substituting
the complementary variables. Deleting one copy of any such equation
leaves an independent system.

For a dummy spanning displacement we can avoid all but one hit.
Reversing the variable path gives two different folded positions
unless its root is central. Indeed distinct physical choices
would have to add to $2m+1$ to fold together, whereas their sum
is $2h+2$ on the left and $2m+2h+1$ on the right. A centered root
has folded position $h+1$, giving at most one forced hit. The cut
restriction above can force $q=1$ only in the pair with a member
of order $p$, and a centered root never has $q=1$. These sources
of a forced mirror hit cannot coexist since the cut situation
can give a hit only for $m+1-p=1$.

**Odd $m$.** The equations are independent for $2p\ne m+1$.
Suppose a nonempty collection of intervals uses every class edge
twice or never. Order the rows in steps of $1/2$ modulo $m$.
Take a maximal consecutive segment of selected rows, which exists
because the spanning row is absent. This segment is itself closed,
since repetitions only link neighbors. In the segment the set of
anchor classes must equal the set of other root classes. Indeed
summing interval boundaries modulo two gives zero, and each set
is individually without repetitions.

The first interval in the segment cannot contain any odd-position
edge, which would need the preceding row. It is therefore a single
even edge $e$ with $p=e$ or $e+1$. This is repeated as edge $m-e$
in the next row and must be its only odd-position edge. Since
the next interval also meets position $p$, we have $m-e=e\pm1$.
The other root in the first row differs in class from its anchor
by $e$ if $p=e$ and by $-e$ if $p=e+1$. With $2p\ne m+1$ the
difference in either case is $-1/2$ modulo $m$. This is the
anchor class of the absent predecessor, a contradiction.

This proves part 1 and the common position claim with the spanning
anchor except when $2p=m+1$, treated in Section 4. For the
unrestricted spanning variant consider the even orders $2j$,
$1\le j\le t$. These paths are too short for the anchor, and
their mates have their anchors strictly before the cut. The variable folded positions are at most $2t\le m-p$, so
neither choice creates a mirror hit. The two displacements differ
by $j$ up to sign, as in the next section. Their sums cover a
translate of every integer from 0 to $t(t+1)/2$, as required.

## 3. Paying for an arbitrary spanning root

Now take part 2 of the endpoint theorem. The anchor can never be at
the cut. If both paths have endpoint roots, use the left anchor.
The other root has two choices with displacements differing up
to sign by a number $u_h$ satisfying $1\le u_h\le h$.

* For a right variable root, let $2v$ be its even distance to one
  end of its path. Then $0\le v\le m-h-1$. Positions $2m-2v$
  and $2h+1+2v$ give $v$ and $v+h$. Take $u_h=h$.
* For a left variable root, let $d<h$ be its shorter distance to
  an end. Its two distances from the left outer end are $d$ and
  $2h-d$. They have the same parity, so the displacements differ
  by $\pm(h-d)$. Take $u_h=h-d$.

For odd $m$ these optional increments already give every residue.
The subset sums of $u_1,\ldots,u_j$ fill $[0,\sum_{h\le j}u_h]$
by induction since $u_j\le j$. We can start with the lower
displacement in each pair of options, using integer representatives
differing by $u_h$.

For even $m=2r$, a mirror hit now means folded position $m$,
or displacement $r$. In a row where this can happen use its
other choice as the baseline. The table gives the optional
increment from baseline to hit, modulo $m$.

| Variable root | Condition | Same half as anchor | Opposite halves |
|---|---|---|---|
| Right | $v=r$ | $-h$ | |
| Right | $v+h=r$ | | $h$ |
| Left | $2h-d=m$ | $m-h$ | |
| Left | $2h-d=m-1$ | | $h+1-m$ |

For instance the last line moves the left root to physical position
$m$, changing its displacement by $-(h-d)$. The table exhausts
the hits since $d<h<m$.

Let $A,B$ contain 0 and the respective columns of increments for
the rows present. We may add one element of each set. Within
each column the increments are nonzero and distinct. In the first
column they are $-h$ modulo $m$. In the second they are $h$ for
$h\le r$ and $h+1$ for $h\ge r$, using at most one entry per
row. For all remaining rows choose either baseline and retain
the other option as an increment $w_h=\pm u_h$.

We claim the set
$$
           S=A+B+\sum_{\text{remaining }h}\{0,w_h\}
$$
is all of $\mathbb Z_m$. Suppose otherwise. Quotient by the
subgroup of translations fixing $S$ and write $q>1$ for the
order of the quotient. Bars denote images modulo $q$. The image
of $S$ now has no nonzero period. Starting with $\bar A$, each
optional nonzero $\bar w_h$ increases the size by at least one.
Otherwise there would be a period that would persist through
the remaining additions, including $\bar B$.

When $q=m$, the two initial sizes $|A|+|B|$ plus the number
of remaining rows total $m+1$. When $q<m$, use just the rows
$1\le h<q$. We have $q\le r$, so the only possible hits in
these rows are right variable hits. Within each column their
increments remain distinct and nonzero modulo $q$. Every
remaining row in this range also contributes a nonzero
$\bar w_h$ since $u_h\le h<q$. Thus in either case the set
grown from $\bar A$ and the set $\bar B$ have sizes summing to
at least $q+1$. Their sum covers every residue by pigeonhole.
This contradicts the choice of quotient and proves the theorem.

## 4. A different projected order for a central anchor

It remains to justify the common position theorem when $m=2r+1$
and $p=r+1$. The small cases $m=3,5$ are included in the
[finite check](even.md). Here is a construction for $m\ge7$.

Replace $b_1,\ldots,b_m$ by a permutation of $\mathbb Z_m$ with
two properties.

* Each circular difference $1,\ldots,r$ occurs exactly twice
  between consecutive entries.
* The three entries centered on position $p$ occur elsewhere in
  the list, translated by a unit $d$ modulo $m$, possibly reversed.

Use every translate of this permutation as before. The first
property ensures that each unordered class edge occurs twice.
The first and last classes of the rows each run over all classes,
so the signed construction still works. For the second property,
observe that every nonempty interval meeting position $p$ uses
an edge whose other occurrence is in the row translated by $-d$.
A dependence would have to include every row, since $d$ is a unit.
The spanning row is absent. This proves independence, and the Hall
assignment works as before with a dummy displacement.

For $m=7,9,11$ respectively take the following lists. The translated
triple ends at the last entry.

~~~text
0 1 2 5 3 6 4
0 1 2 5 7 3 6 8 4
0 1 2 4 7 3 8 6 9 5 10
~~~

For $r\ge6$, first build a permutation $G=(g_0,\ldots,g_{r-1})$
of $0,\ldots,r-1$ beginning $r-2,0,r-1$ whose absolute consecutive
differences are $1,\ldots,r-1$ in some order. Use the following
base cases, including size five for the recursion.

~~~text
 5   3 0 4 2 1
 6   4 0 5 2 1 3
 7   5 0 6 2 3 1 4
 8   6 0 7 2 5 1 3 4
 9   7 0 8 2 6 1 4 3 5
10   8 0 9 2 7 1 5 4 6 3
~~~

Above size ten prefix $r-2,0,r-1,2,r-3,1$ to the size $r-6$
list translated by 3. The prefix and the joining edge contribute
exactly the six differences from $r-6$ to $r-1$.

Put $H=G+r$. Use the following order on the $2r+1$ classes.
$
 h_2,\ldots,h_{r-1},\
 g_{r-1},\ldots,g_0,\ 2r,\ h_1,h_0 .
$
Only one consecutive edge of $H$ is absent, namely
$h_1h_2$ of length $r-1$.
The three joins $h_{r-1}g_{r-1}$, $g_0(2r)$ and $(2r)h_1$
contribute $r,r-1,r$. Thus every circular difference occurs
twice. The central triple is centered at $g_{r-3}$ and has a
reversed translate centered at $h_{r-3}$. The translation $r$
is a unit modulo $2r+1$. This proves both properties.

## 5. Constructor and replay

Run `python3 -IB rooted_pairs.py` here with Python 3.9 or newer.
The [constructor](rooted_pairs.py) tracks the attainable sums and
the two mirror flags in quadratic time. It then uses Hall insertion
and the sign solver, also quadratic in word operations. The
[separate path verifier](walecki.py) checks all prescribed positions,
labels, path shapes and edges. To give it one list, use zero-based
root positions in increasing order of path size.

~~~sh
python3 -IB rooted_pairs.py 0 0 0 0 0 0 0 2 2 0 4 5
~~~

For this example both flags are necessary under the stated anchor
convention. A rule allowing just one mirror hit would miss it.
The default replay constructs all 25,216 endpoint-union lists through
order 12 up to reversal, checks all 823,543 noncentered pair profiles
at order 16 for reachability of every spanning displacement, and
constructs another 760 seeded examples through order 200. It also
checks all 309 small central cases at orders 6 and 10 and the two
translated-triple conditions for every odd $m$ from 7 to 301.
