# Allowing the first placements to depend on the 14-tree in move III

**Finite lower bound for review.** In $E_3$ at least **2,393,107,587** of the 2,393,110,440 pairs of the two largest even trees work with every smaller request. Among the 2,853 pairs left open, specifying the 14-tree too leaves **5,298,763 open triples**. Thus at least 7,559,830,581,197 of 7,559,835,879,960 triples work with arbitrary requests of orders 12 and below. These lower bounds carry over to $K_{19}$ with any of the 11,090 additional spanning shapes of [move III](../escape/README.md) and arbitrary smaller odd trees. The open lists describe the current evidence.

Write $A,B,T$ for the requested trees of orders 18, 16 and 14. Begin with the [open pairs](more3.md) in $E_3$. For each fixed pair $(A,B)$ make a set of choices of $T$. A shape earns credit only for a placement with all requests at orders 12 and below free. A union of sets is useful because different 14-trees can use different placements. We complete a pair only when all 3,159 shapes have been credited to that same pair.

## Earlier evidence in a new root

First apply the [merger](twins.md#merging-at-0) with $m=14$. This gives triples regardless of the 16-tree. The result for $E_1(16)$ supplies the smaller packing.

Next use the [412 conditional graphs](menu.txt) as well as the 920 universal order-14 destinations. Each conditional graph has 49 edges. An embedding of a verified 36-edge graph leaving $T$ in the difference credits that shape in the conditional graph. This step uses the [7,911 verified order-12 hosts](README.md#counting-pairs). The records in [the first](b1.gz), [second](b2.gz) and [third](changes.gz) lists are middle graphs from the other change of split. Re-embed them in $E_3$, then try the 1,332 possible destinations in each. Credit only what the destination supports.

Finally [reuse the direct partitions](carry3.hpp) of the earlier root $E_1(18)$. A record originally divided its edges into two trees and a residual graph $G$ of 49 edges. Keep $G$ and form a middle graph by adjoining just one of those trees. Try both choices. We need two fresh injections.

1. Embed the middle graph into $E_3$ with a tree of the appropriate size in the difference.
2. Embed $G$ into the middle graph with the other tree size in the difference.

The resulting tree shapes can differ from the old ones. We credit only these new pairs. Determine which choices of $T$ work in $G$ by subtracting verified order-12 hosts as above. We allow the full inventory for the [transfers](transfers.gz), and follow the [candidate lists](supplement.md#record-formats) for [third](third.gz) and [late](late.gz). The old choices never establish a placement in the new host on their own.

## Counts

| Step | Pairs still open |
|---|---:|
| Start | 3,215 |
| Merger at order 14 | 3,215 |
| First conditional list | 3,198 |
| Second conditional list | 3,004 |
| Third conditional list | 2,924 |
| 4,784 imported transfer records | 2,919 |
| 17,331 more imported records | 2,853 |
| 1,196 final imported records | 2,853 |

The merger alone credits 76,296 triples. The final imported records also improve some sets without completing any pairs. Of the remaining pairs, 189 have empty sets and 255 lack at most ten shapes each. They span 769 rows and 1,061 columns. The program took about 263 CPU seconds and 50 MB. It shares the catalogue and placement code with earlier replays.

## Replay

First run the [two earlier scans for this host](more3.md#replay), including their dependencies. Keep the final checkpoint. From the repository root, use a C++17 compiler and zlib development headers.

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/check3.cpp" -lz -o /tmp/move3_sets
/tmp/move3_sets /tmp/move3-open.gz "$c" "$p" "$s" /tmp/move3-sets.gz
~~~

The [reader](check3.cpp) writes the remaining pairs to the requested file. It also writes the sets for those pairs to `/tmp/move3-sets.gz.bits.gz`. Both files use gzip. Each [support record](pool3.hpp) is 400 bytes, in the order of the remaining pairs. The first three bytes and the next two bytes give the indices of $A$ and $B$ respectively, little-endian. The last 395 bytes hold one bit per credited 14-tree in catalogue order, starting at the low bit of the first byte. The unused top bit is zero. Only the preceding steps establish the completeness and validity of the checkpoint data.
