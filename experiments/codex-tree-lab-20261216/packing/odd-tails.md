# How to use an even number of extra vertices

The [prime-core construction](tails.md) also gives its layout count
at every sufficiently large **odd** order. In particular the
[improved bound](rooted-layouts.md) of $2.627^n$ layouts suffices
for all root profiles at all sufficiently large orders.

Use the notation of the prime-core proof except that $r=n-p=2t$.
Pack lengths $1,\ldots,r-1$ on the new labels using the theorem of
that proof for sufficiently large **even** $r$. Keep the singleton
on the old labels, the cycles, the exceptional cutoff $e=3r$, and
the ordinary tails as before.

Separate profiles with at most $p^{.8}$ ordinary pairs in which the
roots are **not** both endpoints. There are only
$\exp(O((r+p^{.8})\log n))=\exp(o(n))$ such profiles, by encoding
the exceptional positions and all their choices, since endpoint
roots have only one orbit. Use one layout apiece from the
[all-odd theorem](path-offsets.md). In the sequel we can therefore
afford to set aside $O(r)$ ordinary pairs with at least one root
not an endpoint.

## Exceptional pairs and the spare path

For each $1\le j<t$ take one modified exceptional pair from the same
range $2r<i\le3r$ as before. Its short arc ends at $Z_j=V(L)$,
then takes the edge to $x_{2j+1}$. Its long path ends at $x_{2j}$
without $w_r$. Choose the remaining exceptional pairs and the spare
path of length $r$ as follows, with one extra old label $Y$.

* For a spare root at even distance from an endpoint use
  $$
                  x_1,Y,x_2,Z_1,x_4,Z_2,\ldots,Z_{t-1},x_{2t}.
  $$
  Use no other modifications.
* For a spare root at odd distance use
  $$
                  Z_t,x_2,Z_1,x_4,Z_2,\ldots,Z_{t-1},x_{2t},Y .
  $$
  Here modify one more pair, with $Z_t=V(L)$, appending $x_1$ to
  its short arc and ending the long path at $x_{2t}$ without $w_r$.

In both cases the spare root is new. Every column has $2e+1$ hits.
The even indices in the interior of the spare path each lose one
hit in the modifications. Each absent odd index gains one.
The spare path endpoints, when new, gain one hit directly.

Use odd indices in increasing order in every exceptional tail, and
put the even indices in the even positions. To meet a required
terminal $x_{2j}$ swap slot $j$ with the final slot $t$. Freeze
both slots, and always freeze the final slot even if there is no
swap. Every terminal $w_0$ thus hits column 1, requiring color out,
and every unmodified $w_r=V(1)$ hits column $2t$, requiring color in.
The labels $Z_j$, $j<t$, hit columns $2j,2j+1,2j+2$, requiring
color in. In the first case above $Y$ hits columns 1 and 2,
requiring color out. In the second case $Z_t$ hits 1 and 2
and $Y$ hits $2t$, requiring out and in respectively.

There is one internal position adjacent to the frozen final slot and
two adjacent to a frozen earlier slot. Choose private markers there
as in §4 of the prime-core proof. For an unmodified row
the final internal label, between $x_{2t-1}$ and $x_{2t}$, can be
any label of $I_i$ other than $w_r$ or a root. There is ample room
for this one marker even at $i=1$. For $i\le D$ reserving this label
uses one position and one candidate from that row and no candidate
from another protected row, as the spreading argument keeps the
protected intervals free of all other distinguished labels.
All remaining unfrozen slots have both natural odd neighbors.
Thus §6, including the color counts and the permutation argument,
goes through unchanged once we ensure the prescribed colors.

## An anchor that is already a root

Unlike in §5 there may now be in-terminals already spent as roots.
Handle all $O(r)$ in-terminals as prescribed anchors first, using
distinct ordinary rows set aside above. With nearer distances
$a,b$ use the usual short and long offsets $L-a,-b$ from the
anchor, $L=i-r$. If $b=0$ we have $a>0$, so instead use
$L-a,L$, reversing the long root choice. In both cases the offsets
are nonzero and distinct. Thus avoiding earlier roots, the singleton
and future prescribed anchors takes only $o(p)$ step exclusions even
for spent anchors. There is no restriction on the indices of these
$O(r)$ rows.

Apply §5 to the other prescribed anchors, still available as roots,
using small row indices as before. The new $O(r)$ prescriptions
cost a negligible number of choices and the spread estimate from
the small rows suffices by itself. All ordinary rows are now
handled as in the prime-core proof, including Hall's argument.

## Counting

Guess the spare profile together with the small-clique profile, so
that the modified rows and the spare form are determined before
the search for valid tails. This costs $\exp(o(n))$ as before.
Keep the orientations of the $O(r)$ set-aside rows fixed.
The counting proof in [the improved bound](rooted-layouts.md)
now applies with **even** ordinary indices in its §4, because the
long length $n-i$ is odd there. There are still $n/4+o(n)$ such
indices available. The alternate long root is on the same old arc
and the same codegree and multiplicity estimates apply.
All other sample choices and costs are unchanged. The additional
$\exp(o(n))$ layouts for the initially separated profiles do not
affect the exponential rate.

Run [the checker](odd_tails.py) with `python3 -IB odd_tails.py`.
It tests both spare forms, the terminal hit patterns, permutation
parity and column totals for $2\le t\le201$. It checks the changed
local rules only.
