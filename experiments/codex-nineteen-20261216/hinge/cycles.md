# The smaller stars can be forced into cycles

Write $H_n$ for the graph on $0,\ldots,n-1$ joining distinct labels of
sum less than $n$. Fix edge-disjoint placements of a red tree on $n$
vertices and a blue tree on $n-2$ vertices. For odd $n=2m+1$, ask for
a partition of the remaining edges into stars of sizes
$2,4,\ldots,n-5$, measured in edges.

Direct an edge between two star centres **from the centre of the star
using the edge**. If each star takes all remaining edges at its centre
when it is placed, every arrow points forward in the placement order.
A directed cycle rules out *every* such ordering.

**Claim.** For every odd $n\ge11$ there are fixed red and blue
placements with exactly $2^{q+1}$ smaller-star completions, where
$q=\lfloor(n-5)/6\rfloor$. In each completion the centres contain
$q$ vertex-disjoint directed triangles, the maximum possible for
$m-2$ centres. At order 19 this gives **eight completions, each with
two disjoint cycles**.

There is also an example at every such order where both upper trees are
spiders and each of the four completions contains a directed triangle.
The claim fixes the upper placements. Moving one of the upper trees
can change the answer.

## Why all the centres are distinct

Let $C$ be the set of centres in a completion. It covers the remaining
graph. Every five labels in $0,\ldots,m+1$ span at least nine edges in
$H_n$, since among those labels only the pair $m,m+1$ is missing.
The two trees together can supply at most eight edges on five vertices.
Hence $C$ contains at least $m-2$ of the $m+2$ labels. There are
exactly $m-2$ stars, proving the assertion. This extends the
[four-anchor observation](../fusion/cut/README.md) beyond clique
destinations.

## The first triangle

Start at $n=11$. Each row specifies the paths from one spider centre.

| Tree | First leg | Second leg | Third leg |
|---|---|---|---|
| Red | 1–6–4–2–5–3–7 | 1–9–0–10 | 1–8 |
| Blue | 2–6–3–4–5 | 2–7–1 | 2–8–0 |

The remaining edges form the triangle on $0,1,2$ and the edges
from 0 to $3,4,5,6,7$, from 1 to $3,4,5$, and from 2 to 3.
Both 0 and 1 must be centres because their degrees exceed three.
The third centre is either 2 or 3 to cover their common edge.
In either case the centres form a triangle and have exactly
$5,3,1$ neighbours outside the centres, respectively. These incident
edges force the stars to have sizes $6,4,2$ in that order. Each star
must take exactly one triangle edge. There are two possible directions
round the triangle, giving four completions overall.

## Add three stars and force another triangle

Suppose 0 and 1 belong to the blue tree. In the remaining graph their
degrees are $n-4,n-6$ and the other degrees are at most $n-8$.
This holds in the example. Let $u,v$ be the two labels missing from blue.
Move all old labels up by three into $H_{n+6}$. The old edges among
these shifted labels are exactly the edges they induced before the shift.

* In red, join each of 0, 1, 2 to 3, the shifted old zero. Add edges
  $(0,n+5),(1,n+4),(2,n+3)$.
* In blue, join each of 0, 1, 2 to 4, the shifted old one. Add edges
  $(1,n+3),(2,u+3),(2,v+3)$.

These are disjoint tree extensions. Each joins three new vertices to
an existing vertex and then attaches three fresh leaves. All new edges
have label sum less than $n+6$.

In the remaining graph the three new centres have degrees
$n+2,n,n-2$. Neither old 0 nor old 1 gains any remaining edge, and
every other old degree increases by at most three. The three largest
labels have degree at most three. Every vertex except the new centres
therefore has degree less than $n-3$. The degree and membership
hypotheses for the next step hold.

The new stars of sizes $n+1,n-1,n-3$ must use the three new centres
in order, by these degree bounds. Their total size $3n-3$ equals the
number of remaining edges incident to the triple. They must take all
of them. Again, each takes exactly one edge of the triangle.
Either cyclic direction works and leaves precisely the old problem
with extra isolated vertices. The number of completions doubles.

## Add one star

To reach any other odd order, move all old labels up by one into
$H_{n+2}$. Every new host edge is incident to 0. In red extend old 0
by the path through new 0 to $n+1$. In blue extend a leaf other
than old 0 through new 0 to a label formerly missing from blue.
Labels in these instructions referring to old vertices are shifted
by one. These four new edges are distinct. Old 0 belonged to blue
and new 0 does also.

The remaining new edges form a star of size $n-3$ centred at 0.
The old maximum degree was at most $n-4$ and only old 0 could attain
it. Old 0 gains no edge. Thus the new largest star is forced, preserving
all earlier choices and cycles. This step can be repeated. Starting
from 11, use $q-1$ triple steps and zero, one or two single steps.

For the **two-spider** variant use only single steps. In red extend
the old largest label, always a leaf. In blue extend the least-labelled
leaf using the missing label other than the old largest one. That
largest label is always missing from blue, including after extension.
At the first step blue uses old 0, so the old maximum degree stays
below the new star size. At all later steps the old maximum is $n-5$,
which can increase by at most one. Both new paths just lengthen legs.

## An independent finite check

Run `python3 -IB cycles.py` in this folder. [The checker](cycles.py)
builds both constructions for every odd order from 11 to 19, verifies
the two upper trees and tries every set of distinct star centres from
the entire host. For each set it enumerates the choices of star sizes
and which endpoint takes each internal edge. It checks every resulting
edge partition, counts the completions and finds a maximum collection
of disjoint directed triangles. The argument above covers all orders.
