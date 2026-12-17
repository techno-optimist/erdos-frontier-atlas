# Fresh partitions for the third change of split

**Computational lower bound for review.** The third changed host accepts at least **2,393,108,171 of 2,393,110,440** pairs of trees on 18 and 16 vertices, with arbitrary remaining even requests. With the 14-tree also specified, at least **7,559,832,712,371 of 7,559,835,879,960** triples work with all smaller even trees. In $K_{19}$ these results apply alongside any of the 11,090 additional spanning shapes for [move III](../escape/README.md) and arbitrary smaller odd requests. The calculation leaves gaps and does not prove impossibility for them.

The [previous computation](conditional3.md) used earlier records with new placements in $E_3$. It left 2,853 pairs $(A,B)$ and 5,298,763 triples $(A,B,T)$ open, with $A,B,T$ of orders 18, 16 and 14. Here we search for new records in this root.

First we looked for placements of $A,B$ together with one of the 412 conditional graphs. For a given pair we favored graphs supporting many of its missing order-14 shapes. We then retained a middle graph from one order of removal. The [first list](branches3.gz) has 567 records, using the earlier 23-byte format. Each invites a fresh search of 920 universal and 412 conditional destinations. The recorded destination field is ignored. Credits use the actual injections and the verified sets of 14-trees as in the preceding computation.

The [second list](paths3.gz) has 6,732 direct partitions of $E_3$. Each specifies the positions of the 18-tree and 16-tree. We tested these positions by reading each edge of $E_3$ exactly once. The format is the [third-record format](supplement.md#record-formats) with edges of $E_3$ in place of those of $E_1$. In the 49-edge graph left over, try the indicated order-12 hosts or the full inventory of 7,911 hosts if no hints are supplied. Every successful subtraction leaving $T$ credits the triple with every smaller even request free. A pair completes only when the set of credited 14-trees reaches 3,159.

For these direct records we tried to place specified trees of orders 18, 16 and 14 with one of the verified order-12 hosts. Possible hosts were grouped by the degrees and adjacencies of six vertices covering all their edges. At each assignment, a set of candidates tracked which remaining graphs could still provide the necessary multiplicities of neighborhoods. The search varied the owners of the two host leaves, the order in which labels were assigned and the samples of lower graphs. For a partition worth retaining we often could reuse the first two trees with several different choices at order 14.

| Step | Open pairs | Open triples |
|---|---:|---:|
| Earlier calculation | 2,853 | 5,298,763 |
| New conditional records | 2,598 | 3,186,572 |
| Direct partitions | 2,269 | 3,167,589 |

The remaining pairs involve 713 different 18-trees and 877 different 16-trees. Among the pairs, 563 lack at most ten shapes of the 14-tree while 140 have no shape credited.

## Replay

Run the [previous computation](conditional3.md#replay) first and keep both output files. From the repository root, use a C++17 compiler and zlib development headers.

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/end3.cpp" -lz -o /tmp/move3_extend
/tmp/move3_extend /tmp/move3-sets.gz "$c" "$p" "$s" /tmp/move3-paths.gz \
  C"$s/branches3.gz" P"$s/paths3.gz"
~~~

The [reader](end3.cpp) restores the [earlier support sets](pool3.hpp) in pair order. A C list supplies conditional middle graphs and a P list supplies direct partitions. The two output files have the same formats as the inputs. All the earlier steps are needed to establish the starting data.

The replay took about 57 CPU seconds and 50 MB. Every remaining pair and every bit of its order-14 set agreed with the discovery checkpoint. The checks share code with the preceding calculation.
