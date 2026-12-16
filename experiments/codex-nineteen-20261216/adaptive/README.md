# Choosing the first two trees after seeing the fourth

**All 26 pairs in the [degree obstruction](../fusion/cut/README.md) pack with arbitrary smaller trees.** None can reach one of the 505 specified graphs after the two top odd trees in $H_{19}$. The exclusion tells us which method needs to change. Here are four ways past it.

| Pairs | Why the smaller choices are free |
|---:|---|
| 8 | The subdivided nine-arm star leaves a copy of $H_{17}$ by [strict removal](../fusion/cut/README.md#an-excluded-pair-can-still-pack). |
| 4 | At order 19, indices 4 and 10 have [at most three nonleaves](../three/README.md). |
| 2 | At order 17, index 4 has [degree at least 13](../../codex-tree-lab-20261216/packing/branches19.md). |
| 12 | The following proof changes the two upper placements according to the lower requests. |

The first three lines count those cases in the obstruction list. Their proofs also cover many pairs outside the list. Other upper counts in the notebook can overlap these cases, and this calculation does not add 26 to a reported total.

## Six pairs of leaves against four triples

Let the red tree have a center with six neighbors, each with two leaves of its own. Let blue have a center with four neighbors, each with three leaves. The [small degree argument](../fusion/cut/symmetric.md) excludes every one of the 505 destinations. Here the first two placements give a **choice of 33 remainders**, each with 56 edges. Which of them should we keep?

* For 7,693 choices of the 15-tree, at least one of the 33 has a continuation for every smaller request in this proof.
* For the other 48, no single one does so in the recorded placements. For each of those 48 and each of the 1,301 choices of the 13-tree, some remainder has a continuation through the 11-tree and below.

These statements describe the witnesses in this file. Additional placements could reduce the dependence on later requests. There is no requirement to pack online. All trees are given before any placement is made.

## The twelve families

Each tree consists of a center, its neighbors and the leaves attached to each of these neighbors. The digit strings count leaves at successive neighbors. Thus `222222` against `3333` is the example above. The indices are zero-based in the [leaf-extension order](../../../certificates/erdos-743-parity/trees.hpp). The checker recognizes the shapes from their branches without relying on this numbering.

| Red | Blue | Red index | Blue index | Placement records | 15-trees needing a union |
|---|---|---:|---:|---:|---:|
| 222222 | 3333 | 42087 | 23735 | 33 | 48 |
| 33331 | 3333 | 76893 | 23735 | 65 | 52 |
| 33322 | 3333 | 76895 | 23735 | 59 | 46 |
| 33331 | 32222 | 76893 | 10741 | 51 | 6 |
| 33322 | 32222 | 76895 | 10741 | 63 | 14 |
| 222222 | 32222 | 42087 | 10741 | 47 | 17 |
| 33322 | 4332 | 76895 | 13262 | 42 | 3 |
| 33331 | 11111111 | 76893 | 1136 | 35 | 1 |
| 222222 | 4332 | 42087 | 13262 | 57 | 3 |
| 222222 | 4422 | 42087 | 13249 | 53 | 10 |
| 222222 | 4431 | 42087 | 13247 | 53 | 6 |
| 322221 | 3333 | 32756 | 23735 | 35 | 0 |

## How to check the union

For a placement of red and blue, let $G$ be its remainder. For a requested 15-tree $T$, collect every certified injection of a 13-level child into $G$ leaving $T$. Take the union of their continuation sets across **all** the remainders for that red and blue pair. If the union covers every lower request, choose the injection that works for the request in hand. The labels on the child can then be composed with its injection into $G$. This proves the packing implication. Repeat at each lower level. The even requests use the complementary graph as in the [proof through 18](../../../certificates/erdos-743-parity/README.md).

The [placements](pairs.txt) give two tree numbers and two parent words per line. The alphabet is `0123456789ABCDEFGHI`, a root points to itself, and a dash marks a vertex the tree does not use. The [checker](check.py) subtracts both trees from the 90 edges of $H_{19}$, tests connectivity and recognizes the branches at the center. The seven high vertices of each remainder form a clique with distinct degrees 14 down to 8. Every other vertex has all neighbors in this clique. Matching the sorted list of nonempty low neighborhoods, after ordering the clique by degree, therefore proves that the remainder and the claimed child are isomorphic up to isolated vertices.

The [lower records](steps.txt) contain 4,175 extra blocks at order 11, 2,207 at order 13 and 593 at order 15, followed by a final copy of the ordinary root. The 593 blocks correspond in order to the lines of the placement file. There are 589 distinct placement lines and 484 distinct remainders up to relabeling. A repeated placement can refer to different sets of lower continuations. Their tag `S` tells the [generator](../destinations/frontier_stream.cpp) to retain useful partial continuations even for a 15-tree not settled by a single graph. At the lower levels it can discard incomplete rows. The [independent parity reader](../../../certificates/erdos-743-parity/stream.py) checks every transmitted image, subtracts its edges, identifies its tree and tests the resulting continuations. No search status or list of missing shapes is trusted.

Run the following here with Python 3.9 or later and a C++17 compiler. The proof uses the original parity inputs and is independent of the 505-graph computation.

~~~sh
python3 -B controls.py
python3 -IB check.py
~~~

The [short controls](controls.py) check the placement words and reject damaged inputs. The replay passed for all twelve pairs, **29,817 blocks and 4,791,399 injections**. The last column above sums to 206 cases in which the recorded proof uses a union. To check the exclusion separately, run the [degree tests](../fusion/cut/README.md#replay).

## How the placements were found

At each host position choose a red and a blue role, sharing a single role for all leaves of each tree. The difference between the host degree and the two chosen degrees determines the remaining degree. At least eight means a specified high vertex. At most seven means a low vertex whose neighborhood can be left open. Keep all high-to-high edges, assign every low-to-low edge to one of the trees, and decide the remaining high-to-low edges under the degree and adjacency constraints. This lets us find graphs that could never occur in the earlier list.

For each candidate, try smaller graphs at order 13 and merge the results for each 15-tree. When there is a gap at a particular 13-tree, try to place the 15-tree and 13-tree together while leaving a known 11-level graph. Removing only the 15-tree then supplies a new 13-level child. It can help on many other requests, even if it fails on some. Sometimes an extra upper placement was a better use of search time. We retained only the lower records needed to replay the resulting choices.
