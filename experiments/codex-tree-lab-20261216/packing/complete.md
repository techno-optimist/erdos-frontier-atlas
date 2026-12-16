# The last 110 pairs

[Tree packing](../../../certificates/erdos-743-parity/README.md) · [Erdős 743](https://www.erdosproblems.com/743) · 16 December 2026

**Finite computational certificate for review.** On labels $0,\ldots,17$ join two distinct vertices if their sum is less than 18. The resulting $H_{18}$ has 81 edges. The claim is that **any** choice of one tree of each even order from 2 through 18 partitions these edges. The [odd proof](../../../certificates/erdos-743-parity/PAIRS.md) covers the other 72 edges independently, by mapping label $i$ of $H_{17}$ to $17-i$.

The last step was to let a *third* tree change where the first two go. Suppose the only thing we know about a request is its trees $R,B,T$ on 18, 16 and 14 vertices. If we can place those three together and leave a graph accepting every smaller request, we are done. Their placements can depend on all three shapes. This avoids needing a single position for $(R,B)$ that works for every $T$.

## How much evidence is needed?

There are $123{,}867\times 19{,}320=2{,}393{,}110{,}440$ ordered pairs $(R,B)$. A large rectangle of pairs can use the very same middle graph. The proof records 155,457 rectangles in both removal orders, 77,420 direct placements of specific pairs and 8,427 conditional records for 324 pairs.

| Input in replay order | Rectangles | Direct | Conditional | Pairs still open |
|---|---:|---:|---:|---:|
| [First pass](crossing.txt) | 48,775 | 0 | 0 | 479,322 |
| [Targeted rectangles](continued.txt) | 70,900 | 0 | 0 | 198,852 |
| [Third pass](deeper.txt) | 34,048 | 68,621 | 557 | 11,950 |
| [Fourth and fifth](harder.txt) | 1,734 | 8,799 | 1,424 | 110 |
| [Last unions](islands.txt) | 0 | 0 | 6,446 | 0 |

The first two counts use rectangles alone. The last three include the [separate proof](leaves18.md) for the column where $B$ is the star. The last column gives the observed counts in the replays. A gap here means a missing witness for this particular collection.

1. **Rectangles.** Remove either $R$ or $B$, leaving a middle graph. Embed one of the [920 verified destinations](destinations.md) in that graph so that the difference is the other tree. Any successful first move can be combined with any successful second move in the *same* middle graph. One particular middle graph is $H_{16}$, which already handles all subsequent even requests. See the [encoding of X and Y](crossing.md).
2. **Direct placements.** A coloring of the edges exhibits $R$ and $B$ together. The remaining 49 edges must give a verified destination, up to isomorphism and isolated vertices. See the [encoding of D and C](deeper.md#how-to-read-a-row).
3. **Conditional placements.** The coloring again exhibits $R$ and $B$. Embed one of the 4,432 verified graphs on 36 edges in the remainder. If the difference is a tree $T$ of order 14, record a success for **that triple**. Within each pair the union must contain all 3,159 third shapes. That takes 1,023,516 distinct triple witnesses. The lists for different pairs are never pooled.
4. **The star.** The remaining column has its own proof by adding a pendant path or two separate leaves to a packed tree of order 16. The [Python checker](leaves18.py) reconstructs the resulting shapes and checks the language of all continuation requests.

The [lower replay](destinations.py) checks explicit injections for 9,604,720 moves among 38,355 blocks. A destination must actually accept all remaining sequences. The labels on input graphs are insufficient evidence.

## What rescued a difficult pair?

Consider shapes 386 and 18,286 in the zero-based [leaf-extension catalogue](../../../certificates/erdos-743-parity/trees.hpp). Their parent arrays are

~~~text
18    0 0 0 0 0 0 0 0 0 0 1 1 11 11 11 12 12
16    0 0 0 1 1 2 3 4 6 7 8 9 9 10 10
~~~

In a first search for these final pairs we added a star of order 14 to a possible 36-edge destination. Then we tried to realize that 49-edge graph and the two prescribed trees simultaneously. Each success let us try *other* third shapes in the same remainder. The budgeted search found no starting placement at all for this pair.

It helps to fix just **one color**. Here the 18-tree has only four internal vertices. Place them first, then distribute the remaining labels among the four sets of leaves. The [red placement count](last_pair.py) gives 2,068,401 possibilities, counting named internal vertices. Neighbor sets for leaves are nested, so one can count all choices by multiplying four binomial coefficients for each placement of the core. Sample from these and try to color the remaining edges blue, green and reserved. At a fixed vertex the three degrees must add up to its remaining degree. The [three-color search](crossing.md#a-second-pass) applies with the reserved graph one level smaller. When a placement succeeds for one $T$, keep the new pair of red and blue positions and try as many other green trees as possible. Equivalent colorings are merged in the file. This example ended with 276 distinct red-blue placements.

A union of several placements is sufficient for the proof. The search did not try to show that all of them are necessary.

## Two ways of reading the witnesses

[The first reader](paired18.hpp) checks images, identifies the remaining trees at their centers, and marks a grid of pairs. It transposes the grid when the removal order changes. Its [extension](after18.hpp) checks direct and conditional placements. This reader shares tree and graph primitives with the search.

[The second reader](second18.cpp) receives the actual graphs and injections through a pipe. It uses no headers from the search or the first reader. Its matrix always has the 18-trees on the rows. It maps full adjacency masks through each injection, tests containment and subtracts them. It identifies trees by [centroids](centroids.hpp). Here is the independent numbering.

* Give the rooted tree consisting of one vertex the first number. A larger rooted tree is an unordered multiset of smaller rooted branches. If type $i$ has size $m_i$, the number $F(i,s)$ of such multisets of mass $s$ using types numbered at least $i$ is $F(i+1,s)+F(i,s-m_i)$. Count the empty multiset once and negative masses as zero. This both enumerates and ranks all rooted types through size nine.
* On a tree of order $2k$, either one centroid has branches of size less than $k$, or two adjacent centroids split the tree into two rooted trees of size $k$. In the first case rank the multiset of branches. In the second rank the unordered pair with repetition after all the first-case numbers. Both descriptions are reversible.
* A [control](second_controls.cpp) compares this numbering with the leaf-extension catalogue on all 146,346 shapes at orders 14, 16 and 18 and on their label reversals. It checks for both collisions and unused numbers.

The seven clique members in a direct destination have degrees 13 through 7. Every other vertex has degree at most seven and is specified by its set of clique neighbors. A degree-seven vertex outside the clique is adjacent to all seven, so it is a true twin of the degree-seven clique member. Either choice works. An early check requiring *exactly* seven vertices of degree at least seven incorrectly rejected 198 of the 920 verified destinations.

The [event controls](event_controls.cpp) also test the stream directly, including an unauthorized shortcut, overlapping edges, incomplete unions, mixed pairs and a forged final count.

The two checks agreed on 72,690,494 first placements, 51,081,967 second placements, 77,420 direct splits and 1,023,516 third placements. Before accounting for the separate star proof, 607 cells remained, all in the order-16 star column. The complete replay took about 25 minutes in the original run. Timing depends on the machine.

The readers share the witnesses, validated lower banks and the star proof. They do not independently discover the witnesses. Both must accept. The replay checks a finite statement and needs independent review. It gives no conclusion for arbitrary orders.

### Stream format

Each [event](events18.hpp) starts with one ASCII byte. A graph is one byte giving the order, then one three-byte little-endian adjacency mask per vertex. An image lists one unsigned byte per source vertex. Bank indices are two-byte little-endian integers starting at zero.

* `X` or `Y`, middle graph, zero or more `I` images, then zero or more `J` index-image pairs and `E`. The index selects a 49-edge destination. `X` removes the 18-tree first. `Y` removes the 16-tree first. Only the literal $H_{16}$ in an `X` event may replace the entire second list by `H`.
* `D`, red graph, blue graph.
* `C`, red graph, blue graph, zero or more `T` index-image pairs and `E`. Each index selects a 36-edge graph. An image is needed only on the first success for a particular triple.
* `#` and a decimal line giving the first reader's counts of missing nonstars and missing stars. The second reader finishes its own check before comparing these counts.

## Replay

From the repository root with Python 3.9+ and C++17, GCC or Clang, run

~~~sh
python3 -IB certificates/erdos-743-parity/verify.py --through-18
~~~

Allow tens of minutes and about 2 GB of available memory. The stream stays in a pipe. For just the even proof run `python3 -IB finale.py` here. To run only its controls add `--controls-only`. Earlier coverage checks use `crossing.py`, `crossing.py --second`, `finale.py --third` and `finale.py --fifth`.

For a separate diagnostic on the last file, run

~~~sh
python3 -IB union_check.py --cert ../../../certificates/erdos-743-parity --routes islands.txt
~~~

Run `python3 -IB last_pair.py` for the red placement count and the number of groups across all files. The union diagnostic checks all 347,490 last triples against a fresh Python catalogue. It assumes the 36-edge bank has already been proved universal. It makes no assertion about the other records.
