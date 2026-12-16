# From a prime core to every sufficiently large even order

**Proposed theorem.** For all sufficiently large even $n$, give each
of the paths $P_1,\ldots,P_n$ an arbitrary prescribed root. They have
an edge partition packing in $K_n$ with distinct root labels.

Together with the [odd-order result](path-offsets.md) this gives an
asymptotic rooted path theorem. Neither the argument here nor the
[one-vertex extension](prime-even.md) specifies an effective cutoff.
The [small even orders](even.md) are a separate result.

We use a prime core, but we need a whole set of additional vertices.
Most paired paths take these vertices in the same order. A smaller
group has to visit them in varying orders. The key to completing the
packing is to control which occurrences of an old label come first
in this ordering. All powers, floors and comparisons below are for
sufficiently large orders. Round auxiliary size parameters down unless
otherwise indicated.

## 1. Parameters and the input from the prime proof

Take $p=2m+1$ prime with $r=n-p\sim n^{.54}$.
This is possible by [Baker, Harman and Pintz, Theorem 1](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1)
([journal](https://doi.org/10.1112/plms/83.3.532)), using their
interval $[X-X^{.525},X]$ at $X=n-n^{.54}$.
In particular $r$ is odd. Write $r=2t+1$.

Use old labels $\mathbb F_p$ and new labels $x_1,\ldots,x_r$.
Each old step class $\{g,-g\}$ gives one Hamilton cycle on the old
labels. Its traversal will be written
$$
                    V(j)=v+jg,\qquad j\bmod p .
$$
Call $v$ its anchor. Each traversal can have its own origin and
direction.

Here is the precise input we use from
[the prime extension proof](prime-even.md).

**Prime assignment lemma.** Suppose $h=m-O(p^{.98})$ step classes
are still free. There are $h$ requests with arbitrary distinct offsets
$\alpha_i,\beta_i$ within each request. Give the requests a common
pool of $2h$ allowed root labels and exclude $O(p^{.98})$ labels as
anchors. Then the remaining classes can be assigned bijectively with
signs and anchors so that $V_i(\alpha_i),V_i(\beta_i)$ exhaust the
root pool once and the $h$ anchors are distinct and allowed.

To check that version, start at §2 of the prime proof with the
unavailable steps, roots and anchors just specified. The only data
used about the ordinary pairs are that the root difference is a
nonzero multiple of the step and the anchor is at one of the two
affine positions in §1 there. Both follow from $\alpha_i\ne\beta_i$
in the prime field. In the flexible lists a fixed test loses at most
$O(p^{.98})=o(s)$ candidates to the initially excluded labels by
distinctness of the shifts. Each affine exclusion in the switches
still discards $o(p)$ choices in total. The root balance, two available
labels per unplaced request, is exact. In §§3–6 all the missing sets
are still $O(T)$ and $m-h=o(p/\log p)$. Thus the same estimates apply
without the special pair or the one-edge path used there.

## 2. Splitting the paths

Use **edge lengths** throughout. Put the paths of lengths $1$ through
$r-1$ on the new labels by the [odd theorem](path-offsets.md) at
order $r$, omitting its singleton. They can leave any one chosen new
label unused as a root by global relabeling. We will give that label
to a path of length $r$, called the spare path, and use an old
label for the actual singleton.

Pair the remaining lengths as
$$
                   i+r,\quad p-i+r,\qquad 1\le i\le m.
$$
Each pair uses one old cycle and $2r$ cross edges. A full tail from
an anchor $w_0=v$ is
$$
       w_0,x_{\pi_1},w_1,x_{\pi_2},w_2,\ldots,
                                w_{r-1},x_{\pi_r},w_r ,
$$
where $\pi$ permutes $1,\ldots,r$ and the $w_j$ are old labels.
The tail is attached at the end of an old arc at $v$. Its old
labels must be distinct and no $w_j$ with $j>0$ may occur on that arc.

### Ordinary pairs, $i>e=3r$

Use $L=i-r$. The short path starts at $V(L)$, goes backwards to
$V(0)$ and continues along a full tail with $\pi$ the identity.
The long path goes from $V(0)$ backwards to $V(L)$ along the
other arc. Write $a,b$ for the requested distances to the nearer
ends of the short and long paths. Choose those ends to be the starts
shown. Since $a\le(i+r)/2<L$, both roots are on the old cycle
at offsets
$$
                     \alpha_i=L-a,\qquad\beta_i=-b.
$$
They are distinct modulo $p$ since $0<L-a+b<p$.
For these pairs we need distinct anchors forming a set $A$ of
size $m-e$. We will assign their tail labels later.

### Exceptional pairs, $1\le i\le e$

In an unmodified pair put $L=i+r$. The short path is the arc
$V(0),\ldots,V(L)$. The long path goes forward from $V(L)$ to
$V(0)$ and takes a full tail. We specify $w_r=V(1)$.

Modify exactly $t$ of the pairs in $2r<i\le3r$, numbering them
$j=1,\ldots,t$. In modified pair $j$ put $L=i+r-1$, $Z_j=V(L)$.
The short path goes from $V(0)$ forward to $Z_j$ and then to
$x_{2j}$. The long path goes forward from $Z_j$ to $V(0)$ and takes
the tail **without** $w_r$, ending at $x_{\pi_r}=x_{2j+1}$.
Each pair still uses the right lengths, since in the modified case
the long length is $p-L+2r-1$.

Again choose the roots at their nearer distances from the starts
shown. They are distinct old labels. The short root lies strictly
before $V(L)$ and the long one strictly before reaching $V(0)$,
as $L=O(r)=o(p)$. The $r-1$ internal old labels of each tail must
belong to
$$
                         I_i=\{V(1),\ldots,V(L-1)\}.
$$
They must also avoid $w_r$ when that is present.

### Spare path

Use the sequence
$$
                  x_1,Z_1,x_3,Z_2,x_5,\ldots,Z_t,x_r,z_*
$$
with an additional old label $z_*$. This is a path of length $r$
when the old labels are distinct. Since the length is odd, reversing
it if necessary places its prescribed root on a new label. This
determines the spare root left by the packing on the new labels.

For each $x_j$ the exceptional and spare paths together use
$2e+1$ incident edges. Indeed the exceptional baseline is two per
pair. The modification numbered $k$ subtracts one at $x_{2k+1}$
and adds one at $x_{2k}$. The spare path contributes one at $x_1$,
two at all the other odd indices and none at even indices.

## 3. What the exceptional tails must achieve

Think of $x_1,\ldots,x_r$ as columns. A hit at an old label $y$
in column $j$ means that $y x_j$ is used by an exceptional pair
or the spare path. We will arrange

1. no repeated hit in a column at any label,
2. for each label with hits, their indices in **increasing numerical
   order** alternate parity, starting even for $y\in A$ and odd
   otherwise.

Then the ordinary tails can use a predetermined set of labels in
each position. Let $T_j$ be the hit labels in column $j$ and put
$$
           S_0=A,\qquad S_j=\mathbb F_p\setminus(S_{j-1}\cup T_j).
                                                               \tag{1}
$$
We have $S_{j-1}\cap T_j=\varnothing$. Indeed membership toggles
at each non-hit and stays out at a hit, so the alternating rule
is exactly what is needed. Inductively $|S_j|=m-e$ since
$|T_j|=2e+1$ and $p=2m+1$. Assign the labels $S_j$ bijectively to
the ordinary $w_j$'s. If these choices make each ordinary path
simple, they finish the construction, since the two sets on the
ordinary side of column $j$ fill exactly the complement of $T_j$.

We want $S_j$ close to $A$ for even $j$ and its complement for
odd $j$. The next steps enforce the two hit rules with this extra
property.

## 4. Preparing the exceptional rows

Use different prescribed step classes for the $e$ exceptional pairs.
In each choose any fixed sign. Their origins will be chosen shortly.
First decide which positions need special treatment.

In the exceptional tails place odd indices of $\pi$ in odd positions,
even indices in even positions. Put the odds in increasing order,
except that a modified row swaps its final odd with the required
$2j+1$. Regard the even slot between odd positions $2k-1,2k+1$
as slot $k$, $1\le k\le t$. Freeze each even slot adjacent to a
swapped position, at its natural value $2k$. There are at most
three frozen slots per modified row. They account for at most six
of the internal old labels, one on either side of a frozen even slot.

An internal old label between two new vertices has two hit indices.
Call its required color **in** if the smaller is even, **out** if
the smaller is odd. Here and below the colors indicate membership
in $A$. Each of the at most six frozen positions gets a private
marker label from $I_i$, of the required color. Choose the positions
in the interval by their offsets before setting the origin, avoiding
the old root positions. The modified intervals are long enough for
this. No other internal labels will use any of these markers.

Call the following labels terminals. Each exceptional $w_0$ is a
terminal, as is $w_r$ when present. Include each $Z_j$ and $z_*$.
Require all terminals distinct, of color out, and keep them out of
every internal position. Each then gets one odd hit except for
$Z_j$, whose hits are $2j-1,2j,2j+1$. This accounts also for
the spare path.

### Spreading the intervals

Call all root labels, terminals and markers just specified distinguished.
Reserve $z_*$ and a different old singleton label first. The singleton
is also distinguished. Within a row, a terminal can be a root too.
Require no other coincident distinguished labels, including across
different rows. Put $D=\lfloor p^{.18}\rfloor$. We can choose the
origins so that

* the intervals $I_i$ for $i\le D$ contain no distinguished labels
  from other rows or the two initially reserved ones,
* every $I_i$ contains $O(D)$ distinguished labels,
* every old label belongs to $O(D)$ exceptional intervals.

To see this, take the rows in increasing order. Choose each origin
uniformly subject to the distinctness conditions and to avoiding
earlier protected intervals ($i\le D$) with new distinguished labels.
For the first $D$ rows also keep the new interval off earlier
distinguished labels. These exclusions cost $O(e+Dr)=o(p)$ origins
at each step by translation. For a fixed label the conditional
probability to lie in the next interval is $O(r/p)$. For any fixed
arithmetic progression in the field of length at most $4r$, the
probability to get a distinguished label of that row in the
progression is likewise $O(r/p)$, since there are boundedly many
distinguished offsets per row. Both counts over the $e$ trials
are $O(D)$ simultaneously with high probability. Indeed for the
indicator sum the exponential moment at 1 is at most
$\exp(O(er/p))$ by iterated conditioning, and
$er/p=O(p^{.08})=o(D)$. Take a polynomial union bound. This covers
even the eventually selected intervals. Fix such choices.

The small intervals need every available label, or nearly so.
In an unmodified row with $i\le D$ there are exactly $i+r-2$
labels after excluding $w_r$ from $I_i$, at least $r-1$.
For the other rows we will impose a little more slack than the
$O(D)$ bound alone might give near $i=D$. Specifically the same
proof gives $O(p^{.14})$ distinguished labels and memberships
by using $p^{.14}$ in the exponential tail bound. Take this
strengthened estimate. Thus every row has room for all its
unfrozen internal positions even after excluding all terminals and
all markers. Root labels that are neither terminals nor markers
need not be excluded.

## 5. Choosing the ordinary cycles and anchors

First choose disjoint sets $P_{\rm in},P_{\rm out}$ avoiding the
distinguished labels, of size $(1+o(1))p^{.97}$ each, so that

* each $I_i$ contains at least $p^{.50}$ labels of each set,
* the complement of every arithmetic progression of length at most
  $m$ contains at least $p^{.95}$ labels of each set.

Choose the type of each nondistinguished label independently, giving
each set probability $p^{-.03}$. The exceptional intervals have
$\Omega(r)$ nondistinguished labels and the complements in the
second test have $\Omega(p)$. Binomial concentration and a polynomial
union bound give the claims. The first test reserves room for both
colors in every exceptional interval. The second will ensure many
choices for every ordinary row.

Prescribe the anchors in $P_{\rm in}$ and the in-markers to distinct
ordinary requests with $i\le p^{.98}$. Forbid the anchors in
$P_{\rm out}$, the out-markers and every terminal. These conditions
are consistent by §4. Assign each prescribed anchor its own fresh
step class. We can do this greedily, choosing a uniform allowable
signed step and keeping both roots off previously used roots, the
singleton and all future prescribed anchors. A zero offset gives
the current anchor itself, which is free as a root by the previous
choices and the avoidance of distinguished roots in the prescribed
set. The nonzero offsets and fresh-step conditions exclude
$O(p^{.97})=o(p)$ steps per choice.

Moreover we can ensure that **every label** avoids the entire old
short arc $\{V(0),\ldots,V(i-r)\}$ of at least half these prescribed
rows. In fact, except for at most one row anchored there, the
conditional probability of a given label on such an arc is
$O(p^{-.02})$ since $i\le p^{.98}$. The same exponential moment
argument as in §4 applies. Fix successful choices.

The remaining requests meet the prime assignment lemma of §1, with
two remaining root labels per request. Exclude all occupied anchors
and the forbidden sets. Thus we obtain the ordinary cycles, anchors
$A$ and root assignments. They respect all the specified colors.

## 6. Filling the internal exceptional positions

The unfrozen even slots are arranged in consecutive runs, with
at most four runs per row. Split each run into consecutive blocks
of at most $b_0=\lfloor p^{.10}\rfloor$ slots by taking full blocks
and a possible remainder. Permute even indices within each block
only. Each internal position attached to a block is between opposite
parities, and the distance between its hit indices is at most $2b_0$.
The two labels adjacent to a frozen slot have already been assigned.

### Controlling how many labels of each color are needed

In a block of size $b$ use a permutation $\sigma$ of $1,\ldots,b$
for the even indices relative to their natural order. A slot $k$
has increasing odd neighbors at their natural values because slots
adjacent to swaps were frozen. Its two labels require zero, one or
two out-colors as $\sigma(k)<k,\ \sigma(k)=k,\ \sigma(k)>k$,
respectively. Thus the out-count in the block is $b$ plus the
number of excedances minus the number of deficiencies.

For $b\ge2$ we can realize every integer from $2$ through $2b-2$.
A forward cyclic shift by one on the first $l$ entries, keeping
the rest fixed, gives bias $l-2$ for $2\le l\le b$. The inverse gives
the negative bias. A singleton block gives one of each color.
There are $O(r/b_0+1)=O(p^{.44})$ blocks. Thus if $H$ unfrozen
internal positions are required in this row, every out-count between
$O(p^{.44})$ and $H-O(p^{.44})$ is achievable, in the sense that
the missing initial and final intervals each have size $O(p^{.44})$.

Exclude all terminals and markers from the internal candidate pool.
It still has at least $H$ labels, of which at least $p^{.50}$ are of
each color, by §§4–5. Choose $H$ of them with at least
$\lfloor p^{.49}\rfloor$ of each color. Set the block permutations
to give exactly these color counts. Thus we have to assign, for
each row and each color, a known set of labels bijectively to a
known set of positions. We do not yet know which labels go to
which positions.

### Keeping hit intervals disjoint

For each unfrozen position take the closed numerical interval
between its two hit indices. We require that intervals using the
same label in different rows be disjoint. This suffices for the
alternating rule. Indeed all occurrences of such a label are pairs
of opposite parities with the same starting parity. Frozen markers
and terminals have already been treated separately.

Use independent uniform bijections for the row-color sets. For each
common label and each pair of positions with overlapping intervals
in two rows, make a bad event specifying that label at both
positions. Its probability is $O(p^{-.98})$. Join events as
neighbors if they involve the same position or use the same label
in the same row. The maximum number of neighbors is
$$
                        O(r D b_0)=O(p^{.82}).
$$
For a given position there are $O(r)$ possible labels, each in
$O(D)$ rows. In each such row $O(b_0)$ positions can overlap this
interval, since their lengths are bounded by $2b_0$ and each
numerical index occurs at most twice in a row. For a specified
row-label assignment without the position chosen, start instead
by counting $O(r)$ possible positions.

Here is the short local lemma argument for these bijections.
Conditioning on avoidance of any set of non-neighbors cannot
increase the probability of one event. From an assignment exhibiting
the event and avoiding the specified non-neighbors, swap each of its
two labels with an arbitrary position in its own bijection. This
preserves avoidance, since every changed assignment involves a
specified position or the specified label in that row. The operation
is injective on the initial assignment together with the choices of
the two new positions, since both can be read off from the label's
locations in the two output rows. Counting proves the conditional
bound.

Write $q$ for the maximum event probability and $d$ for the maximum
number of neighbors. For large $p$, $(1-2q)^d\ge1/2$. By induction
on the conditioning set, given avoidance of any other events the
conditional probability of one event is at most $2q$. Indeed first
condition on the non-neighbors, then divide by the conditional
probability of avoiding the at most $d$ neighbors, which by the
induction and the chain rule is at least $(1-2q)^d$. If there are
no neighbors use the previous bound directly. All conditioning
probabilities remain positive by the same induction. Thus avoiding
all events is possible.

This completes the exceptional tails and ensures both rules of §3.

## 7. Hall's theorem for the ordinary tails

Let $A_j=A$ for even $j$ and $A_j=\mathbb F_p\setminus A$ for odd
$j$. Then
$$
                    |S_j\mathbin{\triangle} A_j|=O(e b_0).
$$
Indeed each hit toggles the discrepancy with the baseline $A_j$,
by (1). Terminals and frozen marker labels account for $O(e)$.
All other hits come in disjoint intervals for each label, so can
give a discrepancy at step $j$ only when the interval contains $j$.
There are $O(e b_0)$ such intervals by the length bound and the
number of incidences at each numerical index.

Fill ordinary positions in increasing $j=1,\ldots,r$. At this step
join an ordinary row $i$ to a label $y\in S_j$ if it is outside
the row's old short arc and has not previously been used in
that row of the tail. Both sides have $m-e$ elements. All degrees
are at least $p^{.94}$ for large $p$.

* For a row, the arc has at most $m$ labels. At least $p^{.95}$
  labels of the appropriate protected color avoid the arc, by §5.
  The discrepancy costs $O(e b_0)$ and earlier choices at most $r$.
* For a label, at least half the prescribed rows of §5 avoid it in
  their arc. Earlier tail positions can exclude at most $r$ rows
  since each earlier column used the label at most once.

It remains to rule out two large opposite sets without an edge.
Suppose $I$ is a set of rows and $B$ a set of labels, each of size
at least $p^{.94}$, with no edges between them. In every such row
its old short arc $P_i$ contains at least $|B|-r$ members of $B$.
Since $|P_i|\le m$, this gives
$$
        \left||B\cap P_i|-|B|\,|P_i|/p\right|\ge |B|/3.
$$
But these progressions have distinct signed steps $g_i$. For any
such family of progressions,
$$
 \sum_{i\in I}
        \left||B\cap P_i|-|B|\,|P_i|/p\right|^2
                 \le O(p|B|\log^2 p).
$$
To see this put $\widehat B(a)=\sum_{x\in B}\exp(2\pi iax/p)$.
Fourier inversion and the geometric sum on $P_i$ bound the individual
absolute discrepancy by
$$
            O(1)\sum_{k\ne0}\frac{|\widehat B(k/g_i)|}{\|k\|},
$$
where $\|k\|$ is the least absolute representative distance from zero.
Apply Cauchy–Schwarz with weights $1/\|k\|$ and sum over $i$.
For each $k$ the frequencies $k/g_i$ are distinct, so Parseval
bounds their sum of squares by $p|B|$. This proves the inequality.
It would give $|I|\,|B|=O(p\log^2 p)$, a contradiction.

A violation of Hall's condition would give opposite sets without
an edge whose sizes sum to more than $m-e$. Both would have to be
larger than the minimum degree, so this is impossible. Take a
perfect matching and continue to the next position.

The assignments complete all tails. Equation (1) covers every cross
edge exactly once. The old arcs exhaust the prime cycles, the paths
on the new labels exhaust their clique, and the spare path and
singleton have the required unused roots. This proves the claim.

## 8. How many layouts?

The same proof gives a collection of at most $6.29^n$ layouts
supporting every profile at every sufficiently large even order.
Consequently [the odd bound](odd-portfolio.md) gives a common upper
bound $6.34^n$ at all sufficiently large orders. The [entropy
obstruction](layouts.md) gives the lower exponential rate $e/2$.
The [sharper count](rooted-layouts.md) and [odd adaptation](odd-tails.md)
lower the common upper bound to $2.627^n$.

We explain why counting still works with the arbitrary labels and
dummy slots. Use the notation of §§3–6 of
[the prime assignment argument](prime-even.md) locally in this
paragraph and the next three. Set
$$
 C_0=\frac1{(3/4-t)(1-t)^2},\qquad
 C_1=\frac1{(1/4+t)(1-t)},\qquad t=\frac L{2M}.
$$
Here $L$ is the number of tied requests in the main greedy stage.
For any given **physical move**, specifying the request, signed step
and origin, the sum of its weights over possible slots is at most
$(1+o(1))C_j/(2p)$ for untied ($j=0$) or tied ($j=1$) requests.
This follows from the preliminary weights, the uniformly small
normalization and correction, and $\sum_z\pi_z=1$ when needed.

The combined cost satisfies
$$
       C_0^{1-2t} C_1^{2t}\le (1-2t)C_0+2t C_1\le4.
$$
For the second inequality put $t=x/(2(1+x))$ for $x\ge0$.
Subtract the sum from 4 and multiply by
$(3+x)(2+x)^2(1+3x)$. The result is
$32+80x+16x^2+4x^2(x-1)^2$. Use continuity at $t=1/2$.

The high-probability histories in that argument have total available
weight $(1+o(1))M(1-j/M)^3(1-j/B)$ at step $j$, where $B$ is the
number of slots. Bound the probability of a specified physical
history by the product of the move upper bounds divided by these
lower bounds. This is valid even summing over unobserved slot
choices, since the same conditional bound holds after every good
prefix. Each request occurs at most once, and $C_0,C_1\ge1$, so
the product of cost factors is at most $4^M$. Counting and
forgetting the order as in
[§7 of the even-profile proof](even-portfolio.md) gives, for each
good assignment of step classes, at least
$$
          (2p)^M
          \exp\!\big(-2M-M\log4-B F(M/B)-o(p)\big)
$$
physical completions. Here $F(q)=q+(1-q)\log(1-q)$. The last
$o(p/\log p)$ unplaced requests, and the multiplicity from choosing
their identities, cost $\exp(o(p))$ factors. Choose one feasible
slot realization before completing each physical history.
Since $M/B\le4/5$, the increasing function
$F(q)/q=\int_0^1-\log(1-qx)\,dx$ is at most $1-(\log5)/4$
at this ratio.

Return now to the notation of this note. Sample a uniform step
permutation on all $m$ rows and independent uniform signs and origins.
For a given target profile, fixing all exceptional rows, prescribed
anchors with their steps, and preparatory steps in the prime
assignment lemma costs $\exp(-o(n))$, since their combined number
is $o(n/\log n)$. The remaining step permutation is good with
high probability. Dividing the preceding count by $(2p)^m$
and using $M\sim n/2$ gives probability at least
$$
       \exp\!\left(-n\left[1+\tfrac12\log4+
                    \tfrac12(1-(\log5)/4)\right]-o(n)\right).
$$
Every sample counted here has distinct ordinary anchors. That event
by itself has probability $(p)_{m-e}/p^{m-e}=\exp(-n F(1/2)+o(n))$,
using falling factorials. Condition the sampling law on it.

There is a single rule for turning a sample into a layout independently
of the profile. Fix the modified row indices in advance. Complete the
old arcs by **any** valid exceptional and ordinary tails of the
specified forms, with the spare path as in §2. One can use exhaustive
search, discarding samples that have no such completion. The
prescribed roots of all paired paths have fixed old positions on
their arcs in our successful samples, independent of the choice
of tails. Independently guess the small profile on the new clique
and the spare root position, at cost $\exp(-O(r\log r))$. Use the
odd theorem on the clique with the required unused new root label.
Thus conditioning and simplifying the exponent gives coverage
probability for every profile at least
$$
        \exp\big(-n(1+\tfrac32\log 2-\tfrac18\log5)-o(n)\big).
$$
Since $\exp(1+\tfrac32\log 2-\tfrac18\log5)<6.29$, the union
bound of [§6 of the prime counting proof](portfolio.md) proves
the collection claim.

## Finite controls

Run `python3 -IB tails.py` beside [walecki.py](walecki.py).
The [checker](tails.py) exhausts 21,844 parity patterns through
13 columns and tests 4,032 cyclic-shift choices for the block
count. It constructs six complete decompositions at orders
116, 216, 404, 628, 922 and 1,226. These use respectively
3, 5, 7, 9, 11 and 13 new vertices. It checks root labels, every
edge, the modified paths and the set recurrence (1). The largest
example uses an internal exceptional label beyond its first occurrence
151 times in total.

These finite examples exercise the assembly with selected roots.
They use direct assignment on the arcs and choose the ordinary
root positions in the course of the construction. They do not
test arbitrary profiles or give a cutoff for the theorem.
