# Two spiders at order 19

A spider has at most one vertex of degree greater than two. It may have as many legs as it likes, of any positive lengths. Include the path.

**Take a spider on 19 vertices and another on 17. Every sequence of the remaining trees packs with them into the complete graph on 19 vertices.** The tree of order 18 is arbitrary too. This finite result for review uses the [earlier parity result](../../../../certificates/erdos-743-parity/README.md) and the [high-degree proof](../../../codex-tree-lab-20261216/packing/branches19.md).

[Same count, different trees](../../partitions/index.html) pairs each spider with a shallow tree. The [bijection and intersection](../../partitions/README.md) explain why the two packing results have equal counts but only 110 pairs in common.

## Counting the two families

A spider with at least three legs has a unique junction. The lengths give a partition of $n-1$ into at least three parts. Use the one-part partition for a path and discard all two-part partitions, since a choice of junction on a path adds no new free tree. This gives 376 shapes on 19 vertices and 223 on 17.

The resulting **83,848 pairs** match the count for [diameter at most four](../../radial/diameter/README.md). The families differ. Six equal legs of length three give a spider of diameter six on 19 vertices. Giving each of the six neighbors of a center two leaves makes a tree of diameter four with seven branching vertices.

## Replay

Run [spiders.py](spiders.py) with a C++17 compiler and Python 3.9 or later. Pass `--products-only` to assume the separate check of the [505 destinations](../../destinations/BANK.md). This command needs neither the unrestricted order-19 replay nor the diameter-four proofs.

~~~sh
python3 -IB spiders.py --threads 2
~~~

| Reason | Newly covered | Remaining |
|---|---:|---:|
| Seven high-degree columns | 2,632 | 81,216 |
| [Products](spiders.xz.txt) | 81,108 | 108 |
| [Individual placements](../singles.txt) | 2 | 106 |
| [Adaptive placements](../../hinge/SPIDERS.md) | 106 | 0 |

At order 17 the excess of the leg lengths over one has sum at most three when there are at least thirteen legs. The partitions of 0, 1, 2 and 3 count these seven cases. The high-degree theorem applies to every row of each. For the other columns [one reader](generate.cpp) filters a full catalogue by degrees, while [the other](verify.cpp) grows the spiders directly from partitions. It assigns new tree numbers by centroid ranks. Both readers check 376 rows and 216 columns. The driver also counts the partitions without building trees.

The product proof needs 2,369 instructions. They give 2,246 products with 6,267 outer and 22,839 inner injections. Both readers report the same 108 outstanding pairs after translating between the two numberings. The next two lines credit only the previously unresolved pairs among the 452 individual placements and the 125 adaptive cases. The [last supplement](../../hinge/SPIDERS.md) checks 4,599 placements, 3,536 hosts, 44,365 blocks and 11,071,881 injections. Its lower placements can depend on the smaller trees.

## How we found the placements

The first 10,299 trials reused the [five-leaf instructions](five.txt), keeping the 1,198 that helped here. This left 5,727 gaps. Thirty alternating rounds of joint search offered two middle graphs per success, one from either order of removal. Each round sampled one partner per active shape on one axis. The budgets rose from 3,400 to 120,000 nodes per attempt. There were 295 gaps at this stage, including some in high-degree columns. For 53 pairs, [further searches](../direct.cpp) supplied both placements, adding 106 words to the 2,263 kept earlier. The remaining [search for partial hosts](../../hinge/spider-search.md) benefits from solving the smaller requests together. Search limits are used only for discovery.
