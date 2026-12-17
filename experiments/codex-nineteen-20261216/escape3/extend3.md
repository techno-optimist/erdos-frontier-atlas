# Which open pairs benefit from another partition?

**Computational lower bound for review.** The host $E_3$ accepts at least **2,393,108,517 of 2,393,110,440** pairs of trees on 18 and 16 vertices with every smaller even request allowed. With the 14-tree specified, at least **7,559,834,787,517 of 7,559,835,879,960** triples work with arbitrary smaller even trees. Both statements give packings in $K_{19}$ with any of the 11,090 additional spanning shapes of [move III](../escape/README.md) and any smaller odd requests. No impossibility conclusion follows from the remaining gaps.

The [preceding search](end3.md) left 2,269 pairs of trees of orders 18 and 16 with 3,167,589 triples still open after specifying the 14-tree. Some pairs had few verified choices at order 14. Others were nearly complete. We tried two different priorities.

* Start with pairs missing many choices. Place the three largest even trees together with a verified order-12 host. Try the missing 14-trees in catalogue order, beginning with the star if still needed. Keep at most three new partitions per pair in this pass. The [3,640 direct records](gaps3.gz) give positions of the two largest trees and directions for trying order-12 hosts inside the remaining 49 edges. Each resulting 14-tree can use every smaller even request.
* For each remaining pair, look at the 14-trees it still lacks. Among the 412 conditional graphs, prefer groups offering many of those choices. Use the [735 resulting middle graphs](choices3.gz) with all 920 universal and 412 conditional destinations. A record can benefit other pairs too, through the two independent injections described in [the earlier work](move3.md#what-transfers).

Both passes use the same formats and positive checks as the preceding search. To finish a pair we still require every one of the 3,159 order-14 shapes. The first pass is useful even though it completes few pairs on its own.

| Step | Open pairs | Open triples |
|---|---:|---:|
| Earlier calculation | 2,269 | 3,167,589 |
| Direct records | 2,267 | 1,831,451 |
| Conditional middle graphs | 1,923 | 1,092,443 |

The 1,923 remaining pairs span 645 rows and 753 columns. Of these pairs, 585 lack at most ten choices of the 14-tree and 11 have no choice established.

## Replay

First run the [preceding replay](end3.md#replay), retaining the reader and both outputs. From the repository root run

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
/tmp/move3_extend /tmp/move3-paths.gz "$c" "$p" "$s" /tmp/move3-next.gz \
  P"$s/gaps3.gz" C"$s/choices3.gz"
~~~

The replay took about 96 CPU seconds and 51 MB. Its remaining pairs and all their sets of order-14 shapes agreed exactly with the discovery run. Both use the same underlying graph and catalogue code.
