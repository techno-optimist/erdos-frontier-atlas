# Adding a universal vertex to the odd half

**Finite result for review.** In the join $J_{16}=K_1\vee H_{15}$, any tree of order 16 packs with arbitrary trees of odd orders 15 through 3. Here $H_k$ joins distinct labels $i,j\in\{0,\ldots,k-1\}$ when $i+j<k$. The join adds one vertex adjacent to every old vertex. There are $15+56=71$ edges, exactly the required number. Its complement in $K_{16}$ is a copy of $H_{14}$ plus two isolated vertices. Thus the remaining even orders 14 through 2 can use that complement by the [parity certificate](../../../certificates/erdos-743-parity/README.md).

The change from the usual parity split is significant. Here the *two largest* trees use the **same** half. The result may also be read as an attachment statement for $H_{17}$. Start with any 16-vertex tree and prescribe the entire smaller odd sequence. It is possible to attach a leaf somewhere to the largest tree, pack the resulting odd sequence in $H_{17}$, and put that particular leaf at the unique degree-one host vertex.

Indeed, $J_{16}$ is $H_{17}$ with vertex 16 deleted. Reinsert that vertex with its only edge to label 0. The spanning tree of $J_{16}$ already uses vertex 0, so this attaches the leaf. Conversely deleting the required leaf in such a packing gives the result. The choice of attachment may depend on the smaller requests. The theorem for unrooted shapes in $H_{17}$ alone does not identify which leaf occupies label 16.

## Projecting the order-17 search

Write $A$ and $B$ for the two largest requests of orders 16 and 15. Use the [grouped proof](../../../certificates/erdos-743-parity/PAIRS.md) and its existing midpoint list. When the old 17-tree came first, the 56-edge graph left after removing it can be tried unchanged. When the 15-tree came first, try deleting any leaf of the 58-edge midpoint. Removing the forced leaf would leave 57 edges for $A$ and the smaller trees. In either order we search for actual injections into the new graphs. Each midpoint yields a rectangle of pairs by combining arbitrary choices from its two lists of injections.

We also project the individual order-17 splits. In every valid split the 17-tree contains the unique edge at label 16. Delete that edge and its leaf. Both the 15-tree and the level-13 graph keep their placements. The independent checker examines the edges again.

There is a direct reduction for $B$ a star. Remove any leaf of $A$, pack the shortened tree and all the smaller odd requests in $H_{15}$ and restore the leaf at the new universal vertex. The fourteen remaining edges there form $B$. The placement of the deleted leaf's parent is unrestricted.

## Additional search and replay

The new host required additional placements. We searched the remaining pairs by grouping verified level-13 graphs with a shared six-vertex cover, as described in [the search notebook](discovery.md). Each successful decomposition suggested two candidate midpoints by reserving all edges except $A$ or all except $B$. Trying both directions often covered extra pairs.

Run `python3 -IB joint.py` here with Python 3.9 or later and a C++17 compiler. The [generator](projection.cpp) reuses the order-17 parity data and a [supplement](joint.txt). Each of the 7,953 ordinary rows starts with a 16-character parent word for a tree in $J_{16}$. Positions and parent labels use hexadecimal digits 0 through F. A root points to itself. A dash indicates a vertex outside a 15-tree. Subtract the tree to make a candidate midpoint. The integers following the word name candidate level-13 children in the same numbering as the original rectangle list.

The other 21 rows begin with `D`, followed by a 16-tree word and a 15-tree word. Here the two placements specify a residual graph with 42 edges. The generator treats each such graph as an extra level-13 block and searches for moves to the known level-11 graphs. A single block need only handle part of the remaining requests. These rows concern four pairs.

The [checker](joint.py) first verifies the lower blocks up to $H_{15}$ through the original [stream checker](../../../certificates/erdos-743-parity/stream.py). It constructs the join directly. Every first placement removes a tree of the indicated order, and every second placement leaves a graph certified for all smaller odd sequences. Both assertions are checked by subtracting the actual mapped edge sets and recognizing the trees in an independent centroid census. Individual splits may use a union of continuation sets, as in the original proof. Every one of the $19{,}320\cdot7{,}741=149{,}556{,}120$ pairs must be accounted for. The file names, search choices and published tree counts are not accepted as evidence of coverage.

A replay first checks one valid injection, three damaged ones and an attempted overlap. The complete run gave the following counts.

```text
PASS 22862 lower blocks, 2289561 moves
24107 rectangles, 372773 first and 4232591 second placements, 3290 direct records
149556120 pairs including 11 via the star reduction and 167 via direct splits
70918762080058200 shape sequences in the join
```

## A complementary split at order 18

Place $J_{16}$ on vertices 2 through 17 by sending label $i$ to $17-i$, with the new universal vertex originally at label 0. The remaining graph in $K_{18}$ is

$$
C_{18}=H_{18}+\{1,17\}.
$$

For a fixed sequence, packing its trees of orders $18,17,14,12,\ldots,2$ into $C_{18}$ thus suffices for a packing in $K_{18}$. The join takes orders $16,15,13,11,\ldots,3$.

A useful exact test for the $C_{18}$ side follows from the two degree-two vertices 16 and 17, both adjacent just to 0 and 1. At least one of them occurs in both of the two largest trees. At that vertex the two trees must each use one edge. The two degree-two vertices can be exchanged, and so can vertices 0 and 1. We may therefore prescribe leaf 17 at neighbor 0 in the 18-tree and at neighbor 1 in the 17-tree. Delete the latter leaf. Equivalently one may search in $H_{18}$ using a shortening of the 17-tree to a 16-tree, requiring the parent of the deleted leaf to land at label 1. Any such packing restores the prescribed 17-tree using the extra edge, since the spanning tree takes the only edge at 17 in $H_{18}$. This is a reduction. The join certificate alone makes no assertion of universality for $C_{18}$.
