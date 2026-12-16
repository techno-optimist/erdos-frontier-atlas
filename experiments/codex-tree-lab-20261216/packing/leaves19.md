# Seven holdouts at order 19

**Finite result for review.** Fix the tree on 17 vertices to be a star. Choose any one tree at each of the other sizes through 19. They pack into the complete graph on 19 vertices. This leaves **142,232,419,047,298,707,222,002,289,386,412,408,000** sequences of unlabelled shapes. The restriction matters. This experiment covers one column of the table indexed by the trees of orders 19 and 17.

If the star were the largest or second largest tree, the [classical reductions](merge.md) and the [order-18 result](../../../certificates/erdos-743-parity/README.md) would already suffice. The third largest tree is different. After pruning two leaves we can have a constraint on **where** one particular vertex must go.

## Where the leaves land

Use the graph $H_n$ joining distinct labels $0,\ldots,n-1$ when their sum is less than $n$. Its complement, after reversing the labelling, is an isolated vertex and $H_{n-1}$. Thus the even orders in $K_{19}$ can use the existing proof for $H_{18}$. We only need to handle the odd orders in $H_{19}$. Here are the [two moves](merge.md#a-complete-description-when-the-next-tree-is-a-star).

1. If a leaf of $T_{19}$ has a neighbor of degree two, remove the leaf and its neighbor. Pack the shortened tree and the requests of orders 15 down in $H_{17}$ using the existing odd proof. Shift every label up by one, restore the degree-two vertex at 0 and its leaf at 18. After restoring the two edges there are sixteen unused edges at 0. They give the requested star. This works for 299,089 of the 317,955 shapes.
2. Otherwise remove two different leaves. Pack the shortened tree in $H_{17}$ so that the parent of the first leaf is at 0. Keep that label and shift the others up by one. Restore the first leaf at 18 and the other at 1. Label 1 sees all seventeen old vertices, so the second attachment is free, even to the same parent as the first. The sixteen remaining edges at 1 give the star.

In both cases the subgraph on the seventeen old labels is exactly $H_{17}$. In the second move, the choice of which two leaves to prune is allowed to depend on the smaller requests. That freedom is important in the computation.

## The search

Start with a row for each of the other 18,866 shapes of order 19 and a column for each of the 7,741 trees on fifteen vertices. Reuse the [rectangles](../../../certificates/erdos-743-parity/rectangles.txt) from order 17 but keep track of label 0. This leaves 5,140 pairs to find witnesses for.

Next try to place the shortened tree and the fifteen-vertex tree together. We searched for a remainder with 42 edges known to support all smaller odd requests, grouping candidates by the graph on a six-vertex cover and the degrees there. When one placement works, retain its shortened tree and try other fifteen-vertex trees against it. The [supplement](leaves19.txt) records 1,243 such first placements with candidate blocks. Seven pairs remain.

The two remaining large shapes have particularly few choices for the shortened tree with the first parent marked.

* Join two vertices by a path of length two and give each of its endpoints eight leaves. We can prune on the same side or on opposite sides. This accounts for two pairs.
* Attach six neighbors to one hub, each with two leaves of its own. Pruning twice from one branch would put a newly exposed leaf at 0. But every spanning tree of $H_{17}$ must use edge $0,16$ and connect that pair to the rest, so 0 cannot be a leaf. This leaves just one rooted choice, pruning from different branches. This accounts for five pairs.

For those seven pairs we changed the question. For each *particular* tree on thirteen vertices, can we leave room for that tree and an arbitrary continuation from eleven down? We tried reversing the deletion of a star from known eleven-level blocks to generate candidate hosts for this search. A collection of 29 joint placements suffices. The evidence is positive. A gap at an earlier stage only records the limits of that particular search.

## Replay and trust boundary

From the repository root, with Python 3.9+ and a C++17 compiler, run

```sh
python3 -IB certificates/erdos-743-parity/verify.py --through-18
python3 -IB experiments/codex-tree-lab-20261216/packing/leaves19.py
```

The first command establishes the prerequisites $H_{17}$ and $H_{18}$. The second takes a few more minutes. Use `--controls-only` on the second command for a quick check of the two restorations, a duplicate image, a missing edge, the reverse slot and the stream boundary.

The [producer](leaves19.cpp) reads the same lower graph lists as the order-17 proof. In the supplement each parent word has one character per host label in `0123456789ABCDEFG`. A root points to itself and `-` is unused. One word is followed by zero-based level-13 block numbers. A line beginning with `D` instead has two words and level-11 block numbers. These numbers only guide search. The [checker](leaves19.py) receives explicit injections through a pipe and identifies every tree itself by centroids using [stream.py](../../../certificates/erdos-743-parity/stream.py). It does not trust the producer's catalogue order, coverage counts or search heuristics.

The lower proof, ending at `LEAVES19`, has 22,841 blocks and 2,264,947 injections. The upper part uses these records.

* `H` takes a copy of $H_{15}$ in $H_{17}$ for each `A` injection, leaving the shortened tree. This handles all columns.
* `F` gives a 56-edge graph. Each `A` embeds it in $H_{17}$ leaving the shortened tree. Each `B` embeds a universal level-13 block in it leaving a fifteen-vertex tree.
* `R` reverses those choices with a 58-edge graph. Each `A` embeds a universal level-13 block in it leaving the shortened tree. Each `B` embeds the graph in $H_{17}$ leaving a fifteen-vertex tree. Every `B` must send the same declared vertex to 0. Otherwise the rows could depend on the column.
* `D` gives both trees directly in $H_{17}$. Each `L` embeds a universal level-11 block in the residual graph leaving a thirteen-vertex tree. For a given row and column the union across such placements must cover all 1,301 shapes of order 13 before that pair earns credit by this route.

In every case, to recover the possible rows, attach one leaf to the prescribed vertex of the shortened tree and one to each possible old vertex in turn. Keep the columns in a bit set for each row. Acceptance requires all **2,461,289,655** pairs of orders 19 and 15, counting the pendant cases too. The recorded run used 11,096 products, 127,261 left and 2,377,977 right witnesses, and 16,647 injections in the direct step. Omitting all `D` and `L` records while keeping `END` makes the checker reject with seven pairs missing. No raw proof stream needs to be stored.
