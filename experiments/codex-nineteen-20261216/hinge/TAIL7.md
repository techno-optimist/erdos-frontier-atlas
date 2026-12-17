# What can be played at orders 7, 5 and 3?

**Paths and stars alone do not suffice.** Among simple graphs with 12
edges, ignoring isolated vertices and counting up to isomorphism, 105
admit every mixture of paths and stars at these orders. Only **22** admit
all tree requests known in advance. Only **15** allow all requests
one at a time in descending order, without changing earlier choices.

If the seven-vertex request is still a path or a star but the five-vertex
request can be any tree, the answer is 45 in both settings.

## Why only 273 graphs need checking

At odd orders $2r+1,2r-1,\ldots,3$ suppose all requests fit when any
initial run of stars is followed by paths. Taking all paths bounds
every vertex degree by $2r$. Taking the largest star then paths requires
a vertex of degree $2r$. There cannot be a second such vertex, since it
would retain at least $2r-1$ edges for $r-1$ paths. Thus the largest
star is forced and uses all the edges at its centre. The remaining
graph satisfies the same hypothesis at the next size. Induction gives
the descending star decomposition of [the path argument](PREFIX.md).

At $r=3$ write the three forced centres as $A,B,C$ in order. They
contribute 6, 4 and 2 edges. The vertices outside them form an independent
set. Write $p,q,s$ for the presence bits of $AB,AC,BC$ respectively.
The numbers of outside neighbours at the three centres are
$6-p-q,4-s,2$. Each outside vertex has one of seven nonempty
neighbourhoods. Enumerate their multiplicities with the specified
three totals. The unique centres distinguish their roles, so no two
different lists give isomorphic graphs.

The first two request columns agree for online and advance play.
The last two allow all trees.

| Bits for $AB,AC,BC$ | Graphs | Paths or stars | Path or star at 7, any tree at 5 | All in advance | All online |
|---|---:|---:|---:|---:|---:|
| 000 | 40 | 15 | 2 | 0 | 0 |
| 001 | 30 | 8 | 0 | 0 | 0 |
| 010 | 39 | 15 | 2 | 1 | 0 |
| 011 | 30 | 15 | 8 | 4 | 1 |
| 100 | 39 | 15 | 5 | 0 | 0 |
| 101 | 30 | 8 | 8 | 4 | 3 |
| 110 | 36 | 14 | 5 | 4 | 2 |
| 111 | 29 | 15 | 15 | 9 | 9 |
| **All** | **273** | **105** | **45** | **22** | **15** |

## A quick test

An outside vertex adjacent to all three centres is necessary. More
generally, subdivide each spoke of an $r$-leaf star once. Its $r$
disjoint end edges require $r$ vertices of any vertex cover. In a
cover of size $r$ there is no room for the hub. All $r$ middle
vertices must therefore be the cover, so the hub is a common outside
neighbour.

Write $h$ for the number of outside vertices adjacent to all three
centres. Write $d,f,g,c$ for the counts with neighbourhood **exactly**
$AB,AC,BC,C$, respectively. For the 273 graphs above the following
tests are exact, as checked below.

* If $h=0$, neither form of universality holds.
* With all three centre edges, both forms hold precisely when
  $d+f+g+h\ge2$ and $h\ge1$. In particular, for a clique already
  passing the path and star tests, a common outside neighbour suffices.
* With exactly two centre edges and $h\ge1$, online play works
  precisely when $d\ge1$ and either $h=2$ or $p=s=f=1$.
  Advance play works precisely when online play works or one of the
  following holds. There is a $BC$ edge with $c=1,d\ge2$, a $BC$
  edge with $f=1,d\ge1$, or both $AB$ and $AC$ with $g=1,d\ge1$.
* With at most one centre edge there is no online solution. Advance
  play works only for the single type with $AC$ alone, $h=2,d=2$.

## Three outcomes on the same eight labels

Start with the graph whose edges are

~~~text
AB AC BC Aa Ab Ac Ad Bb Bc Be Cd Ce
~~~

For a path on seven vertices use $a,A,b,B,e,C,d$. For a star take
all edges at $A$. Either choice permits any five-vertex tree and
then the three-vertex path. To see this, in each remainder the two
centres are adjacent and have a common outside neighbour. The largest
star fits by construction. A path alternates through both centres via
a common neighbour. The third five-vertex shape, a fork, takes all
three edges at the smaller centre and one edge from the larger centre
to a private neighbour. In each case the last two edges meet. Yet the
original graph cannot take the subdivided three-leaf star, because it
lacks a common outside neighbour of $A,B,C$.

**Replace $BC$ by $Bd$.** The new graph admits every request in advance.
Let $M$ be the seven-vertex tree formed from two disjoint two-leaf stars
by joining their centres through one new vertex. There are 24 distinct
edge sets for $M$ here. The following counts group them by the exact
five-vertex choices that still permit the last two edges to meet.

| Next choices | None | Path | Fork | Star | Path, fork | Path, star | Fork, star | All three |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| First placements | 2 | 2 | 4 | 0 | 13 | 1 | 2 | 0 |

In fact **any two** of the three choices can be left open after
**every** seven-vertex request. Leaving all three open fails for $M$.

**Now replace $Ab$ by $Ae$.** The resulting graph allows every
request online. The table test has $h=2,d=1$ and centre edges
$AB,AC$.

## Finite proof and replay

Run [the self-contained checker](tail7.py) with Python 3.9 or later.

~~~sh
python3 -IB tail7.py
~~~

The checker generates trees by adding one leaf in every possible
position. Removing a leaf proves completeness by induction. To
identify a tree it takes the smallest rooted parenthesis word over
all possible roots, sorting child words at each vertex. This gives
11 shapes on seven vertices and three on five.

For every graph, try all $\binom{12}{6}=924$ possible first edge
sets and keep the trees on seven vertices. Among the six remaining
edges, reserve two meeting edges for the final tree. Record which
five-vertex shapes can use the other four edges. Each first placement
now has a set of possible continuations. For a given first shape,
advance play takes the union of these sets. Online play needs one set
containing the entire requested menu. Both tests are necessary and
sufficient since the last tree has just one shape.

The checker verifies every row of the classification and all three
examples. It also verifies two shorter tests **within the 273 graphs**.

* For advance play it suffices to test six pairs. Follow a path on
  seven vertices or the subdivided three-leaf star by either a path
  or a fork. Follow the seven-vertex star by a fork, and $M$ by a star.
* For online play it suffices to allow all three continuations after
  each of six first shapes. Use the four first shapes just mentioned,
  a tree with adjacent centres carrying three and two leaves, and a
  tree formed from two adjacent centres carrying two leaves apiece by
  subdividing one pendant edge.

Six is minimal for each of these two testing methods. For every one
of the six online tests there is a host that fails only that test
among the eleven first shapes. For advance play five of the six pairs
likewise have a host failing only that pair among all 33 pairs.
The exception is the subdivided three-leaf star followed by a path.
It can be replaced by the tree with adjacent centres carrying three
and two leaves followed by a star. A host fails exactly those two
pairs, so at least one is necessary. The checker verifies the
replacement and all these witnesses.

For use in a larger search, the checker exports `ONLINE` and `OFFLINE`
as sets of integer keys. The three lowest bits encode $AB,AC,BC$ in
that order. An outside vertex has mask $m$ given by bits $1,2,4$ for
$A,B,C$. Add $2^{3m}$ for each nonzero mask. Each count fits in three
bits. The helper function `key` takes centre rows in the reverse order
$C,B,A$ used by [the online path replay](path_prefix.py).
