# Two trees out of 81 edges

A first pass through the two largest even requests on 18 vertices. This file records the result of **one fixed list** of placements. It is useful as a reproducible starting point for experiments on the remaining pairs.

Take $H_{18}$ on labels $0,\ldots,17$, joining distinct labels with sum below 18. This host has 81 edges. A row asks for an unlabelled tree $R$ on 18 vertices and a column asks for one $B$ on 16. Each covered cell permits **every** choice of subsequent trees on 14, 12, 10, 8, 6, 4 and 2 vertices.

| First pass | Count |
|---|---:|
| Rows × columns | 123,867 × 19,320 |
| Pairs | 2,393,110,440 |
| Pairs covered | 2,392,631,118 |
| Pairs left | 479,322 |
| Fully covered rows | 53,100 |
| Fully covered columns | 7,683 |

At any covered cell we can take arbitrary odd orders as well. On labels 1 through 17 the complement is $H_{17}$ in reverse order, and 0 is isolated. Use the [odd certificate](../../../certificates/erdos-743-parity/PAIRS.md) independently there. Thus this list alone handles **21,749,099,586,070,035,085,356,215,206,033,472,880** sequences at order 18. The count multiplies the covered cells by the product of the tree counts at every other order. Each sequence counts once, regardless of its number of placements.

No negative conclusion follows from an empty cell here. For instance the column asking for a star of order 16 still has gaps in this list, but [another argument](leaves18.md) covers the whole column.

## Why rectangles?

Fix a graph $G$ with 64 edges. Every injection of $G$ into $H_{18}$ which leaves a tree $R$ certifies one way to meet a row request. Independently, every injection of a [certified 49-edge graph](destinations.md) into $G$ which leaves a tree $B$ certifies a way to meet a column request. The injections compose. As long as the middle graph is the same, *any* of the row witnesses can go with *any* of the column witnesses.

We also use the opposite direction, going through a graph with 66 edges, removing $B$ before $R$. The special 64-edge graph $H_{16}$ accepts every column directly by the [even certificate](../../../certificates/erdos-743-parity/README.md).

The [48,775 instructions](crossing.txt) use three fields.

1. `X` means remove $R$ first. `Y` means remove $B$ first.
2. Start with $H_{16}$ on labels 0 through 15, with two more edges $0\,16$ and $0\,17$ for `Y`. Read the word in pairs of letters, `a` through `r` for labels 0 through 17. Toggle the indicated undirected edges. A dash leaves the base unchanged.
3. Decimal indices select possible 49-edge graphs. Index zero is $H_{14}$, followed by the other universal graphs at level 14 in the order of the [extension](destinations.txt). A star selects all 920. `H` uses the direct $H_{16}$ certificate and is checked against the actual middle graph.

## How we looked

The first stock came from placing the 16-star on top of a possible last graph and asking which 18-trees were left. This gets cheap coverage of many columns other than the star. We also perturbed $H_{16}$ and its two-leaf extension, exchanging absent edges for present ones. When progress slowed we sampled placements of individual difficult requests with the [nested-neighborhood criterion](discovery.md). Trying both directions was important. After 9,367 useful rectangles, 40,245,028 cells were still open. The next batch came from the opposite direction.

Discovery recorded only rectangles which gained at least one cell. In a second pass, for each middle graph we retained a greedy list of children sufficient to recover that gain. Above 70 children we used the shorter all-children instruction. There are 16,277 such instructions. This process made no attempt to find a minimum cover.

## A second pass

The next search starts with **two specific trees at once**. For a still empty cell, try to color each of the 81 edges red, blue or reserved. The red and blue graphs must realize the two trees, and the reserved graph must be one of the 920 allowed destinations. This search reuses the [simultaneous placement idea](discovery.md).

Each label of $H_{18}$ gets three roles, one per color. Their degrees must sum to the host degree, including two degree-zero roles for the order-16 tree. Pool the leaves in each tree. Require every edge between its named internal vertices, and leave the assignment of particular leaves to the end. The seven largest degrees in the reserved graph name a clique. For its other vertices record only which clique members they touch. Keep a bit for each possible destination and discard it as soon as some required neighborhood appears too often. At a complete assignment it remains to resolve any edge that could take either tree color. Try both choices subject to the remaining degrees.

A single coloring gives two possible rectangles, by removing the red or the blue tree first. Keep whichever has the larger gain for this cell and use just this one destination in that rectangle. The final [70,900 instructions](continued.txt) are sorted by removal order to make verification cheaper.

Together the two lists cover **2,392,911,588 pairs**, with 90,338 complete rows and 10,745 complete columns. Of the remaining 198,852 cells, 607 lie in the separately settled star column. The individual search was cut off after a small node budget. Neither the cutoff nor the solver is used to justify coverage.

## Replay

From this directory run

~~~sh
python3 -IB crossing.py --controls-only
python3 -IB crossing.py
python3 -IB crossing.py --second
~~~

Use Python 3.9 or newer and a C++17 compiler supporting GCC or Clang bit operations. The last command checks both lists together. For the first list alone use the second command. Both include the controls and the [independent Python check of all smaller destinations](destinations.py). Allow tens of minutes and about 1 GB of working memory. Intermediate placement streams stay in memory. To check the odd side run the [order-17 replay](../../../certificates/erdos-743-parity/README.md) separately.

In the full first pass the reviewer checked 40,806,051 first placements and 50,905,792 second placements. Repeated shapes across different rectangles count separately.

The [search](crossing.cpp) shares prefixes of the independent-side neighborhoods across children. Its pruning can only omit witnesses. The [acceptance code](paired18.hpp) checks every offered injection, removes actual edges, checks connectedness on the required support, and identifies the resulting tree by a sorted rooted word at a center. The [catalogue](../../../certificates/erdos-743-parity/trees.hpp) starts with one vertex and adjoins a leaf at every vertex of each previous shape. Deleting a leaf proves completeness inductively.

A bit per pair records the union. We transpose when the order changes, checking the missing count, and mask padding bits at the end of each row. The [controls](crossing_controls.cpp) exercise both sides of 64-bit boundaries, a triangle plus a disjoint edge, invalid injections and an unauthorized shortcut. The generator and reviewer share graph primitives and the tree catalogue. This is a computational argument for review. Independent reproduction would be valuable.
