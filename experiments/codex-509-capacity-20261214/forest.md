# Restrictions on optimal disk covers

Write \(R(A)\) for the smallest radius of a closed disk containing a
nonempty compact plane set \(A\). Let \(E_i\), \(i\in I\), be finitely
many compact sets, each containing at least two points. Give them
positive weights \(r_i\), and suppose
\[
 R(E_S)\ge r(S)
 \quad(\varnothing\ne S\subseteq I),\qquad
 E_S=\bigcup_{i\in S} E_i,\qquad r(S)=\sum_{i\in S}r_i.              \tag{1}
\]
Call a subset tight if equality holds. The basic instance is an
optimal partition of finitely many nondegenerate continua into
clusters covered by individual disks. Take the clusters as \(E_i\)
and their radii as \(r_i\). Replacing any subfamily by one disk proves
(1). Such a partition always exists, since intersecting disks of
a finite cover can be merged without increasing its cost, each
continuum then belongs to one disk, and there are finitely many
partitions.

**Forest.** Join \(i,j\) when \(\{i,j\}\) is tight. The resulting
simple graph is a forest. This also holds for pair unions of disjoint
nonempty blocks of indices, with their weights added. The individual
blocks need not be tight.

**Double covers.** More generally, let a family of tight sets cover
each index in its union \(U\) exactly twice. Make a multigraph with
one vertex per tight set, and an edge for each index connecting the
two sets that contain it. If there are at least three vertices, the
graph cannot be connected and remain connected after deletion of any
one vertex.

**Two optimal partitions.** This has a version requiring no weights
at all. Form the bipartite incidence multigraph of two optimal
partitions of a finite union of nondegenerate continua. The vertices
are their clusters and each continuum joins its two clusters. In
any connected component with at least two vertices on **each** side,
no support of its smallest enclosing disk can have all its contact
edges in a single biconnected block. In particular such a component
must have a cut vertex. Here a support means either a diameter or an
acute supporting triangle, and one chooses any incident continuum
containing each contact.

## 1. Elementary geometry

The smallest enclosing disk of a nondegenerate compact plane set is
supported either by a diameter or by an acute triangle inscribed in
its circle. Indeed the center is in the convex hull of the contacts by
minimality, so two or three contacts suffice. The triangle in the
second alternative has perimeter strictly greater than four times
the radius, by \(\sin x>2x/\pi\) for \(0<x<\pi/2\) and the sine rule.

Two disks of positive radii \(a,b\) containing two common distinct
points fit inside a disk of radius strictly below \(a+b\). In fact
their center distance \(d\) is strictly below \(a+b\), and the
smallest radius for their union is
\(\max(a,b,(a+b+d)/2)\). Consequently, if a connected graph of disks
has at least two vertices and each edge joins disks containing two
common points, they all fit in a disk of radius strictly less than
their sum of radii. Merge in spanning-tree order.

## 2. The cycle obstruction

Let \(D_1,\ldots,D_k\), \(k\ge2\), be positive-radius disks in cyclic
order, with radii \(a_j\). Each successive pair has an intersection
containing at least two points. Put \(W=\sum_j a_j\), with subscripts
read cyclically. We claim that any two or three designated points in
the successive intersections fit in a disk of radius strictly below
\(W/2\), **provided** every individual radius is strictly below \(W/2\).

Assign each point to one junction \(D_j\cap D_{j+1}\) containing it.
First suppose the assignments are all distinct. Pick a representative
at every unused junction as well. A closed tour through the
representatives in order has length at most \(2W\), each step lying
in one disk. Thus the designated points cannot form an acute
supporting triangle of radius at least \(W/2\). It remains to exclude
a designated pair at distance at least \(W\).

For such a pair, take the cheaper of the two arcs of disks between
their assigned junctions, counting each disk traversed once. Its cost
is at most \(W/2\), and its disks cover the pair. With one disk this
is already strict by hypothesis. With more, strictness follows from
the merging observation. The same argument applies if two points are
assigned to one junction and a third to a different junction. Either
arc from one junction to the other covers all three points. If there
is just one assigned junction, one disk suffices. This proves the claim.

For the forest assertion suppose a cycle of distinct indices exists,
let \(U\) be its index set and use the disks of its tight pairs in
order. Every \(E_i\) on the cycle is in a junction. Each radius is
strictly less than \(r(U)\), and their sum is \(2r(U)\). The claim
excludes both possible supports of a disk of radius at least \(r(U)\),
contradicting (1). Grouping indices into disjoint blocks preserves (1).

## 3. A block obstruction

Consider a multigraph with positive-radius disks at the vertices. Let
the sum of the radii be at most \(2S\), each individual radius being
strictly below \(S\). Adjacent disks contain at least two common
points. Let a compact set of circumradius at least \(S\) have a
support with each contact in the intersection of the disks at the
ends of some edge. Mark that edge. Duplicate marks are allowed.
We show that all the marked edges cannot be in a common biconnected
block. By this we mean a connected subgraph on at least three
vertices remaining connected after any single vertex is deleted.
A block on just two vertices is impossible too, as one of its disks
would cover the entire support.

Restrict to the proposed block. If a simple cycle
contains all marked edges, apply Section 2 to that cycle. To see the
slight adjustment when some vertices lie outside it, let \(W\le
2S\) be the sum of the radii on the cycle. The tour still rules out
an acute triangle of radius at least \(S\), and an arc using only
one disk has cost strictly less than \(S\). All other arc
arguments are unchanged. Here a cycle of two parallel edges is allowed.

For completeness, any two edges are on a common simple cycle. One
can subdivide both edges and use the two internally disjoint paths
between the new vertices given by Menger's theorem. Subdivision
preserves connectivity after a single deletion, since the original
graph has no bridge. Each individual edge is also on a cycle.
Thus only three distinct marked edges \(a,b,c\) need consideration.
Pick a simple cycle through \(a,b\), and suppose \(c\) lies outside it.
There is a simple path through \(c\) meeting the cycle precisely in
its two distinct endpoints. Indeed subdivide \(c\), join a new
auxiliary vertex to all cycle vertices and take two internally
disjoint paths from the subdivision point to that auxiliary vertex.
Truncate at first contact with the cycle. This applies also when
\(c\) is a chord.

If \(a,b\) lie on one of the arcs between those endpoints, combining
that arc with the path gives a cycle through all marks. Otherwise we
have three internally disjoint paths between two vertices, each
containing one marked edge. Deleting those three edges from the three
paths leaves two vertex-disjoint trees, each possibly a single vertex.
Each tree includes one endpoint of every marked edge. Hence each
tree's disks cover all the supporting contacts. The cheaper tree costs
at most \(S\). If it has more than one vertex, strict merging gives
a disk of radius below \(S\), and for a single vertex we already
have strictness. This proves the block obstruction.

## 4. Applications

For the double-cover assertion take \(S=r(U)\) and the disks of the
tight sets. Their radii sum to \(2S\), and if the graph is connected
after any single deletion, no vertex can be incident with all edges.
Thus all radii are strictly below \(S\). Adjacent disks share a whole
\(E_i\). By (1) the set \(E_U\) has circumradius at least \(S\), and
every contact belongs to some \(E_i\) and thus marks an edge. The
block obstruction gives the contradiction.

For two optimal partitions restrict to any connected component of
the incidence graph with at least two vertices on each side. The
costs of the two subpartitions coincide, since otherwise replacing
the costlier by the cheaper would improve an optimum. Call this
common cost \(S\). Each disk costs strictly less than \(S\), and
the entire subfamily of continua has circumradius at least \(S\),
since one could replace the subpartition by a single disk. Thus
the block obstruction applies verbatim.

## 5. A cycle can occur in the incidence graph

The cut vertex conclusion in Section 4 does not extend to acyclicity.
Here is an example with five disjoint nondegenerate continua and two
optimal partitions whose incidence graph is a four-cycle with a
pendant edge. All terminating decimals are exact.

Identify the plane with pairs of coordinates. Take the interval
\(L=[-200,-4.4]\) on the horizontal axis. Put
\[
 B=(1.05,2.1),\qquad
 v=(10488,-10880)/9445,\qquad
 P=(-40,2480)/769,\qquad A=(1.9,1).
\]
Let \(U,V\) be the two closed triangles with vertices
\[
 \begin{array}{c|ccc}
 U &P&(-0.01,0.95)& B-v\\
 V &A&(1.15,0.60)& B+v
 \end{array}
\]
and let \(U',V'\) be their reflections in the horizontal axis.
The five sets are disjoint by their coordinate ranges. We claim that
the following partitions both attain the minimum cost 101.

| Clusters | Centers | Radii |
|---|---|---|
| \(L,U,U'\) and \(V,V'\) | \((-100,0)\) and \((1.9,0)\) | \(100,1\) |
| \(L\), \(U,V\) and \(U',V'\) | \((-102.2,0)\), \(B\) and its reflection | \(97.8,1.6,1.6\) |

Containment follows by squaring the distances to the indicated
centers. More explicitly, the squared distance to \(B\) at \(P\)
is less than \(2.49\), at \((-0.01,0.95)\) less than \(2.45\),
at \(A\) less than \(1.94\), and at \((1.15,0.60)\) equal to \(2.26\).
Also \(|v|=1.6\). The squared distance to \((-100,0)\) is \(10000\)
at \(P\) and less than \(10000\) at the other vertices of \(U\).
The squared distance to \((1.9,0)\) is 1 at \(A\) and less than 1
at both other vertices of \(V\).

The first disk of radius 100 is supported by \((-200,0),P\) and
the reflection of \(P\), since these lie on the circle and their
triangle contains its center. The disk of radius 1 is supported by
\(A\) and its reflection. The two disks of radius 1.6 have supporting
diameters since they contain the opposite contacts \(B\pm v\), or
their reflections. The interval has radius 97.8.

To check optimality note that \(P\) has height greater than \(3.22\)
and \(B+v\) has first coordinate greater than \(2.15\). Hence
\(R(U)>1.1\) by vertical separation, and \(R(V)>0.5\) by horizontal
separation. Consider any partition.

* A cluster containing \(L\) and either \(V\) or \(V'\) already costs
  more than 101 by horizontal separation.
* If the cluster of \(L\) contains \(U,U'\) but neither \(V\) nor
  \(V'\), it costs 100, and the remaining sets cost at least 1.
  If it contains just one of \(U,U'\) besides \(L\), its cost is at
  least \(199.99/2\) by horizontal separation. The remaining member
  of \(U,U'\) costs more than 1.1 even by itself.
* If \(L\) is alone, the other four sets must cost at least 3.2.
  This holds if \(U,U'\) are together, by the height of \(P\). If
  they are separate and one is grouped with the opposite-side
  member of \(V,V'\), that cluster costs more than \(4.22/2\) by
  vertical separation. The other member of \(U,U'\) adds more than
  1.1. Otherwise only same-side groups \(U,V\) and \(U',V'\) or
  the group \(V,V'\) can occur. A same-side pair costs 1.6 together
  and more than 1.6 separately. If \(V,V'\) are together they cost
  1 and the two single triangles \(U,U'\) add more than 2.2.

This proves the minimum. Each of the two clusters in the first
partition meets each of the two paired clusters in the second, while
the singleton \(L\) in the second meets only the first cluster in the
first. The claimed graph follows.
