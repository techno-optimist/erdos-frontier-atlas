# Eleven tests for 364,485 tree families

Take a simple graph with 11 vertices and 30 edges. Can its edges be partitioned into any prescribed five trees of orders 11, 9, 7, 5 and 3? Call such a graph **universal**. The trees may share vertices.

**Finite computational theorem.** There are precisely 90 universal graphs up to isomorphism. Eleven fixed tree families suffice to recognize them. No smaller list works. There are exactly **162** minimum lists up to reordering, and seven of the eleven tests are compulsory.

Here a test asks whether a *single specified family* packs. The acceptance rule is that every test must pass. The lower bound concerns the number of such queries. It does not price arbitrary graph algorithms. It even applies to adaptive yes-or-no queries if the only information about the graph comes from these answers. Follow the all-yes branch of a deterministic correct decision tree.

The half-complete graph studied by [Fishburn](https://doi.org/10.1002/jgt.3190070309) is one particular host. [Uyar's certificate approach](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) to [Erdős problem 743](https://www.erdosproblems.com/743) allows a choice of placement to depend on a later tree. The present question concerns what it takes to test an arbitrary host. These finite calculations make no claim about the general conjecture or priority.

## The eleven families

A digit in position $i$, counting positions from one, names the parent of vertex $i$. Start with vertex 0. For example, `0010` has edges $01,02,13,04$. A star has all digits zero. Every row also includes the unique tree of order three.

| Test | 11 | 9 | 7 | 5 | Failures of the corresponding witness |
|---:|---|---|---|---|---:|
| 1 | `0000000000` | `00000000` | `000000` | `0000` | 1 |
| 2 | `0000012345` | `00001234` | `000123` | `0000` | 3 |
| 3 | `0000000000` | `00000000` | `010202` | `0000` | 1 |
| 4 | `0000000000` | `01020002` | `000000` | `0000` | 1 |
| 5 | `0000000000` | `00000000` | `001234` | `0010` | 1 |
| 6 | `0000000000` | `00000000` | `001234` | `0012` | 1 |
| 7 | `0000000000` | `00121002` | `000000` | `0000` | 1 |
| 8 | `0000000000` | `01230404` | `000000` | `0010` | 1 |
| 9 | `0000000000` | `00001234` | `010202` | `0000` | 9 |
| 10 | `0000000000` | `00001234` | `000000` | `0010` | 3 |
| 11 | `0000000000` | `01203430` | `000000` | `0000` | 2 |

In this list, only test 2 changes the largest star. It subdivides every edge of each of the three largest stars of orders 6, 5 and 4 once. In fact if a vertex meets every other vertex and deleting it leaves a universal host for orders 9, 7, 5 and 3, then test 2 alone settles the question. The ten other tests pass by using that vertex for the largest star.

## Every minimum list

Seven tests are compulsory. They are rows 1 and 3 through 8. For each of the four remaining rows, make one independent choice from its group below. The choices include the displayed versions.

* **Row 2.** Keep the first three trees as displayed. Use any of the three trees on five vertices.
* **Row 9.** Keep the trees of orders 7 and 5 as displayed. Among the two largest trees, make one a star and the other the result of subdividing every edge of a tree once. There are six choices from trees on six vertices if the subdivision has order 11 and three from trees on five vertices if it has order 9.
* **Row 10.** Keep the five-vertex tree as displayed. Of the three largest trees, make two stars. For the other use the once-subdivided star of that order from row 2.
* **Row 11.** Keep every tree except the order-nine one fixed. Use either `01203430` or `01230404` at order nine.

This gives exactly $3\cdot(6+3)\cdot3\cdot2=162$ minimum lists, treating the order of the tests as immaterial. Exactly 24 of the 364,485 families occur anywhere in them. Every sufficient list, however large, contains one of these 162 lists. There are no larger inclusion-minimal lists.

## Why fewer cannot work

The row numbers in [witnesses.txt](witnesses.txt) correspond to the tests above. Each row gives the eleven adjacency masks in vertex order, followed by two zero padding masks. Bit $u$ in mask $v$ records the edge $uv$.

For each witness $G_i$ compute the set $B_i$ of **all** tree families it fails. There are $235\cdot47\cdot11\cdot3=364{,}485$ families up to isomorphism. The calculation verifies that test $i$ belongs to $B_i$, and the eleven sets are pairwise disjoint. Their cardinalities appear in the last column. The computed sets coincide exactly with the groups above. Seven hosts each pass every possible test except one. The first witness, for instance, packs all 364,484 families other than five stars.

Consequently each query can distinguish at most one of these hosts from a universal graph. All eleven must be distinguished. Checking only that the displayed tests are individually indispensable would be insufficient, since an unlisted family might conceivably distinguish several witnesses. Any sufficient list must meet all eleven groups. One of size eleven must select exactly one test from each.

## Why eleven suffice

Any graph passing test 1 has a representation as five stars with 10, 8, 6, 4 and 2 edges. The first center consumes all incident edges. The other four centers have capacity at most nine. Thus the first four centers are distinct and the last can coincide only with the third or fourth. Relabel the first four as $0,1,2,3$ and choose the last from $2,3,4$.

For each choice the program tries every required subset of unused incident edges at each center. It obtains 386,701 placements. Vertices outside the centers have no edges to one another, so recording center adjacencies and sorting the remaining neighborhoods reduces this to 1,421 descriptions without loss. Distinct descriptions might at this point describe isomorphic graphs.

For each description, ask whether it passes **at least one** test in each group. This is equivalent to passing at least one of the 162 candidate lists. Exactly 90 descriptions survive. The exhaustive check below finds no failing family on any survivor. The [forced star deletion rule](README.md) then provides canonical signatures, all 90 distinct. Thus every one of the 162 lists works, and the host count is exact. The groups give a complete criterion for any fixed list to suffice. It must meet every group, and this condition is enough.

## How the full check works

The tree catalogue and placement search are described in the [host notes](README.md). The main calculation is in [probes.cpp](probes.cpp) and [support.hpp](support.hpp).

1. A graph with twelve remaining edges receives a 33-bit mask. Bit $3i+j$ means that tree $i$ of order seven, tree $j$ of order five and the three-vertex path pack. Exact search tries both embeddings and checks that the last two edges meet. The degree screen is necessary since the maximum host degree must be between the largest individual maximum degree and their sum.
2. For each placement of the order-nine tree, take the union of the corresponding masks. This retains every possible choice of later trees independently. A row of 47 masks describes a twenty-edge graph.
3. For each order-eleven shape, take the union over its placements. To save time, first use just those residuals that admit the compact nine-level key. Then search **all placements of both largest trees** for each remaining uncovered choice. The order-nine star may be placed first in this second pass. No placement has to work for all later choices.

The twelve-edge cache stores a complete adjacency triangle of the nonisolated vertices in a heuristic order. Its highest nonzero row determines the number of active vertices, because the last active vertex has a neighbor. Two equal keys therefore represent isomorphic graphs. Color ties can cost cache hits without merging different graphs. The twenty-edge cache uses all six possible edges between the four forced centers and the sorted list of nine outside incidence columns, including isolated padding. It is used only when those centers can be peeled. Removing the four centers accounts for all $8+6+4+2$ edges.

## Replay

A [second implementation](FOREST.md) enumerates edge subsets and compares every universal graph and all 24 relevant families.

From this folder, with a C++17 compiler supporting GCC or Clang integer bit builtins, run

```sh
c++ -std=c++17 -O3 probes.cpp -o probes
./probes
```

The program checks all eleven witnesses, verifies each failure set against the predicted groups, prints the 24 test families and reconstructs the upper bound. The original run took about eight seconds on one core. To write the 90 accepted adjacency rows, use `./probes witnesses.txt --hosts > accepted.txt`. To exercise the rejection path, give it a file with two witness rows swapped or a mask with a self-loop. This is a computational proof for the stated finite problem, open for independent review.
