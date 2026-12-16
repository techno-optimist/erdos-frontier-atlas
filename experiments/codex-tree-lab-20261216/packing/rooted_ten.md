# Distinct roots on ten vertices

[Rooted question](rooted.md) · [Through nine](rooted_menu.md) · [Order-ten verifier](rooted_ten.cpp)

**Finite computation for review.** Choose any rooted tree of each order from one to ten. Their edges can partition $K_{10}$ with all ten root images distinct. In particular any prescribed bijection between tree orders and root labels can be achieved by relabeling. This calculation covers 1,634,543,539,200 requests up to rooted isomorphism. The minimum worst-case number of [parity exchanges](rooted-distance.md) at ten remains a separate question.

## What was checked

The [smaller catalogue](rooted_menu.cpp) gives the counts through nine. Rooting every [unrooted ten-tree](../../../certificates/erdos-743-parity/trees.hpp) at every vertex and identifying equal rooted words gives 719 types. Set the singleton aside. A request has two coordinates.

* The even coordinate selects $T_{10},T_8,T_6,T_4,T_2$. There are $719\cdot115\cdot20\cdot4=6,614,800$ choices.
* The odd coordinate selects $T_9,T_7,T_5,T_3$. There are $286\cdot48\cdot9\cdot2=247,104$ choices.

A large set of pairs shares a common split of the edges. Some difficult pairs become easy if a star center is also a leaf of each larger tree. Finally, a small number of pairs can be checked one by one.

| Cumulative pass | Requests still pending |
|---|---:|
| Standard split, 300 classes | 82,591,227 |
| Split 1, 50 classes | 20,935,448 |
| Split 2, 50 classes | 5,020,718 |
| Split 4, 50 classes | 1,997,769 |
| Star extension with split 0 | 124,801 |
| Star extension with split 1 | 43,596 |
| Star extension with split 7 | 37,508 |
| Direct packings | 0 |

A pending pair has no witness **yet** in that run. The selected classes deliberately omit some available placements. The split numbers refer to the order-nine [menu](rooted_menu.md), counting the standard split as zero and each listed exchange token as one further choice.

## Four splits

Take the 20-edge side $G$ of an order-nine split. Map label $i$ to $9-i$, leaving label zero outside its image. Use the resulting graph for the odd orders. The other 25 edges of $K_{10}$ form the even host.

On the odd side compute the attainable four-element root sets for each request, as in the smaller proof. On the even side try every spanning tree, recording its rooted type at each label. Keep only those leaving sixteen edges incident with at most nine vertices. Omit one isolated vertex. Group the remaining graphs up to isomorphism by sorting degrees and minimizing the adjacency mask over all permutations within ties. Keep the largest classes by occurrence count, breaking ties by decreasing mask. The program checks the label map of each occurrence back into the even host, edge for edge.

For a representative, compute the attainable four-element root sets for each request on $T_8,T_6,T_4,T_2$. A single calculation can serve many different spanning trees. For each actual occurrence transfer the roots through its map and select a fifth, distinct label as the root of the spanning tree. Record the resulting even request.

An even request now supplies a list of the odd root sets disjoint from at least one of its five-sets. Intersect that list with the list actually attained by the odd request in the **same** split. A hit supplies nine distinct roots, and the last label goes to $T_1$.

The first pass can compare entire groups at once. A binary tree partitions the nonempty odd lists according to membership of a particular root set. At each node store the intersection and union of the lists below it. If an even list meets the intersection, every pair in that node succeeds. If it misses the union, retain them all. Otherwise descend, skipping the positive branch if the splitting bit already guarantees a hit. Empty odd lists retain their whole column. Later passes work only on the remaining pairs.

## A star on the new vertex

Start with an order-nine split on labels zero through eight. Its ten-point extension adds a new vertex $x$. Suppose $T_k$ is a star, where $k$ is nine or eight.

* For $k=9$, extend the top tree of order nine to $T_{10}$ by one new leaf $x$. Leave the other half unchanged.
* For $k=8$, also extend the top tree of order eight on the other half to $T_9$, using the same new leaf $x$.

Preserve the old roots. Each extension records the possible parents of $x$ for that requested rooted shape, lower request and four-set of old roots. This time the two halves must admit disjoint four-sets **and** the chosen parent labels must be distinct. Each half has at most one extension, so choosing a permitted parent on one side places no further restrictions on the other side.

The unused old label is $y$. Of the nine edges from $x$, exactly $10-k$ are used by the larger trees. The other $k-1$ make the requested star centered at $x$.

* If the center is the root, put the singleton at $y$.
* If a leaf is the root, first exclude $y$ from the permitted parents. The edge $xy$ then belongs to the star. Give the star root $y$ and put the singleton at $x$.

For two extensions, after any exclusion, two distinct parents exist exactly when both sets are nonempty and their union has at least two elements. The lower trees and all edges among the old vertices have stayed in place.

## The last requests

The verifier searches directly with distinct root labels fixed in advance. It changes the order of the stars and the common labeling to find witnesses quickly. For each success it rebuilds every rooted tree from its vertex images, compares the exact rooted word with the request, and checks that every label occurs as a root and every edge occurs once. Exhausting a search budget leaves the request unresolved. A single unresolved request fails the run.

## Replay or build one packing

Use C++17 with GCC or Clang in this directory. The source includes the smaller catalogue and half-graph code directly.

~~~sh
c++ -O3 -std=c++17 -I../../../certificates/erdos-743-parity rooted_ten.cpp -o /tmp/rooted_ten
/tmp/rooted_ten
/tmp/rooted_ten --example
~~~

The example uses a center-rooted ten-star, a nine-path rooted at its midpoint, and leaf-rooted stars below it. For a custom request use `--pack` followed by nine quoted [rooted words](rooted_menu.md), in order from two through ten. The single-request mode uses direct search with an exhaustive fallback. Its running time depends on the trees.
