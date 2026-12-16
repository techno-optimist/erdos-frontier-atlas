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
