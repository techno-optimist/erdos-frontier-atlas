# Returning to universal destinations in move III

**Computational lower bound for review.** With every smaller even tree allowed, the host $E_3$ accepts at least **2,393,109,937 of 2,393,110,440** pairs of trees of orders 18 and 16. After specifying the 14-tree too, at least **7,559,835,669,489 of 7,559,835,879,960** triples work with every smaller even request. Each result applies in $K_{19}$ with any of the 11,090 additional spanning shapes of [move III](../escape/README.md) and arbitrary smaller odd requests. These spanning lists can overlap other constructions.

The [previous calculation](extend3.md) left 1,923 pairs and 1,092,443 triples open. It often took different placements of the 18-tree and 16-tree for different choices of the 14-tree. We returned to the simpler question of whether a pair could leave an order-14 host certified to accept *every* smaller request, including the 14-tree.

For each targeted pair, look for the two trees together with one of the 920 universal destinations. Keep the destination choices in a bit set, updated as positions for its vertices and their neighbors become fixed. Vary the assignments of the two host leaves and the order of the trials, and spend more time on the remaining pairs in the second pass. A hit gives two possible middle graphs, according to which tree goes first. Keep one, favoring the larger gain among open pairs and considering how many open pairs involve the resulting shapes.

During discovery we tried the selected universal destination again with its middle graph to cover other pairs. A first pass supplied 744 records and left 1,034 pairs open. A second supplied 348 records and left 614. For the final count, the [combined list](focused3.gz) allows the [reader](end3.cpp) to try every one of the 920 universal destinations and the 412 conditional ones from the preceding calculations. These broader trials close another 111 pairs. For credit we require the [two injections](move3.md#what-transfers) and count only those 14-trees supported by the destination. A pair completes once all 3,159 shapes are covered.

The replay leaves **503 pairs** across 137 rows and 264 columns, and **210,471 triples**. Of these pairs, 194 lack at most ten choices of the 14-tree and three have no choice established. These counts describe gaps in the evidence. No search failure proves impossibility.

## Replay

First run the [preceding replay](extend3.md#replay), retaining the same reader and both outputs. From the repository root run

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
/tmp/move3_extend /tmp/move3-next.gz "$c" "$p" "$s" /tmp/move3-focus.gz \
  C"$s/focused3.gz"
~~~

The reader uses the existing 23-byte middle graph format. In this mode it ignores the single destination field. It took about 68 CPU seconds and 48 MB. All remaining pairs were in the discovery gap list. The check shares catalogue and placement code with earlier work.
