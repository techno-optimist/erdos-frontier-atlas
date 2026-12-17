# Reading the missing pairs

The first two-reader result left 70,605,129 pairs. What makes some pairs hard to cover by a product of two lists? A useful example is the tree at index 23,735 in the [leaf-extension order](../../../certificates/erdos-743-parity/trees.hpp) at size 17. Its center has four neighbors, each with three more leaves. All five nonleaves have degree four. One other stubborn case, index 39,352, also starts with four equal arms. This time each arm goes through a vertex of degree two and ends at a vertex with two leaves. Distinct orderings of the four arms repeatedly give the same tree.

## Pick the outside tree first

A product has two kinds of witnesses. A middle graph can be placed inside the initial host, leaving one of the two top trees. Then a destination can be placed in the middle graph, leaving the other tree. In the first experiments we made small changes to the middle graph and tried to find both kinds of witness. Later we started with a **particular missing shape** on the outside. This guarantees a first witness.

The following construction makes many samples quickly. Label the host from 0 to 18 as in the [replay](README.md). Positions 0 through 9 form a clique. Positions 18 down to 10 are independent and have neighbor sets equal to successively longer prefixes of that clique.

1. When placing the seventeen-tree first, pad it with two isolated vertices and reserve one incident edge at every host vertex for the spanning tree. For the other order there is no padding or reservation.
2. Choose the independent positions in order of increasing host degree. At position of degree $r$, require the union of neighbors of all the vertices chosen so far to have size at most $r$. Avoid vertices adjacent to an earlier choice. Memoize by the set already chosen. The neighbor union is determined by that set.
3. Randomly assign each newly required neighbor to one of the empty slots in the current prefix. The bound on the union guarantees enough slots. After the ninth choice assign all remaining vertices to the remaining clique slots. Reject a failed reservation. This gives a legal placement because every required edge either lies in the clique or has just been tested against its prefix.
4. Remove the edges. The destination needs a seven-clique with degrees 14 through 8. Compare these with the seven highest remaining degrees. An exact fit at a vertex leaves no incident edge there for the inner tree. Prune if too many vertices must be omitted. Use the shared-prefix search in [the inner reader](images.hpp) to test placements.

Sampling is biased. Duplicate filtering, degree filters and all the following selection steps are discovery tools. The two readers can credit only actual placements. They do not need to reproduce a random sequence.

## What to keep

First try a few destinations per sample and reward large inner lists. A second pass gives more weight to inner shapes that still have many missing partners. Discount an inner shape if many samples already reach it. Greedily take a good sample, remove the weight of its covered shapes, and repeat. A third pass restricts attention to the exact missing partners of the selected outside shape. Before identifying the inner tree, filter by a hash of its degree multiset. A collision here merely admits more work.

The [first supplement](focused.xz.txt) came from these runs. The table shows the discovery counts. The full replay is the test of the final line. A smaller number means fewer uncovered pairs. The middle column counts only extra seeds retained after the original 278,269.

| Search | Additional words so far | Unresolved pairs |
|---|---:|---:|
| Original words, expanded bank | 0 | 32,841,231 |
| Large inner lists, nineteen first | 103,013 | 16,643,726 |
| Weighted choices, seventeen first | 143,348 | 12,793,256 |
| Weighted choices, nineteen first | 225,990 | 8,324,076 |
| Exact partners of 96 seventeen-trees | 232,041 | 7,910,449 |
| Exact partners of 160 nineteen-trees | 236,896 | 7,783,904 |

The last two searches tested up to 60,000 and 36,500 placements per outside tree respectively. For the seventeen-trees they retained up to 64 per tree and for the nineteen-trees up to 42. We then let each selected middle graph help any other outside tree it could reach. Some choices were duplicates or covered only pairs already settled elsewhere. We kept a word if it supplied at least one new pair.

## What if the destination works only sometimes?

A short experiment used a further 1,800 candidate graphs with incomplete lists of supported fifteen-trees. For each fixed upper pair combine all the lists reachable here by intersecting their **missing** sets. Empty intersection would be enough, provided each positive entry has been checked down to the final order.

At the 12,793,256 stage we sampled 3,199,517 missing pairs by hashing and tried every 25th original seed, 11,131 seeds in all. This reached 562,603 sampled pairs, but only 9,846 had an empty intersection. Another 6,268 were missing just one choice at order 15. These are exploratory figures from a subset with search limits. No credit in the reported pair counts depends on these partial graphs. They suggest that improving a few specific lower placements could be more useful than adding many weak ones.

For another route, see the [path conflicts](../paths/README.md). Even the ability to place each path separately with all the other requests stars can be misleading.

## Ask for a particular pair

Try to place the trees of orders 19 and 17 simultaneously, leaving one of the 250 destinations. Call their edges red and blue. At a host position of degree $d$, if we put a red vertex of degree $r$ and a blue vertex of degree $b$, the remaining degree is fixed at $d-r-b$. This is an unusually strong constraint. In every destination any degree from 8 through 14 determines a unique clique vertex. At degrees below eight we can keep all compatible low masks together, including zero for an unused position.

[The program](direct.cpp) assigns one host position at a time. Each nonleaf has its own identity. Each tree's leaves share one role with a count, as do the two absent blue vertices. Maintain the set of destinations with enough copies of every low mask used so far. Also keep the possible red and blue roles and low masks at each open position. Choosing a role can force an edge to a previously placed nonleaf, exclude an edge, consume a pendant edge or force a particular clique neighbor. If a required role has only one possible position left, require it there. Pick a position with few choices and repeat.

At the end some edges may still run between a leaf and a nonleaf of either color. Try both colors under the outstanding degree requirements. Assign the actual leaf labels only after that step. Check all three permutations and all 171 unordered pairs. A success prints two words, one for each order of removal. The two intermediate graphs can reach quite different sets of other pairs.

For example, use zero-based indices in the [leaf-extension catalogue](../../../certificates/erdos-743-parity/trees.hpp). Run these commands in this folder.

~~~sh
c++ -std=c++17 -O3 direct.cpp -o /tmp/atlas-joint19
c++ -std=c++17 -O3 -pthread replay.cpp -o /tmp/atlas-words19
bank=../destinations/bank250.txt
printf '69427 23735\n165577 10741\n262223 37668\n' |
  /tmp/atlas-joint19 "$bank" 2400 |
  /tmp/atlas-words19 --words "$bank"
~~~

The solver accepts up to 512 destinations with at most 63 distinct low masks including zero. In the example it reached destinations 21, 152 and 241 and both words for each pair passed the tree check. The limit of 2,400 search nodes applies separately to each pair. A third argument can shuffle the order of choices. The precise search order can vary with the standard library. `undecided` always leaves the question open. The solver is a discovery tool and is outside the trusted replay.

### Cost of a successful search

In four samples of 350 pairs each, a search that tried separate low masks at each step found 648 successes within 4,500 nodes per pair. Grouping the masks and propagating the forced assignments gave 841 on the same samples. Repeated shapes and pairs can occur in these trials. They are useful for comparing search strategies, not for estimating a population proportion.

The first joint run sampled four lists of 4,000 pairs with a limit of 3,200 nodes each. It skipped pairs already covered on the way. The next run tried 156,059 pairs with a limit of 2,400 nodes each. When comparing the two ways to remove the trees, it asked for at least three new pairs from the better order and five from the other. The last two rounds instead took the **earlier** missing lists at 7,783,904 and sampled up to 255,000 placements each for 700 selected seventeen-trees and 79,000 each for 3,000 nineteen-trees. The count of new words includes only words retained upon combining the searches.

| Search | Words beyond the first 515,165 | Pairs still missing in discovery |
|---|---:|---:|
| Four samples | 13,000 | 6,789,656 |
| Larger joint search | 81,813 | 3,829,031 |
| More seventeen-first placements | 133,444 | 2,910,833 |
| More nineteen-first placements | 187,177 | 2,311,402 |

These intermediate counts describe the search log. The [larger replay](README.md) only needs the supplied words and the lower proof. It checks the two earlier word files as prefixes and checks the combined final result.

### A warning about a promising change of host

In a grid of twelve difficult rows and twelve difficult columns, allowing two million search nodes with the 505 destinations produced 57 successes. For the first 36 undecided pairs we tried a wider version of the [row moves](../escape/README.md). In a row $y$ from 2 through 6, transfer a nonempty proper subset of its even neighbors to 0. Complementary subsets give isomorphic hosts, so there are 57 alternatives altogether. With a limit of 45,000 nodes for each alternative, only seven of the 36 pairs gave even one hit. And any one hit would still require an even packing whose owners permit that move. This was a reason to try more flexible destinations. A search failure proves no exclusion.


## Reopening the same positions with more destinations

The [505-graph proof](../destinations/BANK.md) suggested returning to the same middle graphs. Start with the sparse list of 2,311,402 gaps in the 250-graph calculation. For these gaps it suffices to look for placements of each of the 255 new graphs in each old middle graph. Reusing the first 278,269 seeds filled 792,962 gaps. The other 424,073 filled 803,922, leaving 714,518.

We next used the [joint search](direct.cpp) on specific pairs from this smaller list. Try one per active row, starting from rows with few gaps. On other passes sample more choices on long rows, or reverse the roles and work by columns. For a successful placement consider both middle graphs. Count the pairs still useful in each product. Try the larger contribution first, keeping it if it adds at least two. Keep the second if it still adds at least four. Batches of 96 can be searched in parallel and then credited in order.

With a limit of 3,800 search nodes per trial, 300,027 trials supplied [53,130 seeds](joint505.xz.txt) and covered 349,303 more pairs in this search. For example the count on the hardest 17-tree at index 23,735 fell from 27,943 missing partners to 17,240. At this stage 365,215 pairs remained across 41,362 rows and 16,218 columns. The [verification driver](check.py) starts from the full matrix and searches each middle graph with all 505 destinations.

For the [second list](second505.xz.txt) we raised the limit to 12,500 nodes and accepted a first middle graph that added even a single pair. We saved the other if it added at least three more. In 265,038 trials this found 61,054 seeds and filled another 174,600 cells. The 190,615 gaps at this point lie in 26,891 rows and 11,398 columns. On the order-17 side, the most difficult column still has 14,648 missing partners. It is the shape with four branches of three leaves apiece. On the order-19 side the largest gap comes from the spider with six legs of length three, with 3,552 missing partners.

A different sample tried the unchanged half graph and each of the four [single-edge changes](../escape/README.md) with 9,200 nodes apiece. We tested 200 samples from distinct rows, 200 from heavily represented columns and 200 from heavily represented rows at the earlier 365,215-gap checkpoint. The numbers that passed all four changes while failing the original trial were respectively 6, 12 and 8. The samples need not be disjoint. These probes helped choose where to spend more time. No coverage credit is taken for them.

## Three exploratory tests

These tests motivated the changes of method. The numbers in them describe individual search runs. They do not enter the certified pair count.

* **One new split or four?** For 210,000 middle graphs, try the [four single-edge changes](../escape/README.md) on 2,048 difficult rows and 6,144 other sampled rows. In the latter sample 1,416,647 pairs lacked an ordinary hit. Requiring a hit in all four alternatives left 1,288,036, while accepting any one would leave 563,171. In the difficult rows the corresponding figures were 12,852,076, 12,437,756 and 8,247,834. The optimistic rule would require extra evidence about which even packing is available.
* **What if we relax the lower target?** On a ten-by-ten grid we kept the degrees 14 down to 8 and the clique on those seven vertices but searched over the low neighborhoods. A budget of 70,000 nodes gave 95 placements. More search gave all 100. This only shows how to place the first two trees. The missing step is to handle every lower request in a remainder chosen this way.
* **What if different remainders can cooperate?** For the same 100 pairs we considered the 7,741 possible third shapes at order 15. With an inventory of 6,049 lower graphs at order 13, the first candidate in each cell gave 481,015 hits out of 774,100 triples. Combining up to five candidates raised that to 689,981. Only three cells reached all 7,741. In 33 cells even the 15-star was still missing. The [pilot table](pilot.tsv) gives the two catalogue indices and the number of gaps after each distinct candidate. Subtract the first and last counts from 7,741 in each line to recover the two totals. The last field lists up to twelve of the unresolved indices. Later [adaptive certificates](../adaptive/README.md) retain only the placements needed to verify specific successes.

The wider split idea did yield [three examples using two rows each](../radial/README.md#two-rows). In a separate sample of 200 pairs in difficult rows, a budget of 3,500 nodes gave 72 hits in the ordinary host. Only four additional pairs accepted every one of the first four changes. None of the other 124 gave the following stronger test through row five. For each row retain the possible sets of edges owned by the 18-tree for which the corresponding split has **no** recorded successful placement. If one can pick a set in every row without forming a cycle, this test stops. If no such choice exists, every even packing offers a successful switch. Testing only inclusion-minimal retained sets suffices, since deleting edges preserves acyclicity.
