# Nineteen

16 December 2026 · AI-assisted research notebook for independent review

Start with the [order-18 certificate](../../certificates/erdos-743-parity/README.md) and the [twelve shapes at order 19](../codex-tree-lab-20261216/packing/branches19.md). The target is the remaining choices at order 19 for [P743](../../views/graph/P743.md), surface `S:gap:743:207194b8`. The packing claims here are finite results for independent review.

**[A packing at order 19 with just two restrictions](hinge/ONLINE.md).** At order 15 take a path, a star, or a [double star](hinge/SPOKES.md) with adjacent hubs and leaf counts 12 and 1, 11 and 2, 10 and 3, 9 and 4, or 8 and 5. At order 13 ask for a path, a star, or a star with one, two or three distinct edges subdivided once. Choose the other seventeen trees freely, including both largest odd trees. The replays cover **all 35 combinations** on every pair outside the unrestricted proofs. The last double star, with 7 and 6 leaves, has only seven upper pairs left to check for these choices at order 13.

[Two out of three](hinge/three/index.html) shows a limit of committing to one tree at a time. For the descending odd game with no spare edges, [44 graphs](hinge/TAIL13.md) can answer every request starting at 13. [Three possible openings at 15](hinge/TAIL15.md) defeat every host, but any two of those openings work together. The usual packing problem allows the whole list to be seen in advance. At 13, [exactly 62 tests suffice](hinge/TESTS13.md) to tell whether a graph can handle all 1,301 openings. There are 72 ways to choose a smallest test set.

**[The combined proofs](products/union.md) cover 15,461,815,096 of 15,461,833,695 pairs of trees at orders 19 and 17 (99.999880%).** The other trees are arbitrary. There are 309,327 complete rows at order 19 and 44,924 complete columns at order 17. [Where the proof stops](products/frontier/index.html) maps the **18,599 remaining pairs**. These are gaps in the proofs. Unrestricted order 19 remains open.

The [two-reader replay](products/README.md) with 505 destinations leaves 190,615 pairs. Both readers agree on each one. [Six further searches](products/after.md) reduce the list to 20,938. Separate packing arguments and explicit placements supply the rest of the [count after removing overlaps](products/union.md).

[What if two of the seven centers are not adjacent?](hinge/README.md) One edge of the usual 15-vertex half graph can be moved to a fresh leaf. The changed graph still accepts every odd request from 15 down to 3. Related partial remainders give 15 more cases in the height-two study. [Three further destinations](hinge/README.md#beyond-the-first-degree-test) change the degree test. A [stranded leaf](hinge/COLLISION.md) explains why even a match in the degree counts can be misleading.

[Why parity keeps coming back](split/README.md) asks what happens if we assign different orders to independent groups of edges. If the two largest orders are separated, two particular lists of trees force both the grouping and the hosts, at every order.

The [few-leaf calculation](products/limited/README.md) covers **every pair with at most five leaves on each tree**. All 6,614,784 pairs fit using 10,299 instructions. The shorter four-leaf version needs 1,259. The checker counts the eligible trees a second way using planted trees.

[All **121,566,908 pairs with maximum degree at most three**](products/limited/subcubic.md) have their own replay. The product readers agree on 121,566,892 of them. One explicit placement and [fifteen adaptive proofs](hinge/SUBCUBIC.md) cover the rest.

[Two spiders](products/limited/spiders.md) gives **all 83,848 pairs** where each tree has at most one branching vertex. The count coincides with that for [diameter at most four](radial/diameter/README.md). [Same count, different trees](partitions/index.html) pairs all 376 shapes and [explains the bijection](partitions/README.md) at every order from five on. The [search with four fixed vertices](hinge/spider-search.md) complements the direct placements.

[A spider can now meet a shallow tree](hinge/MIXED.md) in either order. The [combined count](products/union.md) tests three larger families, together **143,943,045 distinct pairs**. Choose each tree independently from the union of spiders and trees of diameter at most four. Or choose each from the union of trees of maximum degree three or less and trees with at most five leaves. Or take [at most five nonleaves each](hinge/MIXED55.md).

[Give order 17 another home](side/README.md) moves a single edge of the smaller odd host. It accepts 134 specified 17-trees with arbitrary smaller requests, including four branches with three leaves each. In the two larger hosts, 27,496 spanning shapes can leave this remainder.

[A third choice for the even trees](escape3/move3.md) starts with 109,169 undecided pairs at orders 18 and 16. [Reusing smaller graphs](escape3/more3.md) cuts the list to 3,215. [Letting the placement depend on the 14-tree](escape3/conditional3.md) covers at least 2,393,107,587 of 2,393,110,440 pairs, leaving 2,853 open in this host. [Fresh partitions](escape3/end3.md) reduce that count to 2,269. [Two search priorities](escape3/extend3.md) reduce it again to 1,923. A [more focused search](escape3/focused3.md) leaves 503. [The final replay](escape3/finish3.md) closes all 503, giving a third complete even host and [53,350 spanning shapes](escape3/rows3.md) by the width-four argument. [Using the actual 17-tree](escape3/window17.md) gives 183 specified pairs. [Five rows](escape3/fifth.md) add 45 more examples and [transferring placements from order 17](escape3/transfer17.md) gives 28. The [combined count](products/union.md) removes overlaps with the other methods.

## What the new trades cover

* **19 choices at order 17.** Start from the twelve high-degree cases. [Double stars](double.md) add four choices and [two branches on a star](arms/README.md) add three more. Each of these arguments lets the other trees vary freely. [Explore the double stars](double.html) offline.
* **44,797 choices at order 19.** [Four edges to try](escape/README.md) derives four alternative divisions and an infinite family under a lower-order hypothesis. [Combining choices](escape/extended.md) adds 6,468 spanning shapes to the 38,329 strict removals. Of these, 44 would be missed by simply merging the two earlier lists. The order-17 tree is unrestricted.
* **At most three nonleaves in the spanning tree.** [Grow a second group of leaves](three/README.md) covers all 73 shapes of this type, including the 19 that cannot be removed strictly. The smaller requests are arbitrary. The proof combines trades, incidence counting and short integer-partition tables.
* **All seven positive splits on a three-edge path.** Hang 15 leaves from its two ends, with at least one leaf at each end. The [distance-three argument](four/README.md) and its two continuations now handle every such spanning tree. Six of the seven fall outside strict removal.
* **A center with three branches carrying 10, 3 and 2 leaves.** [Growing branches](fusion/grow/nineteen.md) starts with any decomposition at order 18 and preserves every old shape. A [uniform version](fusion/grow/README.md) lets the number of branches grow with the order. It assumes the smaller packing is given.
* **One spare vertex can take edges from two rows.** [Changing two rows](fusion/moves/README.md) gives 129 possible outcomes. Every initial packing permits at least one of them, and none is isomorphic to a one-row change. A separate test needs only two possible changes for 8,024 shapes at order 18.
* **Use the whole smaller packing.** [Donating a star from a block](fusion/moves/stars/README.md) handles 60 of the 87 shapes without center leaves under conditions on the largest even orders. In every example the 17-tree is unrestricted. [A single swap in the smaller half](fusion/moves/reverse/README.md) gives 256 pairs at orders **19 and 18** and another 256 at orders **20 and 19**, with all smaller trees free. These counts use only the examples without center leaves. At higher orders the swap requires two lower packings as input.
* **Which orders should donate leaves?** For every spanning tree of diameter four, [a cycle of transfers](fusion/moves/reverse/diameter.md) lets the smaller odd orders vary freely, with conditions on at most four even orders. [Reversing the roles](fusion/moves/reverse/opposite.md) leaves every even order arbitrary and gives 1,341 non-strict pairs with a condition on the 17-tree alone.
* **Choose the even packing.** [One changed edge](escape2/README.md) gives a second even host for [all 2,393,110,440 pairs](escape3/finish.md) at orders 18 and 16 with every smaller even request. The [first reduction](escape3/README.md) leaves 7,481 pairs, the [second](escape3/supplement.md) leaves 157, and the final replay checks all 4,493 remaining triples. This frees 6,149 extra spanning shapes on the odd side. [A broom argument](escape3/star.md) and fourteen direct placements finish all remaining cases of that split with a star at order 16. [Merging a star in this changed half](escape3/join.md) gives a reduction for arbitrary orders and covers 2,868,236 pairs at orders 18 and 16. If instead the even packing is given, [four alternatives are optimal](escape2/row_limit.md) under the specified permutations.

[Keeping a whole smaller half](fusion/columns/README.md#leaving-a-whole-smaller-half) fits exactly 175 of the 215 diameter-four trees at order 17. The [criterion for three or more hubs](fusion/columns/radial.md) and the [two-hub case](fusion/columns/two.md) have been tested exhaustively through order 22. The remaining 40 shapes at order 17 need a different approach in this model. [The changed host](fusion/columns/changed_all.md) loses just one case at order 19 among the 166 trees with at least three hubs. Its center has degree five and its hubs carry 3, 3 and 5 leaves. [Adding the two-hub test](fusion/columns/changed_two.md) brings the changed host to 171 of 215. For the tree with four three-leaf branches, a [specific star conversion](fusion/columns/README.md) requires the same donor twice.

These lists overlap. None of the conditions is necessary for a packing. The counts describe particular constructions. For the new checks run the following from this folder, in addition to the lower replays linked in the notes.

~~~sh
python3 -IB arms/check.py
python3 -IB three/check.py
python3 -IB four/check.py
python3 -B four/bridge.py
python3 -B four/one_leaf.py
python3 -IB four/moves.py
python3 -IB fusion/grow/check.py
python3 -IB escape2/row_limit.py
python3 -IB split/check.py --through 9
node escape/escape.js --list
node escape/windows.js --wide --detail
~~~

## Two ways in

On points numbered 0 through 18, the pairs whose sum is less than 19 form a graph with 90 edges. Call it $H_{19}$. The remaining 81 edges already admit all even requests by the [previous replay](../../certificates/erdos-743-parity/README.md). Can we put every list of odd trees in the 90 edges?

There are $317{,}955$ largest trees and $48{,}629$ second trees. That gives **15,461,833,695** pairs before choosing a single smaller tree. A common intermediate graph lets us handle a whole rectangle of pairs at once. The [previous rectangle search](../codex-tree-lab-20261216/packing/crossing.md) also needed a second idea for its last pairs. The third tree could change the placements of both larger trees.

A different route begins with any packing on 18 points. Add the nineteenth as the center of a star and trade incident edges with smaller trees. This approach can move edges between the two halves. The question is how much of the desired shape we can force while preserving the smaller trees.

## When one smaller tree can help

[One donor](fusion/README.md) gives an exact test for replacing a single smaller request and then using all the new spokes. Every spanning tree has a suitable partner at each of orders 17 and 18. Yet only [0.292212% of lists](fusion/census.md) meet this test at order 19. A [proposed asymptotic](fusion/asymptotic.md) explains the gap and predicts the typical order of a successful donor.

[The missing spokes](fusion/index.html) lets you cut both trees and try the join on the remaining labels. [A second construction](fusion/multi.md) uses two copies of a nine-vertex tree. It covers 334,716 pairs at orders 19 and 17 with the order-18 tree and all smaller requests arbitrary. Combining the single, adjacent and two-copy tests covers [0.297066261% of complete lists](fusion/joint.md) after removing overlap.

## Starting references

* [Gyárfás and Lehel](https://users.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf) for the original setting.
* [Fishburn](https://doi.org/10.1002/jgt.3190070309) for the half-complete hosts and [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) for a recent account of finite proofs and paired families.
* [Problem 743](https://www.erdosproblems.com/743) for context. We make no claim of priority or a solution at general order.

## After the two largest odd trees

The [505 verified destinations](destinations/BANK.md) each accept every choice of trees on 15, 13, 11, 9, 7, 5 and 3 vertices. Each has 56 edges. Varying these graphs gives more ways to land after removing the two largest odd trees. The proof for the destinations is independent of how often we can reach them. The first full pair count uses only the original 120 entries.

[Two independent counts](products/README.md) show how to compose placements through a common middle graph. The short replay exercises both removal orders and the shortcut through the previous order-17 proof. The first full input has 278,269 middle graphs specified by tree placements. The [targeted search](products/search.md) adds 236,896 seeds for replay with all 250 destinations. The [joint search](products/search.md#ask-for-a-particular-pair) and deeper sampling add another 187,177. All 702,342 words passed the tree checks. Both readers verified the combined count, including the 7,783,904 gaps just before the joint search. With 505 destinations the [two new batches](products/README.md#505-destinations) bring the total to 816,526 instructions. Open [Pick two trees](products/pairs.html) locally to explore 192 example placements and download the edge lists.

The [larger-order branch argument](arms/growth.md) goes in another direction. Given a packing with a star two orders below the largest tree, how many branches can we grow on that star? Its starting-packing hypothesis is essential to the argument.

## A method fails on 26 pairs. All 26 pack.

A [degree obstruction](fusion/cut/README.md) excludes every one of the 505 destinations for 26 pairs of trees with branches of length two. The most symmetric example has [a hand proof](fusion/cut/symmetric.md). Fourteen pairs are covered by earlier arguments. For the other twelve, [let the fourth tree influence the first two](adaptive/README.md). The independent replay checked 593 upper placement records and 4,791,399 lower injections. Every smaller tree is arbitrary. Try [Seven ways through](adaptive/index.html) to see how one of the smaller trees can force a choice of labels on the two largest.

All **4,698 pairs** in the [height-two family without center leaves](radial/README.md) now have proofs with every other tree arbitrary. This includes 48 explicit changes to the division of the edges for [three pairs](radial/README.md#two-rows). The [extension to diameter four](radial/diameter/README.md) allows center leaves on either side. It covers all 78,905 pairs of diameter exactly four. Including stars and double stars gives **all 83,848 pairs of diameter at most four**. [Four edges across](radial/diameter/index.html) lets you pick any pair on the map and inspect both trees. [Who gets the edge?](radial/diameter/edges.html) shows how 4,054 layouts distribute the 90 odd edges in the final 179 cases.

The [broom obstruction](escape3/brooms.md) shows why even a large choice of destinations can miss a family of pairs in the changed even graph. It applies regardless of the degrees in the remaining clique.

## When two paths compete

[Play one tree at a time](hinge/play/index.html). Choose paths or stars at orders 15, 13 and 11, then any trees at the last four orders. Every one of the [12,408 histories](hinge/play/README.md) completes the same two initial placements. The smaller positions lead to a classification of online strategies. Up to isomorphism there are [15 winning hosts at order 7](hinge/TAIL7.md), [78 at order 9](hinge/TAIL9.md) and [488 at order 11](hinge/TAIL11.md), ignoring isolates.

[Count crossings](paths/colors.md) decides the largest-path question by two tests for up to five centers. A six-center example beats both tests. With four centers, four further inequalities decide whether every sequence of paths and stars works. [What remains after paths](hinge/PREFIX.md) shows how missing edges among the surviving centers can rule out every clique cover of the required size.

[A small counterexample](paths/README.md) accepts each individual path test and fails when two paths are requested together. The obstruction leads to a counting test for the leftover graphs. A separate constructive check covers all 6,400 mixtures of smaller odd paths and stars for a selected ten-by-ten grid of the two largest odd trees. These examples make no assumption about the even trees.

## A star, split in two

Open [the offline page](double.html) locally to choose a second center and trade leaves. Every example checks all 171 edges, and the download includes the owner of each edge before and after the trades. The [counting proof](double.md) covers **all eight double stars at order 17** with every other order through 19 unrestricted. Four of these shapes lie outside the previous twelve, bringing the combined total to sixteen columns. The first pass below counts only the original twelve.

The examples illustrate the argument. To test them, run these commands here.

~~~sh
node double_check.js
python3 -B double_browser.py
~~~

The [first check](double_check.js) needs only Node. It verifies that the three input lists match [Borrow a leaf](../codex-tree-lab-20261216/packing/swap.html). Across 102 starts and 919 choices of partner it tests all 16 splits and each individual group, giving 23,689 checks. It reconstructs the partitions by union-find, compares the permutations of the donors edge by edge and validates the exported lists. It rejects an invalid start, a repeated selection and a repeated edge.

The optional [browser check](double_browser.py) needs Python, Playwright and Chromium. Set `CHROMIUM_PATH` for a custom executable. The page runs offline at widths 320, 390, 768, 820 and 1280. The test exercises the controls, checks for overlapping circles and verifies that the downloaded file lists every edge.

## First pass · change one edge

The [first replay](first.cpp) covers **5,440,888,458** pairs, with every choice of smaller trees allowed. The count includes the twelve previously settled columns. There are **38,329** complete rows. The remaining 10,020,945,237 cells measure what these particular moves miss. They give no obstruction to packing.

1. Start with $H_{17}$. Either keep it or delete one edge and insert any absent edge on the nineteen labels. Try to embed the result in $H_{19}$ with a nineteen-tree left over. Inside that result try to embed $H_{15}$ with a seventeen-tree left over. If the intermediate graph is $H_{17}$ itself, all seventeen-trees work by the previous proof.
2. In the opposite order start with $H_{17}$ and add the edges from 0 to 17 and 18. Again allow one exchange. Look for the seventeen-tree first and the nineteen-tree second.

Both steps give products. Any outer injection composes with any inner injection through the same graph. Each tree credited to a product is identified again by subtracting its actual injected edges. The first step produces 3,397 nonempty products and the second 2,717. They overlap.

Use a C++17 compiler from this directory. The program counts the union in groups of 8,192 rows and checks the totals. No large output files are needed.

~~~sh
c++ -O3 -std=c++17 first.cpp -o /tmp/atlas-first19
/tmp/atlas-first19
~~~

Use `--controls` for just the invalid injection, missing edge and small overlap checks. For the lower claims run the [certificate through 18](../../certificates/erdos-743-parity/README.md) and the [three commands at order 19](../codex-tree-lab-20261216/packing/branches19.md#replay). The first pass takes these as inputs to the argument. It uses the same catalogue and embedding routine as the base proof. A second search using a different tree identifier gave the same total.
