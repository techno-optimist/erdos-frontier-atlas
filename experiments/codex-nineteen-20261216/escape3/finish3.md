# Completing the even host for move III

**Finite computation for review.** Every request for one tree of each even order from 2 to 18 packs in the same graph $E_3$. On labels $0,\ldots,18$ use all edges between distinct labels whose sum is below 18. Remove $\{1,15\}$ and add $\{1,18\}$. The graph has 81 edges.

In $K_{19}$ its complement, under reversal of labels, is the odd host for [move III](../escape/README.md). For each of the **11,090 additional spanning shapes** of that move, place the spanning tree in the odd host leaving $H_{17}$ and two isolates. The [earlier parity certificate](../../../certificates/erdos-743-parity/README.md) supplies the remaining odd orders. The computation here supplies every even order. Hence every choice of the smaller trees works with any of those spanning shapes. The list can overlap other constructions. This result alone covers only part of order 19.

## Finishing the 503 pairs

Write $A,B,T$ for the requested trees of orders 18, 16 and 14. The [previous computation](focused3.md) reduced the question to 503 pairs $(A,B)$ with 210,471 outstanding triples $(A,B,T)$. A credited triple must work for every choice of the even trees at orders 12 and below.

1. The [158 middle graphs](biased3.gz) continue the preceding search with more trials per pair. The reader tries all 920 universal and 412 conditional order-14 destinations and credits a shape only through [the two checked injections](move3.md#what-transfers) and the verified set of supported trees.
2. The [2,235 direct partitions](closing3.gz) specify positions of $A$ and $B$ in $E_3$. In the graph of 49 remaining edges try a verified 36-edge order-12 host. Credit $T$ only when it is the difference. We use the [previous record format](end3.md) and [checks](pack.hpp). Of these records 255 invite a search of all 7,911 lower hosts. The rest give candidate lists.

We finish a pair only when all 3,159 choices of $T$ are credited to the same pair. The positions of $A$ and $B$ can depend on $T$. The last triple, in the zero-based [catalogue](../../../certificates/erdos-743-parity/trees.hpp), is $(114580,1355,30)$ using order-12 destination 2334.

## Search history

What happens if the lower graph is allowed to change during the search? Take a family of 49-edge graphs with seven distinguished vertices covering all edges. Fix the degrees and adjacencies of these seven. For every other vertex, take its neighborhood from those observed in this family, up to the largest observed multiplicity for that neighborhood. Different neighborhoods can now come from different graphs.

Such a combination need not be one of the verified graphs. We check that the degrees agree, then keep the actual placements of $A$ and $B$. We determine which choices of $T$ work in the leftover graph from scratch by the direct check above. This experiment supplied 455 direct records. To find the others we fixed $T$ as well and searched for all three trees alongside an order-12 destination. Varying the preferred owners of the two host leaves and the order of the trials helped. For the final nine triples we allowed the full inventory in 28 groups of at most 512 lower graphs.

| Cumulative step | Open pairs | Open triples |
|---|---:|---:|
| Previous replay | 503 | 210,471 |
| Middle graphs | 302 | 94,883 |
| First 455 direct records | 197 | 18,747 |
| First 2,114 | 19 | 179 |
| First 2,201 | 4 | 35 |
| First 2,226 | 3 | 9 |
| First 2,234 | 1 | 1 |
| All 2,235 | 0 | 0 |

## Replay

Run the [preceding calculation](focused3.md#replay) with all its dependencies. Keep the reader and both outputs. From the repository root run the following with Python 3 available for the final test.

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
/tmp/move3_extend /tmp/move3-focus.gz "$c" "$p" "$s" /tmp/move3-complete.gz \
  C"$s/biased3.gz" P"$s/closing3.gz" &&
python3 - <<'PY'
import gzip
from pathlib import Path
path = Path("/tmp/move3-complete.gz")
if gzip.decompress(path.read_bytes()) != bytes(123867):
    raise SystemExit("Open pairs or invalid output")
if gzip.decompress(Path(str(path) + ".bits.gz").read_bytes()):
    raise SystemExit("Remaining support records")
print("PASS all 503 remaining pairs for move III")
PY
~~~

The [reader](end3.cpp) writes the remaining pairs as one [length per row](gap.hpp) followed by column data. With no pairs left this is precisely 123,867 zero bytes after decompression. The file of [support sets](pool3.hpp) must be empty after decompression. Only the preceding replays establish that all relevant inputs have been included.

This incremental replay took about 62 CPU seconds and 48 MB. In a separate test starting after the middle graphs, we split the direct list at the boundaries in the table and omitted its final record. This left exactly the triple $(114580,1355,30)$ and the empty-output test failed. The reader shares graph, catalogue and placement code with earlier checks. Independent reproduction would be valuable.
