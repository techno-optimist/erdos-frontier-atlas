# The changed even host accepts every request

**Finite computation for review.** Choose one tree of each even order from 2 through 18. The replay below packs them into a fixed 81-edge graph on 19 vertices. On labels $0,\ldots,18$ take the edges joining distinct labels whose sum is less than 18. Delete $\{1,16\}$ and add $\{1,18\}$. Call the result $E_1$.

Together with [move I](../escape/README.md), this settles the packing request in $K_{19}$ for **each of the 6,149 additional spanning shapes** in that construction, with **all smaller requests unrestricted**. In fact its odd host is the complement of $E_1$. Placing the spanning tree there leaves $H_{17}$ and two isolates, so the earlier [parity certificate](../../../certificates/erdos-743-parity/README.md) gives the rest of the odd orders. The changed even host takes the even orders. This family may overlap other constructions. Its size alone does not settle order 19 for an arbitrary spanning tree.

## The last 157 pairs

Use $A,B,T$ for the trees of orders 18, 16 and 14. The [previous calculation](supplement.md) left 157 pairs $(A,B)$ and 4,493 triples $(A,B,T)$. The new [list](late.gz) gives 1,196 further partitions of $E_1$ into $A$, $B$ and a graph $G$ of 49 edges. In each relevant $G$ try to embed a certified 36-edge destination, accepting $T$ only if the other 13 edges form that tree. The destination accepts every remaining even order. Thus each credited triple works regardless of all smaller requests. This last step can use different placements of the two largest trees for different choices of $T$.

| Cumulative new records | Unresolved pairs | Unresolved triples |
|---:|---:|---:|
| 0 | 157 | 4,493 |
| 185 | 154 | 2,039 |
| 521 | 149 | 1,047 |
| 932 | 96 | 521 |
| 1,137 | 46 | 59 |
| 1,192 | 4 | 4 |
| 1,194 | 2 | 2 |
| 1,196 | 0 | 0 |

The last two triples in the zero-based [catalogue](../../../certificates/erdos-743-parity/trees.hpp) are $(3792,1,0)$ and $(3678,27,5)$. Their last records use order-12 destination indices 1870 and 162 respectively. The former triple includes a broom with a ten-edge arm and an order-14 star. In the latter, the order-18 tree has two degree-eight vertices at distance three with seven leaves each.

## Replay

Run the [supplement](supplement.md) first, including the [earlier calculation](README.md) and its dependencies. Retain both files `/tmp/changed-final.gz` and `/tmp/changed-final.gz.triples.gz` from the unrestricted supplement. With a C++17 compiler and zlib development headers, run the following from the repository root.

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/finish.cpp" -lz -o /tmp/changed_finish
/tmp/changed_finish /tmp/changed-final.gz "$c" "$p" "$s"
~~~

The [final reader](finish.cpp) restores the previous sets from their missing entries. It checks the dimensions, the paired indices and the absence of duplicate triples. Only the preceding replay establishes that the inputs list **all** of its gaps. The new stream uses the same [third-record format](pack.hpp) as in the supplement. Of its records, 33 invite a search of all 7,911 order-12 destinations. The others specify smaller lists of candidates. All credits still require a matching injection, edge subtraction and tree identification.

The final reader accepts only if every entry in every set is filled. Its output ends with `PASS all 157 remaining pairs, all 4493 remaining triples`. The incremental run used about 1.4 CPU seconds and 48 MB of memory. Removing just the last record in a test copy left one pair open and the reader rejected that copy. The positive checks share code with the earlier calculation, so independent verification would be valuable.

## Search history

The last difficult triples were sensitive to the order of the search. We fixed the requested trees of the three largest orders and grouped possible lower graphs by their six distinguished vertices, retaining choices of the other neighborhoods in a bit set. For each host position the search kept possible roles in the three trees and the lower graph. Apart from usual degree and adjacency tests, it counted how many remaining positions could still host a leaf or an omitted vertex in each tree and how many were forced to do so. A necessary condition is that each requested count lies between these bounds. We varied the preference for high and low host labels, tried different assignments of the three host leaves and changed the lower samples.

We also tried conditioning on orders 12, 10 and 8, then directly splitting the last nine edges for orders 6, 4 and 2. This provided alternative placements for difficult requests during discovery. We went back to all the gaps of the 157-pair checkpoint and found direct records for every one. For the last two triples we removed the preferred assignments of the host leaves and divided the entire lower inventory into 28 groups of at most 512 graphs. That uncovered both witnesses. The earlier supplement still uses its order-12 conditional argument. No failure of a sampled search is used as evidence.
