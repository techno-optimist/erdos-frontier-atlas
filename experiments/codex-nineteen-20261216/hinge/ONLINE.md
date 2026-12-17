# A packing at order 19 with two restricted requests

Give one tree of each order 1 through 19. The following is a finite, computer-assisted result for independent review.

* At order **15** take a path or a star.
* At order **13** take a path, or start with a star on $13-k$ vertices and subdivide $k$ distinct edges once each, for $0\le k\le 3$.
* At **every other order** take any tree.

Then the trees pack edge-disjointly in $K_{19}$. In particular the trees on 19, 18, 17 and 16 vertices can all be chosen freely. The ten combinations here are a different slice of the question from the classical all-paths-and-stars theorem of [Gyárfás and Lehel, Theorem 2](https://www.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf).

**Extension.** [Five additional double stars at 15](SPOKES.md) give 35 combinations in total. The proof on this page supplies the path and star, and the additional proof can change the placements when a double star is requested.

## Why these cases suffice

Take the [combined packing results](../products/union.md) for the two largest odd trees. They permit every other tree. This leaves a set of 18,599 pairs to check. On these pairs only, pack the two trees into the 90 edges $ij$ with $0\le i<j\le18$ and $i+j<19$. The remaining 81 edges of the complete graph already admit every even list by [the order-18 proof](../../../certificates/erdos-743-parity/README.md). The order-one tree needs just a vertex.

Each of the 18,599 pairs has **one fixed placement** in the [archive](online11.xz.txt). It leaves a graph with 56 edges. Place the 15-tree on 14 of these edges. There are two choices. The remaining 42 edges can always accommodate the requested 13-tree so that the final 30 edges are a [winning order-11 graph](TAIL11.md). From there on, any tree of order 11 can be answered while retaining a strategy for 9, then 7, 5 and 3.

This part works one request at a time. For example, the 15-path is fixed before the 13-tree is known. The first part, using the other 15,461,815,096 pairs, permits the placements to depend on future requests. The theorem for all lists is therefore an **offline** conclusion. The [three-opening obstruction](TAIL15.md) concerns a different question.

## What the replay checks

Each archive row starts with the zero-based [catalogue](../../../certificates/erdos-743-parity/trees.hpp) indices for orders 19 and 17. Three permutations of A through S follow without separators. In host-vertex order these give the destination label, the order-19 tree label and the order-17 tree label respectively, with A equal to zero. The last tree is padded with two isolated vertices. The uncompressed ASCII text has 1,309,292 bytes and SHA-256 `ab09e32414ed2c02d5925d3c20d82e0b2d8e6c7fd6499b3e93502e332af03be0`.

[The reader](online.py) demands every pair in the complement exactly once, in order, when given `--remaining`. It obtains the original tree edges from [weave_stream.cpp](weave_stream.cpp), checks the permutations and subtracts the two edge sets. The destination has its star centers at 0 through 6. [The strategy checker](path_prefix.py) tries alternating paths, verifies each actual path and star against the remaining edges, and reconstructs the final host key from the edge set. It checks **74,396** path/star branches, reaching 484 of the 488 types.

For the other three 13-trees [the driver](arms13.py) takes these **same** 37,198 positions immediately after the first choice. After relabeling centers in order, dropping isolates and sorting the other vertices by neighborhood, 14,119 different positions remain. For each, [arms13.c](arms13.c) searches for a winning 11-host inside the graph. It checks that the exact edge difference is a tree of the specified shape. It uses the [order-13 embedding code](tail13.c) with a prescribed tree, checking all three values of $k$ from 1 through 3. This gives **111,594** additional branches before removing duplicates. Together the two checks cover $18,599\times2\times5=185,990$ combinations with no unresolved request.

### How much is left in these particular placements?

[The longer test](menu13.py) tries all 1,301 possible 13-trees by enumerating embeddings of all 488 suffix graphs into each of the 14,119 positions. [The enumerator](extend13.c) names the complementary trees by their centered rooted words. The intersection contains **exactly the five trees above**. [The output](menu13.txt) gives leaf count, maximum degree, tree code and the thirteen adjacency masks. A different 15-path or a change to the upper maps can change that answer. Offline strategies can use other 11-hosts too.

## Reproduce

First run the [full union replay](../products/union.md#reproduce-the-count), retaining its final `left.xz` in `products`. Check the [winning keys through order 11](TAIL11.md) with their lower prerequisites. The [separate audit](AUDIT.md) also compares these keys. From this directory use Python 3.9 or later, a C++17 compiler and Clang or GCC with 32-bit unsigned integers.

~~~sh
set -eu
tmp=$(mktemp -d)
parity=../../../certificates/erdos-743-parity
c++ -O3 -std=c++17 -I"$parity" weave_stream.cpp -o "$tmp/weave"
cc -O3 -std=c11 arms13.c -o "$tmp/arms"
python3 -IB test_online.py "$tmp/weave"
python3 -IB arms13.py "$tmp/weave" "$tmp/arms" ../products/left.xz
~~~

The final command also performs the path/star check. To repeat just that check or run the slower intersection test use

~~~sh
python3 -IB online.py "$tmp/weave" online11.xz.txt --bottom 11 --remaining ../products/left.xz
cc -O3 -std=c11 extend13.c -o "$tmp/full"
python3 -IB menu13.py "$tmp/weave" "$tmp/full" --jobs 3
~~~

[Controls](test_online.py) include a repeated ID, out-of-range trees, a damaged map, conflicting upper assignments and a valid partition with an incorrect order of centers.

## Discovery and failed shortcuts

The [search](search_online.cpp) uses [four fixed vertices](tree_anchor.cpp) as in the [mixed case](MIXED.md). It first tries to produce a candidate destination. Each star removes the first remaining center and each path demotes the last one. We can test the center adjacencies of all the consecutive ranges in advance by [path rigidity](PREFIX.md). At order 11 each group of five centers must be a clique. At order 9 each group of four must have a triangle on the first three. The search bounds, sampling and pruning affect discovery only.

* With a free ending starting at 7 we reached 40,435 of an earlier 40,443 pairs in the first pass. Eight retries completed the set. Edge replay checked 647,088 path/star prefixes.
* Starting the free ending at 9 gave all 33,624 pairs left after the earlier four searches and the then available separate proofs. The edge replay checked 268,992 prefixes and saw all 78 types. [One tree at a time](play/index.html) lets you play one case.
* Starting at 11 gave 33,612 of those 33,624 pairs in the first pass. A larger search recovered eleven more. Pair (27013, 30) still failed the search, including a further 128 trials. The unrestricted proofs already cover it. Restricting to the then remaining 20,249 pairs, 68 needed a different upper placement to support the three extra 13-trees. We found all 68. Only 64 of those replacements were needed on the final set. The archive retains the strongest maps on exactly that set.
* Trying to leave one of the [44 order-13 winners](TAIL13.md) directly gave only five successes in a bounded trial on 38 pairs, every 538th member starting at the first of the then ordered 20,249. This trial does not exclude other placements.

To search a plain list of two-column pairs, use

~~~sh
c++ -O3 -std=c++17 -I"$parity" search_online.cpp -o "$tmp/search"
"$tmp/search" keys11.txt < pairs.txt
"$tmp/search" keys11.txt --retry < missed.txt
~~~

The third field is the successful turn, or $-1$ for a miss. The fourth gives the three maps. The rest of a successful line records the proposed destination. Use the first, second and fourth fields of successes, sort in numeric pair order and verify them as above. The first pass also accepts [keys.txt](keys.txt) for order 9 and [keys13.txt](keys13.txt) for order 13. The search makes no claim of exhaustive coverage.
