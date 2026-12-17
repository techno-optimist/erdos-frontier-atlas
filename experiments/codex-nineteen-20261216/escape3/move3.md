# Reusing the earlier evidence for move III

**Finite lower bound for review.** Another fixed change of the even host works for at least **2,393,001,271 of the 2,393,110,440** pairs of trees of orders 18 and 16, with **every** choice of the smaller even trees. The computation here leaves 109,169 pairs open. At least 115,585 order-18 shapes and 8,847 order-16 shapes individually impose no condition on the other trees.

On labels $0,\ldots,18$ join distinct labels whose sum is less than 18. Move the edge $\{1,15\}$ to $\{1,18\}$. This is the 81-edge graph $E_3(18)$, abbreviated $E_3$. Under reversal of the labels its complement in $K_{19}$ is exactly the odd host for [move III](../escape/README.md). Each of the **11,090 additional spanning shapes** for that move therefore packs in $K_{19}$ with arbitrary smaller odd trees, any covered even pair and arbitrary other even trees. The spanning list can overlap the lists for other moves. Uncovered pairs here are gaps in the evidence.

## What transfers

Write $A$ and $B$ for the trees of orders 18 and 16. The first four steps reuse the [ordinary rectangle instructions](../../codex-tree-lab-20261216/packing/crossing.md). Each record gives a middle graph and a way to look for lower hosts. Every first placement must be made anew in $E_3$. Subtracting the middle graph leaves $A$ or $B$. Inside that graph the difference with a verified order-14 host gives the other tree. The two injections compose, so every compatible pair works with all smaller requests. As before the literal $H_{16}$ can instead be used directly as a verified order-16 host.

| Cumulative step | Pairs still open |
|---|---:|
| First 48,775 records | 1,041,064 |
| First 119,675 records | 855,621 |
| First 153,723 records | 722,018 |
| All 155,457 records | 715,131 |
| Largest star | 713,649 |
| Second star | 713,015 |
| Merger at order 16 | 703,022 |
| 36,443 earlier broad records | 119,961 |
| Direct use of $E_1(16)$ | 113,938 |
| 8,835 earlier records for single destinations | 110,661 |
| 2,556 more such records | 109,169 |

The [two star arguments and merger](twins.md) depend on the new result at order 16. In this host the ordinary merger requires a vertex of $A$ next to a leaf and a vertex of $B$ such that the two degrees sum to 17. This step covers 9,993 new pairs after the star cases.

The [broad records](wide.gz) were designed for a different root. Each is tried here with all 920 verified order-14 destinations. Together these remove 583,061 pairs from the open list. Another 6,023 pairs close by directly injecting $E_1(16)$ into $E_3$ and recognizing $A$ in the difference. The [first narrow list](r1.gz) and [second narrow list](pins.gz) use just the specified destination per record. See the [original formats](README.md#replay) for middle graphs and temporary lists of remaining pairs.

## Replay

First verify the lower hosts and both [star computations](twins.md#replay). The commands here reuse the older instructions, so the calculation in $E_1(18)$ itself is unnecessary. From the repository root with C++17 and zlib development headers, run

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/e3compact.cpp" -lz -o /tmp/move3_start
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/wide3.cpp" -lz -o /tmp/move3_broad
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/relay3.cpp" -lz -o /tmp/move3_more
/tmp/move3_start "$p" /tmp/move3-start.gz
/tmp/move3_broad /tmp/move3-start.gz "$p" "$s/wide.gz" /tmp/move3-broad.gz
/tmp/move3_more /tmp/move3-broad.gz "$p" "$s" /tmp/move3-base.gz
~~~

Run the steps in order. Only the preceding computation establishes each temporary input. The [first scan](e3compact.cpp) took about 1,355 CPU seconds and 341 MB. The [second](wide3.cpp) applies the [star and degree criteria](merge3.hpp), then the [broad placements](rect3.hpp), taking about 1,169 CPU seconds and 167 MB. The [last scan](relay3.cpp), including the [new order-16 destination](covered16.hpp), took about 15 CPU seconds. The final report should give 109,169 open pairs across 8,282 rows and 10,473 columns.

All three use graph operations, injection code and the shape catalogue shared with earlier checks. They are positive witness calculations and do not test impossibility. The optional additional arguments of the last reader describe later lists, using a leading B for trials with all destinations or N for a single destination per record. In subsequent runs with the previously checked base as input, a dash in place of the proof directory skips the three steps already counted there.
