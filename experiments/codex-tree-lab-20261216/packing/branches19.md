# Three edges away from a star

**Finite result for review.** Choose one tree at each order through 19. If the tree at order 17 has a vertex of degree **at least 13**, the trees pack into $K_{19}$. The other orders are unrestricted. Both parity halves can be kept separate.

There are **12** choices for the 17-tree here. This covers **1,706,789,028,567,584,486,664,027,472,636,948,896,000** sequences of unlabelled shapes. The full table has 48,629 columns indexed by this tree. The remaining columns and the unrestricted conjecture are outside this result.

* Degree 16 gives the [original star](leaves19.md).
* Degrees 15 and 14 give four more shapes. A [local argument](arms.md) works on every star placement of the prescribed form.
* Degree 13 gives **seven** shapes. This page gives a computational extension. The freedom to change the smaller odd trees matters. The [swap used in the interactive page](rooted-donors.md) always handles two extra leaves and can fail for three on a fixed placement.

## Start from the star proof

The old labels form a copy of $H_{17}$, joining distinct labels whose sum is below 17. It contains a shortened spanning tree and the seven odd trees of orders 3 through 15. The two restorations in the star proof give a center $x$ outside this copy. The star at $x$ uses every old label except $w$. Keep the two restoration edges, the shortened tree, and the entire even packing.

We may repartition the star and some of the odd donors. Imagine cutting three spokes and getting three edges back from the donors. If the result is a tree, it has degree 13 at $x$. Delete $x$ from it. Apart from isolated leaves, the three edges form one of the following rooted forests, where the root of each component is its neighbor of $x$.

| Edges in components | Choices of roots | Count |
|---|---|---:|
| One component with three edges | A path rooted at an end or inside, or a three-star rooted at its center or a leaf | 4 |
| Two edges together and one separate | A three-vertex path rooted at an end or its middle, and a single rooted edge | 2 |
| Three separate edges | One end of each | 1 |

The checker independently builds the seven types by starting with thirteen spokes and adding three leaves successively at any existing vertex other than the hub. Every type arises by ordering the three new vertices away from the hub. The hub is unique, so free isomorphism suffices.

## How small a part can change?

First try the orders through seven. Testing only the 22 declared universal graphs at that level misses an important detail. The earlier proof also constructs thousands of *partial* graphs that are sufficient for particular requests. Its replay has 14,513 graphs at level seven. We moved up one step, to a level where all 572 graphs are universal.

A block at level $k$ has $\lfloor k^2/4\rfloor$ edges and supports certain lists of odd trees through $k$. It may have more than $k$ labels. An arc embeds a lower block, leaving a tree of order $k$. See [the lower proof format](../../../certificates/erdos-743-parity/FORMAT.md).

For each level-nine graph $G$ on $r$ labels there are $r+1$ possible locations of $w$. If $w$ lies outside $G$, the unused labels are interchangeable for this local question. This gives 6,925 marked graphs. For each we want all seven replacements and all $47\cdot11\cdot3=1,551$ choices of trees at orders 9, 7 and 5. The three-tree is unique.

**What the search does.** Orient three edges of $G$ away from the roots of a forest in the table. Take them for the large tree. Return to the smaller trees the three spokes to their heads. If one head is $w$, give back a spoke to a spare old label outside $G$ in its place. The large tree now includes $w$ and omits that spare label. We reject $w$ at a root. The checker builds the full seventeen-tree for each credited location, including the spokes away from $G$.

Sometimes the new graph for the donors is already a known level-nine graph. Sometimes the nine-tree can be placed so that any smaller requests work. Otherwise the search tries individual requests. Testing the original seven-level graphs alone, or insisting on one placement of the large tree working for all requests, would make the test too restrictive.

## The last exception

After these moves, **145** combinations of block, large shape and smaller list still have a missing location. A missing location records a gap in the search. We only need a way around it.

1. Move up to order eleven. For a fixed eleven-tree, transport each missing location back to the larger graph along its actual injection. A location outside the child can now mean several different labels. Intersect the missing sets over all placements of that eleven-tree. An alternate placement can bypass the difficulty without changing any larger request.
2. For the remaining requests trade three spokes directly with the eleven-level graph. Give explicit placements of the 11-, 9-, 7- and 5-trees. Check that the final two edges meet.
3. One request survives. The 17-tree has a branch $x,y,z$ with two leaves at $z$, and all the other neighbors of $x$ are leaves. The smaller trees through eleven are stars. The missing label is 3 of the partial graph numbered 1,318 within level eleven, block 20,198 of the complete lower stream. This block has **ten** incoming injections. For each, allow the thirteen-tree to move as well. The ten direct witnesses finish the proof.

Why is the incoming list enough? The paired order-17 proof uses either a copy of $H_{15}$ or blocks of order 13. The order-19 star proof can also land directly at order eleven, but only at a **universal** block there. The exceptional block is partial, as checked again here. Thus it can only be used through a thirteen-level arc. The checker records every such arc while reading the original proof. The last step handles the whole list, including placements that might never be needed.

## Replay

From the repository root run

~~~sh
python3 -IB certificates/erdos-743-parity/verify.py --through-18
python3 -IB experiments/codex-tree-lab-20261216/packing/branches19.py
python3 -IB experiments/codex-tree-lab-20261216/packing/arms.py
~~~

Use Python 3.9+ and a C++17 compiler named `c++`. Allow tens of minutes. The second command includes the [star check](leaves19.py). It replays the paired order-17 argument and compares SHA-256 digests of the lower streams through order 15. This ties the pendant and two-leaf cases to the same lower graph list and incoming arcs. The [producer](branches19.cpp) sends positive witnesses to the [reader](branches19.py) through a pipe. Its sorting, graph fingerprints, internal tree numbers and pruning are search aids. The reader uses actual injections, edge subtraction, centroid codes and coverage sets.

A trade word has nine single-character labels in `0123456789ABCDEFGHI`. Read the first six as three directed edges in the old graph. The last three name the spokes to put back in the donor graph. Label $r$ is the spare label, $r+1$ the center, and in the missing-location mask bit $r$ stands for outside. The checker restricts credit to untouched labels for a regular trade, or to the omitted head for a spare-label trade. It checks the resulting tree in either case.

| Record | Meaning |
|---|---|
| `U` | Embed a verified nine-level graph in the 20 remaining edges. |
| `S` | Embed a verified seven-level graph there. The difference must be a nine-tree. |
| `D` | Give the 9-, 7- and 5-trees as consecutive pairs of endpoints. Inspect the remainder. |
| `P`, `A` | Within a level-eleven graph embed a level-nine graph, with an original or alternate placement. The difference must be the requested eleven-tree. |
| `F` | A direct trade with the eleven-level graph, followed by the four larger donor trees. |
| `R` | A direct trade with the thirteen-level graph, followed by the five larger donor trees. |

The replay found 10,098 `U`, 467,941 `S` and 1,010,783 `D` records. It checked 622,326 `P`, 52,333 `A`, 2,975 `F` and 10 `R` records. These are counts of witnesses, many of which cover multiple requests.

The first three records start with the local graph index and trade word. The others start with the letter and local graph index. Graph and shape indices start at zero. The reader requires every original eleven-tree option from the verified lower language, even if the new search offers other possibilities. As a negative control it removes one of the last ten placements, keeps the terminator, and requires rejection.
