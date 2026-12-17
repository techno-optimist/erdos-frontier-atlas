# When two paths compete

[Count crossings](colors.md) turns the obstruction here into a complete test for up to four centers. [After a path](../hinge/PREFIX.md), a clique of centers can be too much to ask.

Take four mutually adjacent vertices. Give each its own set of neighbors on the other side, with no edges within that other side.

| Clique vertex | Neighbors outside the clique |
|---|---|
| 1 | a b |
| 2 | a c d |
| 3 | c d e f |
| 4 | a c d g h |

This graph has 20 edges, the right number for trees of orders 9, 7, 5 and 3. **Every list with at most one path and all other trees stars works. Two paths can fail together.** This is an obstruction in a possible leftover graph. There is ample room to change earlier placements in the complete graph.

Here are the paths for the four individual tests. First remove the larger stars, taking the largest remaining clique vertex as center each time. After the displayed path, take the remaining stars in descending order.

| Order | Walk |
|---:|---|
| 9 | b–1–a–2–c–3–d–4–g |
| 7 | b–1–a–2–c–3–e |
| 5 | b–1–a–2–c |
| 3 | b–1–a |

Every nine-vertex path has to alternate between the two sides. It needs at least five low vertices since there are only four clique vertices. And it can have at most five low vertices since those form an independent set. So three different low vertices have to be **internal** to the path. Only a, c and d have at least two neighbors. Each has three neighbors, so after the path all three have at most one. Every low vertex now has degree at most one. A seven-vertex path would have to put all five of its internal vertices in the four-vertex clique. This is impossible.

## A count for any number of paths

Let the clique have $m$ vertices numbered 1 through $m$, with independent neighborhoods $A_i$ of size $i+1$ outside the clique. Ignore isolated vertices. Call the other vertices low. The degree of clique vertex $i$ is $m+i$. The graph has $m(m+1)$ edges. Ask for the odd orders $2m+1,2m-1,\ldots,3$.

* A largest star at vertex $m$ leaves the smaller problem with $A_1,\ldots,A_{m-1}$. For $m>1$ its center is forced by degree.
* A largest path alternates, as above. Contract each two-edge step through clique vertex $i$ to a pair in $A_i$. The pairs must form a single path on $m+1$ low vertices. Conversely any such choice gives a largest path by subdivision. After removal, clique vertex 1 has lost both of its low neighbors. Move it to the low side. The clique is now $2,\ldots,m$, and each remaining neighborhood loses two members and gains vertex 1. This again has exactly the required sizes.

Suppose the first $r$ requests are paths. Let $d(x)$ be the original degree of a low vertex. Then necessarily

$$
\sum_{x\ \mathrm{low}} \min\{r,\lfloor d(x)/2\rfloor\}\ \ge\ r(m-r).
$$

Indeed after $j$ paths the next path needs $m-j-1$ internal low vertices. At most $j$ can come from the old clique. Sum $m-2j-1$ for $0\le j<r$. Each original low vertex used internally spends two of its original edges, and it can be used at most once per path. The same test applies after any initial run of stars.

The example gives $3<4$ for $r=2$. This test is necessary. It misses four other examples in the table below.

## Sharpness within this family

With up to three clique vertices, the single-path tests suffice for **every** mixture of paths and stars. In the two-vertex case a five-vertex path exists exactly when the two neighborhoods meet. After removing a seven-vertex path, the two smaller neighborhoods share the newly demoted vertex, so a five-vertex path is automatic. A leading star simply reduces the question by one.

For four clique vertices, add just one test to the individual ones, a nine-vertex path followed by a seven-vertex path and stars. If the first request is a path, use the first placement from this joint test. A second path works by choice and then a five-vertex path is automatic. A second star still leaves the shared low vertex for the two smallest neighborhoods. If the first tree is a star, apply the preceding three-vertex result. Thus at these sizes the same choices can even be made **online**, seeing one request at a time.

The [finite check](small.py) enumerates all 1,017 four-vertex cases up to isomorphism. The clique is distinguished by degree, and its vertices have different degrees. Start with fourteen low labels, enough for disjoint neighborhoods. When adding the next neighborhood, group low labels with identical incidence so far. Choose a count from each group. Permuting labels within a group has no effect. The final invariant is the multiset of incidence masks with zero entries discarded.

| Nonisolated low vertices | Possible | Pass every single path | Pass every mixture | Ruled out by the bound |
|---:|---:|---:|---:|---:|
| 5 | 9 | 7 | 7 | 0 |
| 6 | 69 | 51 | 51 | 0 |
| 7 | 186 | 113 | 113 | 0 |
| 8 | 262 | 129 | 121 | 7 |
| 9 | 237 | 91 | 63 | 26 |
| 10 | 151 | 34 | 11 | 22 |
| 11 | 71 | 4 | 0 | 4 |
| 12–14 | 32 | 0 | 0 | 0 |
| **Total** | **1,017** | **429** | **366** | **59** |

The last column counts only hosts that passed all single-path tests and then violated the inequality for two paths. There are 63 failures of the joint test. The first occur with eight low vertices, as in the example. This claim concerns the specified family and clique size.

## Back at order 19

The [100 starting placements](starts.txt) use ten choices each of the trees of orders 19 and 17. These are shapes with many missing partners in an early search. The sample is deliberately difficult and gives no statistical estimate. For **every pair in this grid** the odd orders from 15 down may independently be paths or stars. The even orders are arbitrary by the [parity certificate](../../../certificates/erdos-743-parity/README.md). Other calculations can overlap these examples.

Each line gives two zero-based indices in the certificate tree catalogue followed by two parent words on the labels `0123456789ABCDEFGHI`. A root points to itself and a dash means absent. Both words describe trees in the same $H_{19}$, where distinct labels are joined if their sum is below 19. Removing the two trees leaves a graph of the above form with seven clique vertices. Some placements have more than fifteen nonisolated labels.

For discovery we assigned three roles to each label simultaneously, one in each tree and one in the remaining graph. The three degrees must sum to the host degree. Edges between nonleaves of each tree are forced. Leaves with the same parent can be assigned last. For the remaining graph try seven high degrees $14,\ldots,8$ on a clique, allowing any low incidence mask. We required a common neighbor of the high vertices of degrees eight and nine. This uses the five-path test after removing all larger stars. We then checked all later choices directly. The [earlier joint search](../../codex-tree-lab-20261216/packing/discovery.md#sharing-a-search-across-many-children) used a specified list of destinations.

Run from this folder with Python 3.9 or later. A C++17 compiler is needed only to verify the catalogue names.

~~~sh
python3 -IB small.py
python3 -IB check.py
c++ -std=c++17 -O3 ids.cpp -o /tmp/atlas-path-ids
/tmp/atlas-path-ids starts.txt
~~~

[The strategy](paths.py) contracts the path steps. At each stage the chosen pairs must form a linear forest, with no cycle and no degree above two. The code tracks its open endpoints and requires one component at the end. For the next request, a star deletes the largest neighborhood, while a path must leave a successful strategy. [The checker](check.py) reconstructs the actual labeled edges on both branches. It tests inclusion, order, connectivity, degrees and exact exhaustion at each leaf. It also compares the shapes of both top trees by rooted words and rejects five damaged inputs. The three-vertex path and star coincide. Thus there are 64 distinct selections per pair, giving 6,400 full partitions of the 90 odd edges. [The catalogue check](ids.cpp) verifies all 100 names independently of that comparison.

This says nothing about a general tree on 15 vertices in place of the path or star. The [product replay](../products/README.md) is a different way to address arbitrary smaller trees.
