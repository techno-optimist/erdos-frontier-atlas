# Keeping the smaller requests flexible

**Follow-up.** The [final replay](finish.md) resolves all 157 pairs left at this stage.

**Finite computation for review.** The changed even host accepts at least **2,393,110,283 of 2,393,110,440 pairs** of the two largest even trees with every smaller even request. The **157** remaining pairs have only **4,493 triples** still open when we specify the 14-tree too. At least **7,559,835,875,467 of 7,559,835,879,960 triples** therefore work with all the remaining requests. At least 123,743 choices at order 18 and 19,287 at order 16 are individually unrestricted.

In particular, choose any of the 6,149 additional spanning trees for [move I](../escape/README.md), any smaller odd trees, any covered triple and any even trees from 12 down. Their edges pack in $K_{19}$ by combining the two complementary hosts. These counts concern this construction alone. The residual lists establish no counterexamples.

The root here is $E_1$. Start with the pairs of labels $0\le j<i\le18$ satisfying $i+j<18$, delete $\{1,16\}$ and add $\{1,18\}$. Write $A,B,T,R$ for the requested trees of orders 18, 16, 14 and 12 respectively. A pair is complete only if **every choice of all remaining even orders** can be packed with it. A triple is complete under the analogous quantifier from order 12 down. All trees use injective vertex maps and the images of their edge sets partition the 81 edges of $E_1$.

The starting point is the [7,481 open pairs](README.md). The [7-clique obstruction](brooms.md) rules out all 920 usual 14-destinations for 4,822 pairs. Of these, 3,852 have already been solved using destinations with exactly one missing edge in a seven-vertex part and with an independent complement. One detail of the count is worth making explicit.

## Three shortcuts in the first replay

The first calculation also used three ways to accept a pair without checking the seven-vertex part of a destination. None can account for any of the 3,852.

* The special [16-star column](star.md) cannot occur. The companion trees have maximum degree at most three.
* The [merger at order 16](join.md) requires two degrees summing to 17. Here the degree sum is at most 12, even allowing a broom of degree 10 with the path.
* Removing the broom cannot leave $H_{16}$ with isolated vertices. Otherwise the remainder has an eight-vertex clique whose complement in the vertex set is independent. Let $x$ be the broom center and $m$ its arm length. The [broom proof](brooms.md) puts $x$ at label 0 or 1. A clique containing $x$ can include at most $\lfloor m/2\rfloor$ mutually nonconsecutive arm vertices from $a_2,\ldots,a_m$, plus the one omitted label. Including $x$ that gives at most seven vertices, since $m\le11$. If $x$ is outside the clique, all its remaining neighbors are in it. There are at least $16-(18-m)=m-2$ of them, but at most $\lfloor m/2\rfloor+1$ are possible by the same independence bound. This fails for $m\ge8$.

The new calculation covers **all 4,822 excluded pairs** by allowing arbitrary 49-edge remainders. A separate filtered replay recovers **216 more pairs** under the original restriction. For at least **4,068** pairs, exactly one missing edge in the seven-vertex part is necessary and sufficient if the other labels must stay independent and placements can depend on the smaller requests. Whether one is enough for the remaining 754 is undecided.

## Reusing placements

For the 7,481 pairs we repeat the two conditional lists from the first computation to recover partial information. An embedding of a smaller graph into a larger one earns credit by an explicit edge subtraction and identification of the resulting tree. In particular, the lower search at order 14 uses the same 7,911 certified 36-edge destinations as before. Information for different placements can be joined only for the same requested trees.

In the two new middle-graph files, each record asks for a first and a second removal. [Pins](pins.gz) specify one of the 920 ordinary destinations. [Changes](changes.gz) use all 920 plus the 412 conditional graphs, as in the earlier `b1.gz` and `b2.gz` lists. The chronology of searches is irrelevant. For a fixed pair, reordering a union of verified sets of 14-trees cannot change the result.

The [transfer list](transfers.gz) instead specifies a partition of the root into $A$, $B$ and a graph $G$ of 49 edges. We can use this literal placement. We can also forget the first tree, keeping the middle graph and $G$. Every injection of the middle graph into the root that leaves a tree of the correct size can be paired with every injection of $G$ into that middle graph that leaves the other size. Composition gives a placement for each pair of shapes thus obtained. We check both orders of removal. This [reuse](uncouple.hpp) can replace either or both original shapes, while retaining the same possibilities for $G$.

The [third list](third.gz) also gives partitions of the root but uses the indicated placements of $A$ and $B$ only. In either list, every injection of a verified 36-edge destination into $G$ leaving $T$ proves that triple for all smaller requests. The [merger](join.md) at order 14 also gives triples directly, with no restriction on $B$.

## Allowing a choice at order 12

A [final list](suffix.gz) specifies $A,B,T$ and the 36 remaining edges $F$. We try the 4,358 certified 25-edge destinations of [hosts15.txt](../../../certificates/erdos-743-parity/hosts15.txt), [extra16.txt](../../../certificates/erdos-743-parity/extra16.txt) and [destinations.txt](../../codex-tree-lab-20261216/packing/destinations.txt), in that order. For each injection into $F$ leaving $R$, the resulting four requests work with all orders from 10 down. Take the union of order-12 shapes within a fixed triple. The merger at order 12 can also contribute to this union. Only a set of size 551 closes the triple. As before only a set of size 3,159 at order 14 closes a pair. A single uncovered triple would leave its pair open, even if it had 550 order-12 witnesses.

## Replay counts

| Step | New or repeated records | Pairs still open |
|---|---:|---:|
| [Earlier calculation](README.md) | | 7,481 |
| Pins | 2,556 | 4,303 |
| Earlier conditional lists | 7,142 | 4,303 |
| Changes | 3,478 | 3,027 |
| Transfers | 4,784 | 1,630 |
| Third list | 17,331 | 355 |
| Merger at order 14 | | 276 |
| Suffix list | 592 | 157 |

The earlier conditional lists do not close any of these pairs on their own. Their partial sets of 14-trees are used throughout the rest of the replay.

## Replaying the supplement

First replay the [earlier calculation](README.md), including its prerequisites. Keep the file `/tmp/changed-open.gz` produced by `tally.cpp`. From the repository root, with a C++17 compiler and zlib development headers, run

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/supplement.cpp" -lz -o /tmp/changed_supplement
/tmp/changed_supplement /tmp/changed-open.gz "$c" "$p" "$s" /tmp/changed-final.gz
/tmp/changed_supplement /tmp/changed-open.gz "$c" "$p" "$s" - 1
/tmp/changed_threshold "$s/menu.txt" /tmp/changed-final.gz
~~~

The first execution scans all 7,481 pairs. It writes the residual pairs in the earlier compressed format and the residual triples in `/tmp/changed-final.gz.triples.gz`, one line of three zero-based indices per triple. The run with argument 1 addresses the 970 open broom pairs alone, retaining only 49-edge remainders with a seven-vertex cover missing at most one internal edge. Every candidate cover vertex then has degree at least five. The [filter](profile.hpp) tests all subsets of seven such vertices, checking the cover and internal edge count. That run skips the mergers at orders 14 and 12. The final inventory check uses the `changed_threshold` binary from the earlier instructions to count the solved broom pairs in the unrestricted run. The [clique obstruction](brooms.md) excludes all ordinary destinations for those broom pairs. The earlier inventory check on `menu.txt` ensures every conditional graph in the middle-graph lists meets the one-edge requirement.

The unrestricted supplement took about 454 CPU seconds. Its final pair and triple lists agreed entry for entry with the search checkpoints. The [program](supplement.cpp) assumes the unaltered output of the earlier calculation. The starting counts alone do not establish its provenance. The positive checks share catalogue, graph and injection code with that calculation. They give no exhaustive test of failure.

### Record formats

All files use gzip. The two middle-graph lists retain the earlier 23-byte format. For a [direct partition](direct.hpp), visit only edges of $E_1$ in increasing order of $i$ and then $j$ with $j<i$. Assign ternary digits 1 to the edges of $A$, 2 to those of $B$ and 0 to the rest. Store five successive digits per byte, least significant first. Store the 81st digit in byte 17 increased by 192.

* A transfer record takes exactly these 17 bytes.
* A [third record](pack.hpp) then stores a single count from 0 to 16. Zero invites a search of all 7,911 destinations. Otherwise the count is followed by that many unsigned little-endian 16-bit indices. Number the order-12 universal rows of `extra16.txt` from zero, then continue with those of `destinations.txt`. An index restricts the search and cannot itself award credit.
* A [suffix record](suffix.hpp) appends seven bytes to the 17-byte partition. The first 49 bits in low-bit-first order select the 13 edges of $T$ among those marked 0, in the same edge order. Add 168 to the last byte as a marker.

## Concentration of the residual requests

Two unusually symmetric 16-trees account for 91 of the 157 open pairs. Shape 5160 has a center with five neighbors each supporting two leaves. It occurs in 59 open pairs and 721 open triples. Shape 6970 has a center with three neighbors each supporting four leaves. It occurs in 32 open pairs and 2,692 open triples. For the latter shape just three choices of the 18-tree, indices 87880, 122897 and 123770, account for 1,043, 557 and 512 open triples respectively. The compressed triple output gives the full list. The concentration describes a limitation of these searches and destinations.

## Discovery

We tried assigning the three host leaves to different trees and choosing the most constrained remaining label at each step. Initially we searched for the two requested trees with a specified family of destinations. The later searches fixed the third or fourth requested tree as well. We grouped lower destinations by degrees and adjacencies on their first six or five vertices. At a further label, the possible neighborhoods in that cover are just subsets, so a bit set can track which candidate destinations still have the required multiplicities. Within each tree we delayed deciding which particular leaf to use until the internal vertices were placed.

For hard requests we also sampled 36-edge graphs by extending known 25-edge destinations with an 11-edge star, sometimes skipping old vertices. A proposed 36-edge graph need only cover part of the order-12 catalogue to be useful. The replay uses the actual remaining graph, independently of how a candidate was chosen. Fixed search budgets, orderings and failed attempts do not enter any acceptance test.
