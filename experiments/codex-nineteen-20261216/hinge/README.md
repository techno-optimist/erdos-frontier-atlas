# Move one end of one edge

[Two restrictions at order 19](ONLINE.md) combines explicit upper placements with exact results for a descending game. [Play a strategy](play/index.html) or [change the opening pair](three/index.html). The winning hosts are classified at [7](TAIL7.md), [9](TAIL9.md), [11](TAIL11.md) and [13](TAIL13.md), with [a separate enumeration](AUDIT.md). [The game ends at 15](TAIL15.md).

[A spider and a shallow tree](MIXED.md) covers 634 pairs at orders 19 and 17 with every smaller tree free. [Another 55 pairs](MIXED55.md) cover cases with few leaves, low degree or few nonleaves. [What remains after paths](PREFIX.md) finds a smaller graph where the next centers cannot form a clique.

Let $H_{15}$ have vertices 0 through 14, with an edge between distinct labels whenever their sum is less than 15. **Keep vertex 4, detach its edge to vertex 6, and attach that end to a new leaf.** This keeps the edge count at 56. Interchanging the labels of the new leaf and vertex 14 gives the following adjacency masks.

```text
49150 16381 8187 4087 18351 991 431 127 127 63 31 15 7 3 16 1
```

**Every choice of one tree of each odd size from 15 down to 3 packs in this graph.** The replay below checks a destination of a different kind from the earlier 505.

## How to recognize the difference

Suppose any 56-edge graph works for the entire odd sequence. Asking for seven paths bounds every degree by 14. Asking for a star on 15 vertices forces a vertex of degree 14. That vertex is unique. If there were two, ask for the star and six paths. Whichever vertex receives the star, the other loses at most one incident edge to it. At least 13 incident edges would remain, whereas six paths can use at most 12.

So the large star uses precisely the edges incident with this unique vertex. Removing them leaves a universal graph for sizes 13 down to 3. Repeat the argument. The result is a distinguished sequence of seven centres with 14, 12, 10, 8, 6, 4 and 2 neighbours respectively among the vertices still present. This is the odd case of the star-peeling argument.

Here the centre sequence is 0 through 6. It is missing the edge from 4 to 6. Since the sequence is forced, no relabeling can give it the centre clique of any of the 505 earlier destinations. The graph does contain other seven-vertex cliques.

## Discovery

We began with verified 13-level graphs and adjoined vertices of degree 14. Allowing one absent edge among the seven centres led to a search over which edge to omit. We took samples from the different widths and missing-edge positions, favouring a high sum of squared degrees on the independent side. We also tried the most promising hosts already reached by difficult upper pairs.

The first trial evaluated 240 fresh candidates and 20 earlier ones. We ranked them by the number of 15-vertex requests left unresolved using 6,049 previously scored 13-level graphs, including partial graphs. The displayed graph ranked first. For 129 of the 7,741 shapes this first test still needed help. In 26 of those cases no matching child in that bank had been found.

For a missing shape, we tried placing that tree and a particular 13-vertex request simultaneously so that the rest was a known universal 11-level graph. The intermediate graph after the 15-vertex tree can serve other 13-vertex requests too. Reusing these choices supplied 428 additional 13-level records. This procedure was a search for positive witnesses. The replay reconstructs and checks actual placements independently of the search.

## Letting lower requests choose the upper placements

The same file verifies 15 pairs drawn from a difficult upper search. In this table, the first number identifies a 19-vertex tree and each following number identifies a 17-vertex tree in the zero-based parity catalogue.

| Order 19 | Order 17 |
|---:|---|
| 15862 | 5631, 10525, 10741, 13247, 13249, 13262 |
| 32063 | 5631 |
| 32756 | 10741, 13249, 13262 |
| 71779 | 10741, 13262 |
| 71822 | 5363, 13262 |
| 76895 | 13247 |

For each pair, all smaller odd requests fit in $H_{19}$. A given pair has multiple placements. Each leaves a 56-edge graph. We use the union of their continuation sets, permitting the placement of the two largest trees to depend on the lower requests. The even trees have the independent complementary space described in the parity proof.

The file gives 683 placements and 289 partial destinations. Of those destinations, 92 use 16 live vertices and 197 use 17. Seventy-five have one missing centre edge and 214 have two. The universal graph above has its own proof and is separate from those partial destinations.

## Replay

Run the following commands from this directory, adjusting the relative paths if appropriate. The existing parity certificate and the published 505-destination instructions supply the earlier blocks. Only a C++17 compiler and Python 3.9 or later are needed.

```sh
parity=../../../certificates/erdos-743-parity
tmp=$(mktemp -d)
c++ -std=c++17 -O3 -I"$parity" weave_stream.cpp -o "$tmp/weave"
python3 -IB check_bundle.py "$tmp/weave" "$parity" ../destinations hinge.xz.txt
```

The printable supplement uses base64 around an XZ stream. In its header each U line names a claimed universal graph. Each M line gives the two upper tree IDs, a zero-based destination index and three consecutive permutations of 19 labels. Letters A through S represent the labels 0 through 18. The permutations map the labels of $H_{19}$ into the destination graph, the 19-tree and the 17-tree, with isolated vertices added where necessary. A W line requests additional partial continuations for particular 15-vertex shapes in that row. These selectors only retain possible witnesses. All the selected moves must pass the same checks.

After DATA come the additional lower instructions, numbering children after the 505-destination bank. The reader keeps just the blocks referenced by the new destinations and their lower dependencies, preserving the original parity numbering. The generator reconstructs actual injections, which the independent parity reader checks by subtracting edges and identifying the remaining tree. For every M line the upper checker verifies that the three given permutations partition the edges of $H_{19}$. It tests the universal host separately, then checks each upper pair using the union of the verified continuation sets.

The supplement adds ten order-11 blocks, 1,312 order-13 blocks and 290 order-15 blocks. The printable file has 119,521 bytes with SHA-256 `c09cb690f72469bad02b8fc605b1d1d1440a1be3729b28acea46e8b399a657a2`. The expanded working stream after pruning has 1,821,069 bytes with SHA-256 `8e75b696a7c1835ac2bd9f176e8b601aec55ef54e35303f8694e1c3cde2ae8c6`.


The independent replay accepted the universal host and all 15 pairs on 16 December 2026. It checked 33,669 graph blocks and 6,320,836 child injections.

A [second package](SEVEN.md) covers seven further pairs with missing edges between the centers. These pairs also have a separate proof with a clique in the [height-two study](../radial/README.md). Both approaches count the same pairs.

## How much might this family cover?

More generally, remove the edge from centre $p$ to centre $q$, where $0 \le p < q \le 6$, and connect $p$ to an independent vertex to which it was not adjacent or to a fresh leaf. For a given pair of centres there are $p+1$ choices. Summing over all such pairs gives 56 candidates. This is a small family of search targets. The universality proof above is specific to the displayed graph.

A capped upper search tested those 56 candidates on 262 selected pairs. The displayed graph could be reached in four cases. All 56 together gave placements for 55 cases before imposing universality of the destination. On a separate sample of 36 pairs we found no such placements within the search limits. These are exploratory counts on selected cases, with some searches stopped at 15,000 nodes. The remaining 55 individual graphs have no universal claim here.

## Beyond the first degree test

Take the [505 original destinations](../destinations/BANK.md). The independent side of each contributes at least eleven points to the [degree test](../fusion/cut/README.md). Two more universal graphs score [ten](TEN.md) and [nine](NINE.md). For these 507 graphs a [second degree inequality](SPREAD.md) still rules out the same eight pairs highlighted by the first inequality.

Then a [508th graph](COLLISION.md) has the very degree profile that one of the eight pairs needs. It even passes the counts for the clique degrees. A leaf with nowhere to attach explains why that pair still cannot reach this graph. The [adaptive argument](../adaptive/README.md) allows the smaller trees to influence the placements.

All three additional graphs have a seven-clique. The graph at the start of this note has a missing clique edge and is counted separately. A [sample of 378 pairs](SAMPLE.md) shows how to use the four new destinations. These pairs can overlap earlier counts.

## Further tests

* [Six pairs with center leaves](D4SIX.md) and [another forty](D4TAIL.md) give alternative continuations for the [diameter-four calculation](../radial/diameter/README.md). Each supplement includes the common universal proof, so the block counts overlap.
* [Fifteen pairs of maximum degree three](SUBCUBIC.md) take 759 placements and 628 different remainders. The [individual placement replay](../products/singles.py) also checks 452 other pairs against the earlier destination list.
* [Why smaller stars may have to form cycles](cycles.md) gives fixed placements at every odd order from 11 on. At order 19 there are eight ways to finish the first example with smaller stars. Each forces two disjoint directed triangles of centers. Moving the two upper trees is a separate question.
* [125 spider pairs](SPIDERS.md) use 4,599 upper placements. A [search using four fixed vertices](spider-search.md) finds placements with missing edges between the remaining star centers.

## Checking the same tree IDs in both readers

The [Python verifier](verify_weave.py) and the [C++ tree catalogue](weave_stream.cpp) require the first two fields of a pair record to be canonical nonnegative decimal catalogue IDs. Reading just a numeric prefix could give a different tree from parsing the whole field. For example `2_3735` can be interpreted as 2 by a prefix parser and as 23735 by Python's integer conversion. The current readers both reject it.

Run [the ID checks](test_pair_ids.py) with the compiled runner used above.

~~~sh
python3 -IB test_pair_ids.py "$tmp/weave"
~~~

The check examines the IDs from every plain WEAVE1 package here and the [individual list](../products/singles.txt). It also tests three positive controls and nine malformed records. The compact mixed packages produce ordinary records during their own replays.
