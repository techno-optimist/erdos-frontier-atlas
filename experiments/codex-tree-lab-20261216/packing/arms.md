# Two edges beyond a star

**Consequence at order 19.** The [order-19 construction](leaves19.md)
works for every tree of order 17 with maximum degree at least 14.
This gives five choices for that tree. No other order is restricted,
and the existing search certificates need no extra records.

The key is to change the star *after* packing it. For one of the
shapes the missing label can change. For another we must allow
both exchanges to take place inside the same smaller tree.

Try [Borrow a leaf](swap.html) to switch between the original star and the four alternatives. A [separate calculation](branches19.md) handles a third edge away from the center.

## The local statement

Take $2m+1$ old labels, $m\ge8$, and a new label $x$. Suppose a star
centered at $x$ has as leaves all old labels except $w$. Suppose
trees of orders $3,5,\ldots,2m-1$ are packed edge-disjointly on the
old labels. Call them donors.

We can repartition the same edge union into trees of the same donor
shapes and **any** tree of order $2m+1$ with degree at least $2m-2$
at $x$. The labels used by a particular tree may change. All other
trees in the ambient packing are left untouched.

There are at most two edges away from $x$. With none we already
have the star. With one, or with two disjoint edges, each such edge
extends a separate spoke. Two adjacent edges form a three-vertex path.
It must attach to $x$ at just one vertex, either an end or the middle.
These give the remaining two shapes.

## A path of length three

Take both edges of the order-three donor. Write it as $a,b,c$ starting
with an end $a\ne w$. Retain $xa$ and use $x,a,b,c$ as the extended
arm. The new order-three donor will consist of two old spokes.

* If the path avoids $w$, give it $xb,xc$.
* If the path contains $w$, take the unique $h\in\{b,c\}$ different
  from $w$. Give the donor $xh,xs$ for any old $s$ outside the path.
  The large tree now uses $w$ and omits $s$.

In particular the donor need not avoid the missing label.

## One or two separate extensions

Consider donor leaf edges avoiding $w$, colored by the donor.
On such an edge $pb$ with leaf $b$, replace $b$ by $x$ in the donor,
trading $pb$ for $px$. This gives the arm $x,b,p$. Two disjoint
edges of distinct colors work independently, even if other vertices
of the two donors overlap.

At least four colors occur. A donor with no such edge is a star
centered at $w$. It contains $w$ because it has a leaf edge. A
vertex farthest from $w$ is a leaf and so must be at distance one.
At most three colors present would therefore require at least
$m-4$ stars at $w$, using degree at least
$(m-4)(m-3)>2m$. This already settles one extension.

### If no two colors give disjoint edges

Choose one edge of each present color. They are pairwise intersecting.
Four or more distinct pairwise intersecting edges have a common vertex
$y$. Indeed two meeting edges together with an edge avoiding their
shared vertex would form a triangle, whose three sides no fourth
distinct edge could meet. Every other eligible edge must also contain
$y$, since it must intersect at least three of the chosen spokes in
other colors.

Thus every donor leaf edge meets $w$ or $y$. A donor containing just
one of these labels is a star centered there. A donor containing both
consists of the path from $w$ to $y$ with extra leaves only at its
ends. Indeed a branch off that path ends at a leaf whose parent
must be $w$ or $y$, so the branch is just that leaf.

### Two exchanges inside one donor

Suppose a donor contains a path $b,p,d,c$ avoiding $w$ with $b$ a
leaf and $d$ of degree two. Replace $bp,dc$ by $px,xc$. The donor
is unchanged up to isomorphism. Its old vertex $d$ now takes the
role of the leaf $b$, and $x$ takes the old role of $d$. The new arms
are $x,b,p$ and $x,d,c$.

If a connecting path from $y$ to $w$ has length at least four, the
required configuration exists. When $y$ is a leaf take the first four
vertices starting at $y$. Otherwise take an extra leaf at $y$ followed
by the first three vertices starting at $y$.

If all connecting paths have length at most three, a donor of order
$i$ with such a path of length $k$ costs total degree
$i-k+1\ge i-2$ at $w,y$. A donor using just one of these labels
costs $i-1$. This forces total donor degree at those two labels
at least
$$
                 \sum_{j=1}^{m-1}(2j-1)=(m-1)^2>4m,
$$
which is impossible. This proves the two-extension claim.

The obstruction to the first attempt is real. In the local statement
at $m=8$ the donors can all be paths from $w$ to the same $y$.
Then every eligible leaf edge meets $y$. The checker below supplies
an explicit packing of this kind on the old labels.

## Two leaves at the end of one spoke

Here we need $xy,ya,yb$. Either of the following arrangements suffices.

1. A donor has a vertex $y$ of degree two with neighbors $a,b$, all
   three avoiding $w$. Replace $y$ by $x$ in the donor.
2. In two donors the same label $y$ is a leaf, with neighbors
   $a,b$ respectively and all three avoiding $w$. The neighbors are
   distinct by edge disjointness. Replace $y$ by $x$ in both donors.

In each case we have exchanged $xa,xb$ for $ya,yb$, keeping $xy$.
We show that these options cannot both fail.

In donor $i$ let $L_i$ be the number of leaves, $J_i$ the number
whose incident edges contain $w$, $D_i$ the number of degree-two
vertices and $d_i$ the degree at $w$ (zero if absent).
If option 2 fails then all leaf labels from edges avoiding $w$ are
distinct, so $\sum_i(L_i-J_i)\le2m$.

If option 1 fails, every degree-two vertex equals or neighbors $w$.
In particular
$$
                     2J_i+D_i\le 2d_i+1 .
$$
For $d_i=0$ both terms on the left vanish. For $d_i=1$, $w$
itself is a leaf and only its neighbor can have degree two, so
the left side is at most three. For $d_i\ge2$, at most $d_i-J_i$
neighbors can have degree two, and $w$ itself contributes at most
one more.

The degree sum in each tree gives $2L_i+D_i\ge i+2$, since every
other vertex has degree at least three. Combining the bounds yields
$$
 (m-1)(m+3)=\sum_i(i+2)\le\sum_i(2L_i+D_i)
      \le 4m+2\sum_i d_i+(m-1)\le 9m-1.
$$
This fails for $m\ge8$. At $m=8$ it would require $77\le71$.
This finishes the local proof.

## Application and checks

In either restoration of [the order-19 proof](leaves19.md), take
the old labels to be the embedded copy of $H_{17}$ and $w$ the
old label joined to $x$ by the restored nineteen-vertex tree.
All seven donors are confined to the old labels. The local statement
applies with $m=8$. All exchanged edges were already in the odd
host, so the packing of even orders is unaffected.

Run [the checker](arms.py) with `python3 -IB arms.py`. It exercises
the donor stars in the usual decomposition of $H_{17}$ for all
seventeen choices of $w$. It also checks two path examples on the
old labels where the different-color swap is impossible, one with
$y$ an end of the five-vertex path and one with $y$ next to the end.
These two examples use the general local statement and need not lie
in $H_{17}$.

Across 16,512 exchanges the checker compares the full edge union,
edge disjointness, donor isomorphism types and the target shape
rooted at $x$. The local proof handles arbitrary donor placements.
