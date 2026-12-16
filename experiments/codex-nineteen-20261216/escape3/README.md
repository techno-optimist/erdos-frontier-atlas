# Changing one edge in the even host

**Complete for this host.** The [next step](supplement.md) reduces the 7,481 gaps below to 157, and [the final step](finish.md) checks all 4,493 outstanding triples. This gives **every one of the 2,393,110,440 even pairs** with arbitrary smaller even trees. See [what this adds at order 19](../escape/extended.md).

**Computational lower bound for review.** For at least **2,393,102,959 of the 2,393,110,440** pairs of free trees on 18 and 16 vertices, the [changed host](../escape2/README.md) accepts the pair with every choice of the smaller even trees. This leaves **7,481** pairs without a complete witness in this computation. At least 122,272 choices of the 18-tree admit every smaller request. At least 17,111 choices of the 16-tree impose no restriction on the other orders.

The changed host $E_1$ starts with edges between distinct labels summing to less than 18 on $0,\ldots,18$. Move the edge from 1 to 16 so it now joins 1 to 18. The complementary edges of $K_{19}$ give exactly [move I](../escape/README.md) on the odd side. So any of the 6,149 additional spanning shapes for that move works with **any** smaller odd trees and **any** of the covered even pairs and their suffixes. These counts can overlap other constructions. Unrestricted order 19 remains open in this calculation.

## A different changed host

[Two interchangeable leaves](twins.md) link the first move at order 16 to the third move at order 18. The smaller changed host accepts every even request through 16. This handles every case of the third move with an 18-star, and a separate test gives the entire 16-star column. The third move has its own unresolved cases.

## A barrier to a single destination

The [broom argument](brooms.md) gives **4,822** pairs where using any of the [920 verified 14-hosts](../../codex-tree-lab-20261216/packing/destinations.md) is impossible, regardless of the search budget. A 7-clique and an independent complement are already too restrictive. Yet this calculation resolves **3,852** of those pairs by letting the placements depend on the 14-tree.

For each of those 3,852 pairs the least possible number of missing edges in the seven-vertex part is **exactly one**, if the complementary part must remain independent and the placements can depend on the 14-tree. Every additional graph in this replay has twenty of the twenty-one edges on its first seven labels, and its other labels are independent. The [inventory check](threshold.cpp) tests this and counts the covered members of the four excluded broom families in the checked output. For the other 970 pairs this computation does not decide whether one missing edge is enough.

Two other arguments use the older packing for $H_{16}$. The [16-star column](star.md) now works in its entirety. A [merger at label zero](join.md) gives a sufficient condition covering 4,389 further pairs. It can also be used with a smaller order, though only the condition on the 16-tree is counted here.

## Counting pairs

Write $A$ for the 18-tree and $B$ for the 16-tree. In a first placement, subtract a 64-edge graph $X$ from $E_1$ leaving $A$, or a 66-edge graph $Y$ leaving $B$. In the middle graph subtract a 49-edge graph $U$, leaving the other tree. The two injections compose, so we can pair **every** first success with **every** compatible second success for that middle graph. Each tree has to be connected, with the stated number of edges and vertices. Trees can share vertices.

| Step | New middle graphs in the step, counting repeats | Pairs remaining |
|---|---:|---:|
| [Earlier list](../escape2/README.md) in the changed host | 155,457 | 993,668 |
| 16-star column | 0 | 992,984 |
| Merger | 0 | 988,595 |
| 1 | 620 | 754,913 |
| 2 | 1,167 | 495,042 |
| 3 | 3,616 | 303,485 |
| 4 | 5,001 | 190,723 |
| 5 | 6,602 | 106,153 |
| 6 | 5,334 | 70,753 |
| 7 | 6,112 | 45,014 |
| 8 | 7,991 | 27,929 |
| Broom samples with the conditional list | 5,026 | 20,044 |
| Further samples with the conditional list | 2,116 | 18,220 |
| One destination per middle graph | 8,835 | 7,481 |

Passes 1 through 8 try all 920 destinations. The last pass requests a particular one for each record. In both cases every smaller even request is valid by the previous certificate.

The two conditional passes try the same 920 destinations plus **412** other 49-edge graphs in [the additional list](menu.txt). For each additional graph form a set of order-14 tree shapes. Credit a shape only after finding a 36-edge subgraph with a lower proof and checking the edge difference. The lower inventory contains 4,432 universal graphs from [extra16.txt](../../../certificates/erdos-743-parity/extra16.txt) and 3,479 from [destinations.txt](../../codex-tree-lab-20261216/packing/destinations.txt). Thus any tree shape credited there works with all orders from 12 down.

For each **fixed** $(A,B)$ take the union of these sets over its valid placements. All 3,159 shapes are required before marking that pair complete. The choices can depend on the tree of order 14. The two largest trees can therefore be placed differently in two solutions with different 14-trees. The check never combines sets for different pairs.

## Replay

The lower inventory, the old rectangles and the star column are dependencies. Follow the [earlier instructions](../escape2/README.md) to validate the lower inventory and run the short star replay, then check the [supplement](star.md) and the [merger](join.md). The calculations below assume those inputs and results. They can use the smaller memory footprint of this version in place of the earlier rectangle scan.

From the repository root with a C++17 compiler and zlib development headers, run

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/compact.cpp" -lz -o /tmp/changed_base
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/tally.cpp" -lz -o /tmp/changed_pairs
/tmp/changed_base "$p" /tmp/changed-base.gz
/tmp/changed_pairs /tmp/changed-base.gz "$c" "$p" "$s" /tmp/changed-open.gz
c++ -std=c++17 -O3 -I"$c" "$s/threshold.cpp" -lz -o /tmp/changed_threshold
/tmp/changed_threshold "$s/menu.txt" /tmp/changed-open.gz
~~~

Run all three steps. The temporary file between them is a checkpoint, and the second command alone cannot establish its provenance. Allow about an hour of CPU time for the upper scans. The first scan used about 341 MB of memory. Rechecking the lower certificate is separate.

[compact.cpp](compact.cpp) uses one bit per pair, indexing both types of rectangle by rows. It recomputes the original 993,668 gaps in the changed host. The checkpoint and final output are gzip streams, with a length for each row followed by gaps between successive uncovered column indices. Start with previous column $-1$, add one plus the next gap, and store the result as the new previous column. All values use unsigned base 128, least significant group first, with bit 7 set if more groups follow. Row and column indices start at zero in the [tree catalogue](../../../certificates/erdos-743-parity/trees.hpp).

[tally.cpp](tally.cpp) applies the rest of the evidence in table order. The [binary format](marks.hpp) for a middle graph uses a 23-byte record, bits numbered from zero starting at the low bit of the first byte. The first 171 bits give the edges $(i,j)$ in increasing $i$ and then increasing $j$, for $0\le j<i<19$. Bit 171 is one for $X$ and zero for $Y$. Bits 172 through 181 give the zero-based destination index, used only in the last pass. Index zero is $H_{14}$, followed by the order-14 universal rows of the earlier destination file. Bits 182 and 183 are zero and one. The records are gzip-compressed in [wide.gz](wide.gz), [b1.gz](b1.gz), [b2.gz](b2.gz) and [r1.gz](r1.gz). The first three columns of each line of the additional list are search metadata. The remaining decimal integers are adjacency masks. No count or declared support in that file earns credit.

The [first search](broad.inc) adapts the [earlier trie](../../codex-tree-lab-20261216/packing/crossing.cpp) to allow 19 live vertices. For conditional records the [second search](down.hpp) and [lower search](shelf.hpp) also allow missing edges among the distinguished vertices. The [union check](splits.hpp) keeps one bit per 14-tree per surviving pair. Any filter can discard candidates. Positive results require a new subtraction with the indicated injection and tree identification before acceptance. The programs share graph operations, shape recognition and some injection generators with the earlier work. They are not independent verification of the lower certificate.

## Search history

The earlier rectangle instructions were designed for the ordinary half. For the next eight lists we targeted actual missing pairs with a [role assignment search](../../codex-tree-lab-20261216/packing/discovery.md). Each of the three residual host leaves has a unique owner. We tried assigning all three to $A$, or two to $A$ and the other to $B$ or to the destination. We tried both orders of removal, first estimating gains for just the successful destination and then trying all 920 with the retained middle graph. For example, in pass 3 the successful narrow choices closed 25,573 gaps. Trying the same middle graphs with the whole inventory closed 191,557.

For the conditional inventory, insert a new 13-edge star into a known 36-edge destination, sometimes omitting a vertex of its six-vertex cover. Group by the degrees and mutual adjacencies on the resulting seven-vertex cover. We sampled graphs from these groups, favoring broad support and then adding options for difficult shapes such as 185 and 506. No claim of exhaustive generation is needed.

For the first conditional pass we sampled arms in the changed host, fixing a broom center at 0 or 1 and requiring the other leaves to be adjacent to the center. In the second pass we tried more general placements. Start by assigning the host leaves. Fill the remaining independent positions in increasing order of their host degrees. When a tree vertex is placed there, assign its as yet unplaced neighbors to free clique labels in the required prefix. The remaining clique labels are unrestricted. Finally we returned to targeted pairs with different search orders and budgets. A timeout or unsuccessful sample says nothing about the existence of a packing.
