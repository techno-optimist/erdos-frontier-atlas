# Trading the two leaves of the smaller host

Write $H_n$ for the graph on $0,\ldots,n-1$ where distinct labels are adjacent if their sum is less than $n$. Give it one spare label $n$. Two changes of this graph will matter.

| Graph | Remove | Add |
|---|---|---|
| $E_1(n)$ | $\{1,n-2\}$ | $\{1,n\}$ |
| $E_3(n)$ | $\{1,n-3\}$ | $\{1,n\}$ |

Use even $n\ge8$. A request consists of one free tree at each even order from $n$ down to 2. In a packing every tree is embedded injectively and their edge sets partition the host.

**First reduction.** The requests with an $n$-star all work in $E_3(n)$ if and only if all requests work in $E_1(n-2)$.

Only label 0 can be the center of the star. Removing all its edges leaves the isolate $n-1$ and a copy of $E_1(n-2)$ on the remaining labels other than 0. To see the copy, list the labels in the following order, starting the new numbering at zero.

$$
      1,2,\ldots,n-4,\quad n,\quad n-2,\quad n-3.
$$

In particular the old labels $n$ and $n-2$ are leaves with the same neighbor 1. The last label in the list is a leaf at 2. This proves both implications.

## Merging at 0

**Second reduction.** Suppose $A$ is the $n$-tree, $B$ another requested tree of order $m$. The [ordinary merger](../../codex-tree-lab-20261216/packing/merge.md) works in $E_3(n)$ with exactly its usual sufficient condition, provided we have the required smaller packing in $E_1(n-2)$. Namely, suppose there are vertices $x\in A,y\in B$ with

$$
   d_A(x)+d_B(y)=n-1,\qquad
   x\text{ adjacent to at least } n-1-m\text{ leaves in }A.
$$

Use the [replacement construction](join.md#constructing-the-replacement) without its extra choices for cases 2 and 3. The following facts explain where we have room to move.

* After deleting $x$ mark its neighbors. Reserve $n-1-m$ singleton components and call all other components active. They contain $m$ vertices in total, exactly $d_B(y)$ of them unmarked.
* Place the branches of $B-y$ there. Start with one active component containing an unmarked vertex. Process nonsingleton branches first. A branch root uses an unoccupied unmarked vertex in a component already reached, and every nonroot uses the marked vertex of a fresh component. Use the largest fresh components first. Until all unmarked vertices are reached, every such nonsingleton branch makes at least one more available. The number of nonroots equals the number of fresh components at the start. Thus all steps are possible and the union of the active edges with the branch edges is a tree $S$ of order $m$.
* All vertices of $S$ except the initial marked vertex belong to both trees. Each vertex needs one spoke from the common center for $x$ and $y$. It is the spoke to a marked vertex of $A$ or the spoke to a branch root of $B$.

Pack $S$ in place of $B$ with all the other smaller requests in $E_1(n-2)$. We must now use exactly the $n-1$ spokes of 0 in $E_3(n)$. The only forbidden endpoint apart from 0 itself is $n$.

If $S$ uses at most one of the two interchangeable leaves $n,n-2$, interchange them in the entire smaller packing if necessary to avoid $n$ in $S$. We can restore all active spokes and fill the unused neighbors of 0 with the reserved singletons.

If $S$ uses both leaves, then $m=n-2$. Indeed the largest tree of the smaller packing uses all but one of its $n-1$ available labels. It must take at least one of the leaf edges. At least one of the two leaves in $S$ belongs to both $A$ and $B$. Interchange the leaves in the smaller packing so that such a leaf is at $n$. Its only edge in $S$ belongs to one tree. The other tree has just a singleton there, requiring a spoke. Move only that singleton to a neighbor of 0 outside $S$. There are exactly two such positions. Use the other one for the one reserved singleton. All spokes are used, and both restored trees are injective.

This uses no additional local restrictions on $x$ or $y$. For instance, whenever $A$ has a vertex of degree two adjacent to a leaf, the $(n-2)$-star works for $B$, conditional on the smaller packing.

## Another placement of the second star

For that same star a second construction starts in $H_{n-2}$, using its labels in the order

$$
          0,2,3,\ldots,n-2
$$

of the larger host. Pack a tree $S$ of order $n-2$ and the requests below it. Attach a leaf at label 0 and another leaf at any vertex of $S$ **other than label $n-4$ of the smaller host**. We may attach both at 0. If the result is $A$ we are done.

Indeed, use $n-1$ for the first leaf and 1 for the other. The second attachment avoids old label $n-3$, exactly the missing edge at 1. Label 1 has $n-2$ edges in $E_3(n)$ and its remaining $n-3$ edges form the required star. These rules give sufficient conditions, with no claim that every placement of a star arises this way.

## More choices of the removed edge

There is a related implication for each $3\le j\le n-3$. Move $\{1,j\}$ to $\{1,n\}$ instead. Remove all edges at 0. The smaller host on labels $1,\ldots,n-2,n$ in that order is $H_{n-2}$ with a spare and $\{0,j-1\}$ moved to $\{0,n-2\}$. Universality of this smaller host is again necessary and sufficient for every request with a largest star. It also suffices for all the degree matches in the second reduction. The leaves $n,n-2$ of the smaller host, in the original labels, are still interchangeable. The other construction of the second star requires avoiding smaller label $j-1$. This generalization assumes the appropriate lower result for each choice of $j$.

## Checking the smaller host at order 16

The computation here accepts **all requests in $E_1(16)$**. By the first two reductions this covers every request with an 18-star in $E_3(18)$ and every degree match above, at any of the smaller orders. A separate calculation covers **every request with a 16-star in $E_3(18)$**. The two conclusions concern the fixed changed host. Other choices for the two largest trees together still need their own arguments.

We use the same [verified lower inventories](README.md#counting-pairs) and [partial list](../escape2/README.md#following-the-star-column-one-level-further) as in the earlier work. In an injection step the graph being placed is a smaller host. Its image is subtracted from the current host and the difference must be the requested tree. If two successive steps share a middle graph, their injections compose. All first successes can therefore be paired with all second successes at that middle graph.

In the first [calculation](small16.hpp) each row is one of the 19,320 order-16 shapes, and each column is one of the 3,159 order-14 shapes. We require the pair to work for **every** choice of the smaller even orders.

| Step | Incomplete rows | Open pairs |
|---|---:|---:|
| Start | 19,320 | 61,031,880 |
| 920 verified order-14 hosts | 1,482 | 4,681,638 |
| 3,357 partial graphs with the earlier candidate lists | 498 | 98,554 |
| Same graphs with 7,911 verified order-12 hosts | 157 | 5,068 |
| 1,545 additional partitions | 9 | 9 |
| 47 partitions with the 14-star | 0 | 0 |

The first step embeds each order-14 host into $E_1(16)$. The order-16 tree in the difference works with every smaller request. For a partial graph we also need to exhibit an order-12 host inside it. Only the resulting order-14 shape earns credit, still with every smaller request. We use the 3,054 partial candidates from the older work and 303 more from [the earlier star list](../escape2/stars.txt). Their suggested destinations are only search hints.

For an [additional partition](splits16.gz) we check the two trees and an isomorphism from the remaining 36 edges to the specified verified host. We [reuse](spread16.hpp) both middle graphs given by removing just one of the two trees. For either order of removal we recompute the two injections using that same verified host as the final destination.

Only nine requests with a 14-star remain. For each [star partition](stars16.txt), try to embed any of the [4,358 verified order-10 hosts](twelve.hpp) into the graph of 36 remaining edges. The difference gives the 12-tree. Take the union of such shapes separately for each fixed pair. We require all 551 possibilities.

## Checking the 16-star at order 18

With that star fixed in $E_3(18)$, the new rows are order-18 shapes. The columns still specify order 14. Each pair must work with all smaller requests.

| Step | Incomplete rows | Open pairs |
|---|---:|---:|
| Merger for a degree-two vertex next to a leaf | 8,370 | 26,440,830 |
| Attach two leaves using the 920 verified hosts | 172 | 543,348 |
| Same attachment with partial graphs | 25 | 1,789 |
| Same graphs with the full lower inventory | 7 | 21 |
| 15 partitions with the 16-star | 0 | 0 |

The [second checker](star3.cpp) generates the first set by adding a pendant path of length two to an arbitrary 16-tree. For the next three steps embed the same order-14 candidates as above in $H_{16}$. To the resulting 16-tree attach one leaf at 0 and one at any permitted label. In particular we skip 14. This gives requests solved by the second placement of the star. For speed the program caches extensions of trees rooted at 0 with vertex 14 distinguished. Its binary key opens every vertex with 10, or 11 for vertex 14, lists its sorted child words and closes the vertex with 0. Reading from the root uniquely parses this 48-bit word. Thus equal keys give isomorphic trees preserving both distinguished labels. Omitting some possible extensions can only lose coverage.

For the [last partitions](stars18.txt), the remaining graph has 49 edges. Each injection of a verified order-12 host yielding the desired 14-tree handles every smaller request. The union is again taken for each fixed row.

## Replay

Verify the [lower inventories](../escape2/README.md) first. Use the original checked inputs. From the repository root with C++17 and zlib headers, run

~~~sh
c=certificates/erdos-743-parity
p=experiments/codex-tree-lab-20261216/packing
s=experiments/codex-nineteen-20261216/escape3
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/smallcheck.cpp" -lz -o /tmp/changed_small
c++ -std=c++17 -O3 -I"$c" -I"$p" "$s/star3.cpp" -lz -o /tmp/changed_star3
/tmp/changed_small "$c" "$p" "$s/../escape2/stars.txt" "$s"
/tmp/changed_star3 "$c" "$p" "$s/../escape2/stars.txt" "$s"
~~~

The [first checker](smallcheck.cpp) must pass for the merger used by the second. The two runs took about 135 and 27 CPU seconds respectively, with at most 100 MB of memory in either run. Neither checker needs the order-18 computations for $E_1(18)$. Both share graph, catalogue and injection code with the previous checks, including the [order-12 search](shelf.hpp) and [order-10 search](twelve.hpp).

### Partition formats and discovery

In both [star lists](starparts.hpp) a row has one digit per edge, ordered by increasing larger endpoint and then increasing smaller endpoint. Use 1 for the largest tree, 2 for the star and 0 for the remaining graph.

The additional order-16 list uses gzip and 15-byte records. The first 64 ternary digits in each record have the same meaning, with an arbitrary 14-tree in place of the star. The 65th digit is 1 for the reuse rule above. Store five digits per byte, least significant first. The final two bytes are the destination index, little-endian and starting at zero, first among the order-12 universal rows of [extra16.txt](../../../certificates/erdos-743-parity/extra16.txt), then among those of [destinations.txt](../../codex-tree-lab-20261216/packing/destinations.txt).

For discovery we tried simultaneous assignments to the trees and a lower graph, grouping candidates by the degrees and adjacencies of their largest vertices as in [the earlier search](finish.md#search-history). For the last nine and 21 pairs, fixing one more requested tree helped find individual witnesses. Forgetting that extra tree then allowed a wider search in each displayed remaining graph.
