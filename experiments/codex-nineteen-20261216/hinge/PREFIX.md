# What remains after paths

One of the [mixed search](MIXED.md) graphs has a useful property.
A path on 15 vertices fits, and six smaller stars finish the packing.
But **no placement of the path can leave a remainder with a six-vertex
cover that is a clique**. This explains one cost of insisting on a
clique at every stage of a recursive search.

## A graph you can check by hand

Number the vertices from zero. In row $i$ of the list below, bit $j$
of the decimal integer is one exactly when $ij$ is an edge.

~~~text
63486 16381 8187 4087 4047 975 447 127 127 63 31 30 7 3 1 1
~~~

Try the following path in this 56-edge graph.

~~~text
14 — 0 — 13 — 1 — 12 — 2 — 11 — 3 — 10 — 4 — 9 — 5 — 7 — 6 — 8
~~~

Take all remaining edges at vertices 0 through 5 in that order. The
six stars have 12, 10, 8, 6, 4 and 2 edges, and use every remaining
edge.

For **any** path, a six-vertex cover after deletion must include
vertices 0 through 4. Each has degree at least ten before deletion.
A vertex outside the cover can account for at most six surviving
edges and two path edges. Vertex 5 has degree eight but is missing
its edge to vertex 4. If it were outside the cover it could have
at most five neighbours inside. Thus it too must be in the cover.
The missing edge 4–5 prevents a clique.

## The general rule

Suppose a simple graph $G$ has distinct vertices $c_0,\ldots,c_{r-1}$
such that taking all remaining edges at each in turn gives stars of
sizes $2r,2r-2,\ldots,2$ and exhausts the edges. Isolated vertices
are allowed. This includes $H_{2r+1}$ with $c_i=i$. The centres do
not have to be mutually adjacent.

Remove $j$ edge-disjoint paths of the requested orders
$2r+1,2r-1,\ldots,2r-2j+3$, where $0\le j\le r$, and set $k=r-j$.
Whenever such paths fit, **every placement** has these consequences.

* The first $k$ centres still give the descending stars of sizes
  $2k,2k-2,\ldots,2$ by taking all remaining incident edges.
* The first $k$ centres form the unique vertex cover of size at most $k$.
  All edges originally between them survive.
* The star completion is unique as an assignment of edges to stars.

For the first conclusion, extend the [alternation argument](../paths/README.md).
The $r$ centres cover the edges. A path on $2r+1$ vertices has at
most $r+1$ vertices outside that cover because no two of them can
be consecutive. Thus it uses all $r$ centres, alternates, and has
both endpoints outside. Each centre gives up exactly two
edges to outside vertices. Its contribution to the descending stars
falls by exactly two. The last contribution becomes zero. Drop that
centre and repeat.

For the second conclusion, induct on $i<k$. Once $c_0,\ldots,c_{i-1}$
are in any cover of size at most $k$, omitting $c_i$ would require
$2(k-i)$ distinct other endpoints among its $k-i$ remaining places.
The alternation argument also shows that edges within this prefix
are untouched.

For uniqueness, the first centre has degree $2k$. A later centre
$c_i$ has degree at most $2(k-i)+i<2k$. Each vertex outside the
cover has degree at most $k$. Thus the largest star must use every
edge at the first centre. Continue on the remaining graph.

These conclusions assume existence of the paths. Separate successful
tests for individual paths can miss [an obstruction to using two
paths together](../paths/README.md).

## What if the paths have arbitrary lengths?

Even without prescribing their lengths, **the same cover is forced
if a cover of size at most $k$ exists**. In fact, let $D$ be any
subgraph removed from $G$ with maximum degree at most $2j$.
The union of any $j$ paths meets this degree bound.
Each of the first $k$ original stars retains at least
$2(r-i)-2j=2(k-i)$ edges. The preceding cover argument still applies.
In particular, a missing edge within the first $k$ centres rules
out a $k$-vertex cover inducing a clique after any such deletion.

The stars are edge-disjoint, so the surviving edge count is at least
$k(k+1)$. Equivalently,

$$
|E(D)|\le r(r+1)-k(k+1)=j(2r-j+1).
$$

At equality each of those first $k$ original stars loses exactly
$2j$ edges, using the entire degree allowance at its centre. No
edge from an earlier centre to a later one in the prefix can have
been deleted, as that would spend an extra edge at the later centre.
No other edges survive outside the remaining stars. Thus equality
alone gives all three conclusions. The specified path orders attain
that edge count whenever they fit.

## How often does the missing edge matter?

The [634 pairs](MIXED.md) and [55 further pairs](MIXED55.md) use
labelled destinations at order 15 with $r=7$ and $c_i=i$. Each row
counts destinations where the first $k$ centres lack at least one
edge. The last column counts pairs for which **every recorded placement**
has this property. The separate common universal graph is excluded.

| Supplement | Paths $j$ | Centres $k$ | Distinct graphs | Placements | Pairs |
|---|---:|---:|---:|---:|---:|
| 634 | 0 | 7 | 10,273 | 20,536 | 583 |
| 634 | 1 | 6 | 6,753 | 14,683 | 106 |
| 634 | 2 | 5 | 3,267 | 6,502 | 2 |
| 634 | 3 | 4 | 1,147 | 1,935 | 0 |
| 634 | 4 | 3 | 306 | 429 | 0 |
| 634 | 5 | 2 | 97 | 124 | 0 |
| 55 | 0 | 7 | 1,199 | 1,637 | 49 |
| 55 | 1 | 6 | 850 | 1,207 | 10 |
| 55 | 2 | 5 | 526 | 809 | 5 |
| 55 | 3 | 4 | 187 | 291 | 0 |
| 55 | 4 | 3 | 60 | 76 | 0 |
| 55 | 5 | 2 | 26 | 28 | 0 |

For example, in the first supplement, pairs $(147125,14)$ and
$(317199,2821)$ cannot reach a five-clique vertex cover through
the listed placements followed by paths of orders 15 and 13.
Other placements of the two upper trees may behave differently.
The independent packing checks allow lower destinations with
missing edges.

## Choosing without lookahead

There is a stronger result here for a smaller menu of requests.
Reveal the two largest odd trees together. For each of the 689 pairs,
fix the **first recorded placement** of those trees. Then reveal the
remaining odd requests one at a time in descending order. At each step
the request may be either a path or a star. There is a way to play
that never needs to change an earlier placement.

To find the choices, use the [path search](../paths/paths.py) to join
pairs of neighbours through the centres. A successful largest path
moves the centre for the smallest star to the independent side.
Keep an edge to this vertex only if it was present in the original
graph. This last detail accommodates missing centre edges. A largest
star simply removes the first centre and its edges. Require success
on both branches before accepting a plan.

There are 64 distinct continuations per pair since the three-vertex
path and star coincide. The replay checks 40,576 partitions from the
first supplement and 3,520 from the second. It checks the upper
permutations against the catalogue and then [tests the actual edges](../paths/check.py)
on every branch. Each choice is fixed before the next branch is
taken. The unrestricted packing proof uses unions of placements and
does not assert such an online strategy for arbitrary smaller trees.

## Replay

Check the example with Python 3.9 or later.

~~~sh
python3 -IB path_prefix.py
~~~

To check the counts and the online strategies, compile both helpers
and the upper reader from [the mixed replay](MIXED.md#replay).
Then, in the same shell, run the following commands.

~~~sh
for file in mixed.xz.txt mixed55.xz.txt
do
  python3 -IB mixed.py "$tmp/anchors" "$file" --children "$tmp/children" |
    python3 -IB path_prefix.py --mixed --runner "$tmp/weave"
done
~~~

Omit `--runner` and its argument for just the example and table.
[This check](path_prefix.py) tests one upper placement per pair for
online play. Use the [full replay](MIXED.md#replay) to check all
the recorded placements and the unrestricted lower certificates.
