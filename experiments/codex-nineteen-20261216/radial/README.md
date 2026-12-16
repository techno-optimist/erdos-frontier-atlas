# Trees of height two without leaves at the center

**All 4,698 pairs work, with no conditions on the other trees.** [Allowing leaves at the center](diameter/README.md) gives a larger test.

Fix two trees, one on 19 vertices and one on 17. In each tree put a center next to at least two hubs. Give every hub at least one leaf of its own. No leaf is attached directly to the center. Can we pack these two trees together with **every** choice of all the other orders?

Each shape is specified by a partition of the order minus one into parts of size at least two, with at least two parts. A part consists of the hub and its leaves. The center is unique, so there is no overcount. We write the **leaf counts** in decreasing order using hexadecimal digits. For example `A32` is a center with hubs carrying 10, 3 and 2 leaves. This gives 87 shapes at order 19 and 54 at order 17, or **4,698 ordered pairs**.

## Where the witnesses come from

Take the union in the order below. Each row counts only the pairs it adds. These totals overlap with the much larger [product calculation](../products/README.md).

| Argument | New pairs |
|---|---:|
| [Direct placements](direct.txt) leaving one of the [505 destinations](../destinations/BANK.md) | 4,317 |
| [Strict removal](../escape/README.md#the-usual-split) with the copy of the 17-host checked explicitly | 69 |
| [At most three nonleaves](../three/README.md) in the spanning tree | 29 |
| [Degree at least 13](../../codex-tree-lab-20261216/packing/branches19.md) in the 17-tree | 10 |
| [Twelve families](../adaptive/README.md) excluded by the 505-graph test | 12 |
| [Two rows](#two-rows) | 3 |
| [First adaptive batch](first.txt) | 92 |
| [Second adaptive batch](second.txt) | 144 |
| [Seven deep searches](last.txt) | 7 |
| [A missing edge between centers](../hinge/README.md) | 15 |
| **Total** | **4,698** |

The [three-hub argument](../fusion/grow/nineteen.md) also applies to `A32`. Its row is already covered here.

### Direct removal

An entry of [direct.txt](direct.txt) gives two shapes followed by two parent words. The latter are on the **same** labels in the half graph $H_{19}$, where distinct labels add to less than 19. Each word has 19 symbols. Labels 0 through 18 use the alphabet `0123456789ABCDEFGHI`. A root names itself. A dash marks absence.

The checker removes the two trees edge by edge, recognizes each from its center and rooted branches, then identifies the remainder by degrees and neighborhoods. The seven high vertices must form a clique with degrees 14 down to 8. The others must have edges only to that clique. Sorting the masks of their nonempty neighborhoods gives a complete isomorphism test here. The [lower proof](../destinations/BANK.md) accepts all odd orders from 15 down in each of the 505 graphs. The even orders fit in the complementary half by the [earlier result](../../../certificates/erdos-743-parity/README.md).

The [joint search](../products/direct.cpp) tried each pair with a budget of 18,000 nodes and revisited the unresolved cases with 950,000. It found 4,048 placements in the first pass and 269 more in the second. Some of the remaining pairs are provably [outside this method](../fusion/cut/README.md). The budget by itself tells us nothing about impossibility.

## Two rows

This extends the [four switches](../escape/README.md#a-choice-the-smaller-trees-must-give-us). First take **any** packing of the even orders in the complement of $H_{19}$. For $2\le y\le9$ the edges in row $y$ join $y$ to $18,17,\ldots,19-y$. Mark the ones belonging to the 18-tree. At least one is marked, since the 18-tree uses every nonzero vertex.

Pick any two distinct such rows. At least one has an unmarked edge. Otherwise the 18-tree contains a four-cycle through both row labels, 17 and 18. In the row with both types, move either all marked edges or all unmarked edges to label 0. For the marked set this just replaces $y$ by the unused label 0 throughout the 18-tree. For the unmarked set make the replacement in every other even tree containing $y$. Either choice preserves all even shapes and gives a new odd host.

It suffices to exhibit a placement of the two requested odd trees for each **unordered** nontrivial split of either row, in each case using one specified side for the move. For row $y$ there are $2^{y-1}-1$ such splits. This gives the following small certificates.

| 19-tree | 17-tree | Rows | Splits to check |
|---|---|---|---:|
| 43222 | 6411 | 3, 4 | 10 |
| 55111 | 6222 | 2, 5 | 16 |
| 73111 | 32222 | 4, 5 | 22 |

In [moves.txt](moves.txt) the two shape codes are followed by $y$, a decimal mask $m$ and two parent words. For each set bit $t$ of $m$ remove the edge from 0 to $18-t$ in the odd half and add the one from $y$ to $18-t$. Check the two words and the destination on that changed host. The checker requires every split, identifying complementary masks only for the list of required splits. It removes edges using the actual side in the file.

The first search tried all 26 changed hosts from rows 2 through 5 with 5,500 nodes per placement on the 261 pairs left after the first five arguments and one already covered high-degree case. None of those pairs had the full two-row test in that pass. We retried selected gaps with budgets of 41,000 and 70,000. Those trials give the three examples above.

## First adaptive batch

Here a candidate need only work for **some** of the smaller trees. For each pair we sampled possible remainders with a high clique, keeping the low masks flexible. We favored fewer active labels and smaller deviations from nested neighborhoods. Of 28 shortlisted candidates per pair at most nine entered the first trial. For each missing 15-tree we tried placing it and a 13-tree jointly to reach a certified graph for order 11. This can create new partial children at order 13. [The earlier example](../adaptive/README.md) explains why taking a union of choices works.

[The upper words](first.txt) are in the same format as the direct list. Each remainder is matched in order to an order-15 block in the [lower instructions](first.xz.txt). The 824 placements group into 93 pairs, one also covered by the two-row argument. The replay checks every placement, then checks the full language of smaller choices separately for each pair. It checked 36,009 blocks and 9,233,784 injections.

## Beyond nine choices

We tried up to 28 candidates per pair on 169 pairs. Of these, 132 passed. Fifteen others each had only one to three missing 15-trees. For each gap we tried up to 135 more upper placements, testing the order-13 requests under each missing 15-tree. This closed all fifteen. The [upper words](second.txt) and [lower instructions](second.xz.txt) give 3,499 placements for 147 pairs. Three pairs already had proofs by the earlier arguments. This replay checked 43,782 blocks and 13,717,844 injections.

Of the remaining 22 pairs, the [missing-edge construction](../hinge/README.md) handles fifteen with 683 upper placements. To combine the counts, the checker extracts the accepted tree IDs, generates their adjacency lists and recovers the actual branch counts. The numbering used by a search need not be trusted.

For the last seven we increased the shortlist to 235. Consider `33322` against `33221` (catalogue IDs 76895 and 10525). The earlier list of 28 left 871 uncovered 15-trees. The longer list left **one** after the first pass. Allowing the 13-tree to affect the placement of that last 15-tree finished the pair. The [seven lists](last.txt) retain 280 upper placements in all. Their [lower instructions](last.xz.txt) check in 25,556 blocks and 3,299,802 injections.

All seven have [another proof using a missing center edge](../hinge/SEVEN.md). That proof is optional and contributes zero to the total above.

## Replay

Use Python 3.9 or later with LZMA and a C++17 compiler. The [checker](check.py) derives both catalogues from integer partitions. It uses the [independent parity reader](../../../certificates/erdos-743-parity/stream.py) for the adaptive batches. The [controls](controls.py) exercise nine rejection cases. The short command checks the first six arguments here, taking the linked lower and earlier results as inputs. The full command also regenerates and checks the adaptive injections and requires the union to cover the rectangle. For a separate check, use `--batch` with `first`, `second`, `last` or `hinge`. Each such check adds just that batch to the short command.

~~~sh
python3 -B controls.py
python3 -IB check.py --quick
python3 -IB check.py
~~~
