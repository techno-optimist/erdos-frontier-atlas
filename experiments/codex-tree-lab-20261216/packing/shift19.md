# Move one leaf off the star

**Finite result for review.** Take the star on sixteen vertices and subdivide one edge. If this is the requested tree of order seventeen, every choice of trees at the other orders through nineteen packs into $K_{19}$. The tree has fifteen edges at its center and one more edge. We call it the **near-star**.

Together with the [star result](leaves19.md) this gives two complete columns of the order-19 table, leaving every other order free. Each column contains 142,232,419,047,298,707,222,002,289,386,412,408,000 sequences of unlabelled shapes. There are 48,629 columns. This does not settle order 19.

There is a short proof from the star result. The longer computation below establishes a different guarantee. Once the shortened spanning tree and the smaller odd trees are placed as in Section 1, we can keep **all those edges fixed**, even when a pendant path has to be restored at the last label. It lets a leaf of an even tree supply the extra edge for the odd near-star.

## Short proof with no new search

Use the actual two moves of the [star construction](leaves19.md). The center $x$ of the seventeen-star is one of two labels added to a copy of $H_{17}$. Its sixteen leaves are the seventeen old labels except one, say $w$. In the first move $w$ is the attachment of the pendant path. In the second it is the parent of the leaf placed at $x$.

Consider the smaller trees in this copy of $H_{17}$. If every leaf edge of a tree meets $w$, the tree is a star centered at $w$. Indeed a vertex farthest from $w$ is a leaf and its incident edge must reach $w$. If $w$ is absent there is no obstruction at all. The trees of orders 15 and 13 cannot both be stars at $w$, since this would use 26 incident edges but only 16 are available. Thus one of them has a leaf $u$ and parent $v$ both different from $w$.

Move the leaf of that tree from $u$ to $x$, taking edge $xv$ from the star. Give the star $uv$ in return. It still has $xu$ and now lacks $xv$, exactly the near-star. No other edge changes. This proves the result even with the split into $H_{19}$ and $H_{18}$ preserved. The same argument works for order $n\ge9$ whenever the corresponding two moves work. Stars of orders $n-4,n-6$ at the same label would need $(n-5)+(n-7)$ edges there, and the shortened spanning tree needs at least one more. This exceeds $n-3$.

## A stronger restriction on which edges can change

For this version we insist on fixing all the old odd trees but allow the even host to change. The constructions below first give a general reduction, then a replayable calculation for the last shapes.

## 1. Add two labels

Use $H_k$ on $0,\ldots,k-1$ joining distinct labels whose sum is less than $k$. Set $S=\{0,\ldots,16\}$ and add two labels $A,B$. On $S$ put $H_{17}$. Write $U$ for the tree spanning this graph, a shortened version of the requested $T_{19}$. Pack all the smaller odd requests from 15 down there too. The [parity proof](../../../certificates/erdos-743-parity/README.md) guarantees this for any $U$.

The available edges are now

* a copy $D$ of $H_{16}$ on $1,\ldots,16$, in descending label order,
* all edges from $A,B$ to $S$, and $AB$.

We need two of these edges to finish $T_{19}$. In the table, $[a,b]$ is the inclusive integer interval. The near-star has the indicated center, fifteen neighbors and one extra edge.

| Add to $U$ | Condition | Center | Neighbors | Extra |
|---|---|---|---|---|
| $0A,qB$ | $0\le q\le15,\ q\ne1$ | $B$ | $[0,15]\setminus\{q\}$ | $1A$ |
| $0A,1B$ | | $A$ | $[1,14]\cup\{B\}$ | $B0$ |
| $wA,AB$ | $1\le w\le15$ | $A$ | $[0,15]\setminus\{w\}$ | $0B$ |
| $0A,AB$ | | $B$ | $[0,14]$ | $1A$ |

In each row the remaining edges form $H_{18}$ with one spare label. One check is to remove a universal vertex and a degree-one neighbor successively. In all four rows the first universal vertex is 16. The [checker](shift19.py) performs this test on all 32 entries. Thus every even order can now use the existing order-18 proof.

If $T_{19}$ has **no leaf with a degree-two neighbor**, the [order-19 star replay](leaves19.md) gives a choice of $U$ in $H_{17}$ with the two leaves attached at 0 and some $q$. We use precisely this part of the earlier result, including its dependence on the smaller odd trees. We have $q\ne16$ because vertex 16 has degree one in $U$ and would have degree two after receiving a leaf. Thus one of the first two rows applies.

Otherwise remove a leaf and its degree-two neighbor. In the resulting $U$, let $w$ denote the label of the vertex where we must restore this pendant path. The last two rows solve everything except **$w=16$**. Without the requirement to keep the smaller odd trees fixed this last case is particularly simple. In $H_{17}$ vertex 16 has just one incident edge, already used by $U$, so either edge of the three-vertex tree works in the swap of the short proof.

## 2. Borrow a leaf from the next tree

The following argument works at arbitrary order. Suppose $T_n$ has a pendant two-edge path and $T_{n-2}$ is the near-star. Form a smaller list for $K_{n-1}$ by shortening $T_n$ by that path, keeping $T_{n-1}$, and omitting the near-star. In any packing of this list, call the attachment label $w$ and the omitted label of the shortened tree $s$.

Add a new label $x$. Restore the path $w,x,s$ and use the remaining $n-3$ edges at $x$ as a temporary star. Suppose $T_{n-1}$ has a leaf $u$ with parent $v$ and **both** avoid $\{w,s\}$. Move the leaf from $u$ to $x$, taking edge $xv$ from the temporary star. Put $uv$ into that star in return. It still has $xu$ and now lacks $xv$, exactly the required near-star. No other edge changes hands.

With at least three different parents of leaves we can always choose such an edge. Take one leaf for each parent. Those edges are vertex-disjoint, so the two forbidden labels can spoil at most two of them.

Back at order 19, take $x=A$, $s=B$ and $w=16$. Before adding $x$ the even host is $H_{18}$ in the order $B,16,15,\ldots,0$. Thus the swap works if the order-18 tree in that host has any leaf edge avoiding **positions 0 and 1**. Throughout, positions start at zero.

## 3. The 64 shapes left to check

If the eighteen-tree is a star, it consumes every edge at position 0 in the regular $H_{18}$. The smaller even trees avoid that position. If every leaf edge in each of the sixteen- and fourteen-trees met position 1, both would be stars there, requiring 28 edges where only 15 remain. Use a leaf avoiding 1 in one of these smaller trees for the swap in Section 2. This keeps every old odd edge fixed. The [classical reduction](merge.md) also proves existence without this last guarantee.

With exactly two parents of leaves, the tree consists of a path between the two parents and $a,b$ leaves at the ends. Indeed every branch off that path eventually gives a leaf, whose parent must be an endpoint. There are 64 choices with $1\le a\le b$ and $a+b\le16$. This includes the ordinary path.

For the exceptional attachment $w=16$, after using $16A,AB$ the remaining graph $R$ has 97 edges. They are $D$, all edges from $B$ to $S$, and all edges from $A$ to $[0,15]$.

* For 39 of the 64 shapes, remove the near-star and a copy of $H_{16}$ from $R$. The remaining seventeen edges give exactly the required tree of order 18. This allows any continuation by the proof for $H_{16}$.
* The other 25 shapes all have $a,b\ge3$. When the sixteen-tree is a star, use the regular $H_{18}$ packing and Section 2. The center of the sixteen-star requires fifteen edges in addition to at least one edge of the eighteen-tree, so only positions 0 and 1 are possible. If every leaf edge hit those two positions, they would have to be the two parents since each has at least three leaves. Their degrees in the eighteen-tree would then both be at least four. Neither could serve as the center.
* For these 25 shapes with any nonstar at order sixteen, the replay checks explicit continuations. There are $25\cdot19{,}319=482{,}975$ such pairs. Some use Section 2. The others rearrange the near-star **before** placing the even trees.

## 4. Changing the host

In the third case of Section 3 we use three kinds of records in the [placement list](shift19.txt). Each gives a host with 81 edges for the even trees, followed by a parent word describing the eighteen-tree in that host.

* `X` uses $H_{18}$ with the positions of Section 2. A leaf edge avoiding positions 0 and 1 is required. The swap can be made after the even packing is complete.
* `aP` takes $A$ as near-star center in $R$. Use all its edges except the one to the old label $17-P$. Add $0B$ to the near-star. Read the remaining graph in the order $16,B,15,14,\ldots,1,A$. It is $H_{18}$ with the unique neighbor of position 17 changed from 0 to $P$.
* `QP` takes $B$ as center in $R$. Leave it just the two edges to the old labels at positions $Q,P$ of the order $16,A,15,14,\ldots,1,B$. Add $0A$ to the near-star. In this order the remaining graph is $H_{18}$ minus the edges from 0 to 1 and 17, plus edges from 17 to $Q,P$.

In both changed cases $2\le P\le16$. For the second change we require $0\le Q<P$ and $Q\ne1$. In all cases labels in a word are single digits of `0123456789ABCDEFGHI`. Entry 0 of a parent word is 0. Each other position names the parent of that vertex. The reader checks the tree by its edges, independently of the root chosen to write it.

The earlier 39 records have the form `H center mask u v image`. These use actual labels, with $A=17$, $B=18$. The first four integers specify the center, its neighborhood as a bit mask, and the extra edge $uv$. The last word embeds $H_{16}$.

### How the search got here

First we tried to avoid the bad attachment by changing the shortened tree or its placement. An order-17 search still left thousands of pairs uncovered. The switch in Section 2 moved the difficulty to the even side. We reused placements from the order-18 search when their leaf edges worked, then searched jointly for the two largest even trees with a restriction on the leaf parents. Some pairs resisted. Allowing the two changes above left 113 pairs in a short pass, then eleven, then two. The last one used `a6`. Search limits explain those intermediate counts. The final proof uses only the positive witnesses.

## 5. Replay

From the repository root with Python 3.9+ and a C++17 compiler, run

~~~sh
python3 -IB certificates/erdos-743-parity/verify.py --through-18
python3 -IB experiments/codex-tree-lab-20261216/packing/leaves19.py
python3 -IB experiments/codex-tree-lab-20261216/packing/shift19.py
~~~

The last command starts by checking the restorations and four deliberately invalid cases. Add `--controls-only` to stop there. The full command verifies the [920 smaller graphs](destinations.md) once again, then pipes placements from the [C++ search](shift19.cpp) into the [Python reader](shift19.py).

There are 39 `H` records, 1,532 `X` placements and 433 changed hosts in the placement list. An `S` record places one verified 49-edge graph in the current 64-edge remainder. Subtraction must give a tree on sixteen vertices. The reader identifies both tree shapes by centroids and requires all 19,320 columns for each of the 64 rows, including the justified shortcuts. Duplicate explicit pairs are rejected. As a final negative control it deletes the last certified pair and requires coverage to fail. The reader needs no assumption that the search is exhaustive.
