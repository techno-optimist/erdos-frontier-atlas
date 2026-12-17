# Five more choices at order 15

In the [order-19 result with two restrictions](ONLINE.md), the tree at 15 may also be a **double star** with two adjacent hubs bearing these numbers of leaves in either order.

| Leaves on the two hubs | Missing after the first placements | After the supplement | After changing hosts |
|---|---:|---:|---:|
| 12 and 1 | 0 | 0 | 0 |
| 11 and 2 | 0 | 0 | 0 |
| 10 and 3 | 12 | 0 | 0 |
| 9 and 4 | 614 | 0 | 0 |
| 8 and 5 | 6,265 | 3 | 0 |
| 7 and 6 | 13,445 | 17 | 7 |

**Thus seven choices at 15 and five at 13 work independently**, including the path and star at 15 from the earlier calculation. Every other tree can be arbitrary. The table counts pairs of the 19- and 17-trees that still lack a proof for all five choices at 13 and all smaller requests. A different placement of those two largest odd trees may be used for each row. No common strategy for different rows is assumed.

The six rows come from all positive partitions of 13 into two parts. The adjacent hubs and these 13 leaves give 15 vertices. The [two-hub opening D in the online obstruction](TAIL15.md) has a different shape, with its hubs two edges apart.

## A way to reuse a star

Let $H$ be a 56-edge remainder with a vertex A of degree 14. Suppose deleting all its incident edges leaves a graph that accepts the five specified 13-trees with an unrestricted suffix. Take a neighbor $v$ of A. If all $k$ other neighbors of $v$ are also neighbors of A, move those $k$ spokes of the opening star from A to $v$. The new tree has $k$ leaves on one hub and $13-k$ on the other. Its remainder is isomorphic to the old one by swapping A and $v$. This simple check often saves a search.

There is more freedom. Choose a set $K$ of $k$ neighbors of A other than $v$ whose edges to A will be kept for later. Retain the opening edge between A and $v$, and in place of the $k$ omitted spokes take edges from $v$ to $k$ distinct vertices in $K$ or outside the closed neighborhood of A. These conditions ensure that none of the new leaves is already used by the opening. Subtract the resulting tree. Test the remaining 42 edges directly.

For each of the five 13-trees that test embeds a [winning graph for order 11](TAIL11.md) into the 42 edges and checks the exact shape of the difference. The five embeddings may differ. The [C reader](double15.c) shares the tree catalogue and embedding logic of [the order-13 classification](tail13.c). Its fast filters follow from requiring the path and star at 13. The path leaves a maximum degree of ten, bounding the initial degree by twelve. The star therefore clears its center, after which the degrees above five are exactly 10, 9, 8, 7 and 6. Rejection by the filters or the limited enumeration never proves impossibility.

## Inputs and verification

Start with the [18,599 pairs](../products/union.md) that remain after the unrestricted results. [The first placements](online11.xz.txt) and [13,628 additional instructions](double15.xz.txt) use the ordinary odd host. The second list permits several different instructions for one pair. It uses the [same encoding](ONLINE.md#what-the-replay-checks). The uncompressed text has 959,458 bytes with SHA-256 `c55429c7b9443d610c6af8b3b7fc0dd5f97143da7cd8fc5b8d910e25243baff3`.

[The last placements](finish15.txt) use two extra fields. S uses the star check followed by the transfer and other choices of $K$. W tries the two-hub tree directly without assuming the star succeeds. The next field is 0 for the ordinary host, 2 for [move I](../escape3/finish.md) or 3 for [move III](../escape3/finish3.md). A nonzero value $i$ replaces 0–17 by $i$–17 in the odd host. The other side still supports every even list.

After the [original checks](ONLINE.md#reproduce), run from this folder. [The driver](double15.py) binds the original complement by its placement digest, checks every upper assignment against its host and combines the successes for each pair.

~~~sh
set -eu
tmp=$(mktemp -d)
parity=../../../certificates/erdos-743-parity
c++ -std=c++17 -O3 -I"$parity" weave_stream.cpp -o "$tmp/weave"
cc -std=c11 -O3 double15.c -o "$tmp/test"
python3 -IB double15.py "$tmp/weave" "$tmp/test" --jobs 3
~~~

### The last row

The outstanding pairs for the split 7 and 6 have zero-based catalogue IDs

~~~text
60295 17
60295 18
60295 21
60295 24
60295 28
60295 29
71227 23730
~~~

Tree 60,295 is a spider with six legs of length three. These seven gaps are a question about the method. None gives a counterexample to the packing conjecture.

### Discovery

We used the [four-anchor search](tree_anchor.cpp) with several center adjacency requirements. Favoring a clique and one low vertex adjacent to all seven centers helped with the most balanced split. When this failed, relaxing those conditions, trying both choices of which hub is A and changing the odd host all helped. We also tried giving A a fifteenth neighbor while reducing the last center's forward degree to one. That trial gave no new successes. Only actual verified placements enter the counts.

[The search driver](search_split.cpp) and its [version of the anchor search](split_anchor.hpp) can look for other placements in any of the three hosts. The first two inputs are the catalogue IDs and the third is the sum of $2^k$ over requested smaller leaf counts $k$. The final two arguments select the host and the search mode. This example recovered the last 8 and 5 instance on turn 21, counting from zero.

~~~sh
cc -std=c11 -O3 -DNO_MAIN -c double15.c -o "$tmp/reader.o"
c++ -std=c++17 -O3 -I"$parity" search_split.cpp "$tmp/reader.o" -o "$tmp/find"
echo "60295 17 32" | "$tmp/find" keys11.txt 3 W
~~~

As in the [first search](ONLINE.md#discovery-and-failed-shortcuts), misses have third field $-1$. Use the first, second and fourth fields of a success with the mode and host prepended. Verify the result in the reader.
