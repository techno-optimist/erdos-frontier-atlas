# Replaying the eleven-test result by edge subsets

[forest.cpp](forest.cpp) is a standalone C++17 calculation of the [eleven-test theorem](ELEVEN.md). It shares the witness graphs and the mathematical question with [probes.cpp](probes.cpp). It uses a separate tree generator, shape classifier, host generator, packing search and graph isomorphism test. Both implementations were developed within the same project. This cross-check is computational evidence, with external review still welcome.

To run the second calculation by itself, use a GCC or Clang toolchain with integer bit builtins.

```sh
c++ -std=c++17 -O3 forest.cpp -o forest
./forest witnesses.txt
```

To compare each of the 24 test families and every accepted graph, also run

```sh
c++ -std=c++17 -O3 probes.cpp -o probes
./probes witnesses.txt --hosts > accepted.txt 2> probes.log
./forest witnesses.txt probes.log accepted.txt
```

The first comparison reads the `Group` records of the log. The second matches the two graph lists up to isomorphism. Both checks are order-independent within their lists. A duplicate, deletion or change of tree type fails the appropriate comparison.

## Identifying the trees

Traverse a rooted, ordered tree in depth-first order. Record a one when descending an edge and zero when returning. Generate every such walk by choosing either to introduce a child or to return to the parent, respecting the bounds on the number of vertices and the current depth. Stop when every vertex has been introduced and the walk is back at the root.

Every free tree admits such a traversal. At generation time strip leaves in parallel until one vertex or two adjacent vertices remain. Root at the last vertex, or sort the two rooted halves at the last edge. Encode rooted trees with parenthesis words of their sorted branches. The center is preserved by isomorphisms, so the resulting keys distinguish exactly the free tree types. Store the key's index at the position given by the binary traversal word. Later any traversal, in any order and from any root, gives a direct lookup.

## Testing edge partitions

The search selects edges in increasing index order. Keep track of the components of the selected forest. An edge inside one component would create a cycle, so it can be skipped. After selecting $k-1$ edges, require exactly $k$ active vertices. These conditions give a connected tree. All edge sets of a requested size are accounted for by this recursion.

* From 12 edges take a tree of order seven. Try every pair of adjacent edges among the six remaining edges for the order-three path. Keep those choices whose four unused edges are connected on five vertices. Store every resulting pair of seven- and five-vertex types in a 33-bit set.
* From 20 edges take a tree of order nine. For each of its 47 possible types collect the union of the corresponding 33-bit sets.
* From 30 edges take a spanning tree. The first pass favors remainders admitting star removals of sizes 8, 6, 4 and 2. For any unresolved requests a second pass permits **all** spanning trees and all disjoint trees of order nine. It can skip a requested tree whose maximum degree exceeds the residual maximum. A word stays missing only if no partition realizes it.

The two smaller tables are memoized by a complete 55-bit adjacency triangle. Vertices are first relabelled using degree information to improve cache reuse. Equal keys imply isomorphism regardless of ties. The eleven witness graphs yield disjoint sets of rejected words of sizes $1,3,1,1,1,1,1,1,9,3,2$.

## Checking every host that passes five stars

As in the [first argument](ELEVEN.md), fix the star centers to $0,1,2,3,z$ where $z$ is 2, 3 or 4. Vertex zero sends an edge to every other vertex. Distribute the remaining 20 edges by keeping a budget for each other center. These budgets begin at $8,6,4$ and add two at $z$. If a center supplies two stars, any split into two subsets of the prescribed sizes works.

Every pair of remaining centers has three possibilities. The edge is absent, or one endpoint or the other spends one unit on it. Fill the rest of each budget using columns of incidences at noncenters. Only sorted columns are needed, because these vertices can be permuted and no two of them are adjacent. This gives 1,421 descriptions when we also retain the number of centers. Three repeated adjacency arrays disappear on forgetting that number, leaving 1,418 arrays to test.

In testing a group whose every word begins with an eleven-star, its center may be fixed at zero. Any two vertices adjacent to every other vertex can be exchanged by an automorphism. For each of the 630 surviving graphs, check whether it realizes at least one word in each group. A missed group rules out every candidate list at once. Every graph passing this screen then receives the full check against all 364,485 words. The resulting 90 graphs are pairwise nonisomorphic by a direct search through equal-degree vertex bijections.
