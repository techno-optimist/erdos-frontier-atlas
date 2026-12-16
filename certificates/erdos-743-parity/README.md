# Tree packing through order 18

**Finite computational result.** Every choice of unlabelled trees $T_2,\ldots,T_{18}$ with $|V(T_j)|=j$ decomposes $K_{18}$ into edge-disjoint copies of those trees. This covers **21,753,456,639,622,238,472,421,409,729,590,190,400** shape sequences. A one-vertex tree can be placed anywhere. The general [Erdős problem 743](https://www.erdosproblems.com/743) remains open.

This is an AI-assisted computational proof for independent review. We give the reduction, a compact list of graphs, a program that constructs explicit injections, and a separate checker that proves coverage directly from the injections. No formalization or priority claim is intended.

[Build an example on 18 points](../../experiments/codex-tree-lab-20261216/packing/eighteen.html). Download this self-contained page and open it in a recent browser. Select a tree at each size and inspect the owner of each of the 153 edges. The page verifies the chosen packing. The replay below covers all choices.

## Check it

From this directory with Python 3.9+ and a C++17 compiler (`c++`, GCC or Clang) run

```sh
python3 -IB verify.py --through-18
```

Allow tens of minutes and about 2 GB of free working memory. Use a repository checkout. The [order-18 code and input lists](../../experiments/codex-tree-lab-20261216/packing/complete.md) are in the research directory. All three stages build in temporary directories and stream their witnesses between processes.

| Stage | What it establishes | Recorded evidence |
|---|---|---|
| [Order 16](verify.py) | Both halves through 16 | [First receipt](receipt.json) |
| [Odd extension](verify_odd.py) | All odd orders through 17 | [Second receipt](odd17.json) |
| [Even extension](../../experiments/codex-tree-lab-20261216/packing/finale.py) | All even orders through 18 | [Third receipt](even18.json) |

Running `verify.py` without arguments stops after the first stage. Use `--through-17` for the first two. Those two already prove all **175,619,467,974,700,593,963,052,384,651,200** choices at order 17. The fast claim checks run those stages and the order-18 controls. The full order-18 contract uses the slow replay profile.

To inspect the first two proofs, these pipelines work in Bash.

```sh
set -o pipefail
c++ -O3 -std=c++17 replay.cpp -o /tmp/parity-replay
/tmp/parity-replay 16 hosts15.txt extra16.txt --emit | python3 -IB stream.py 16
c++ -O3 -std=c++17 pair.cpp -o /tmp/parity-pair
/tmp/parity-pair hosts15.txt extra17.txt rectangles.txt splits.txt | python3 -IB odd.py 17
```

The order-16 proof checks 4,452,316 injections among 32,949 blocks. The odd extension checks 2,264,947 lower injections among 22,841 blocks. It then checks 792,320 first and 5,418,202 second placements over 22,747 rectangles, plus 3,269 direct splits. Each checker reads the witness stream independently of the input graph lists. Both scripts run negative controls. See the [stream specification](FORMAT.md) and [grouped proof](PAIRS.md).

## Divide the edges once

Number the vertices from zero. In $H_k$ use all distinct pairs with sum less than $k$. This graph has $\lfloor k^2/4\rfloor$ edges. Removing its universal vertex zero and the resulting isolate $k-1$ leaves $H_{k-2}$ after shifting the surviving labels down by one. The difference in edge counts is $k-1$.

The computations prove that **each** of the following tasks is possible for arbitrary choices of the indicated shapes.

| Host | Orders of trees | Edges |
|---|---|---:|
| $H_{18}$ | 18, 16, 14, 12, 10, 8, 6, 4, 2 | 81 |
| $H_{17}$ | 17, 15, 13, 11, 9, 7, 5, 3 | 72 |

Use the identity map on the first host and $i\mapsto 17-i$ on the second. The mapped pairs in the second have sum at least 18 and exhaust the complement. This proves the result on all 153 edges.

It also proves every smaller order. To deduce universality of $H_{k-2}$, request the largest star in $H_k$ together with any desired smaller shapes. For $k\ge3$ that star has to use vertex zero as its center. All smaller trees of positive size in edges must therefore use the indicated copy of $H_{k-2}$. Iterate and combine consecutive halves.

## How a short computation covers many sequences

Think of a graph as the edges still available. To remove a tree with $k$ vertices, choose an injection of a smaller graph into the available one. Its edges are reserved. The leftover $k-1$ edges have to be a tree of the requested shape. An injection can be used again for every request for which those reserved edges suffice.

At one order a decision may depend on the next few shapes. Suppose a particular largest tree can leave either of two hosts. The first can handle a path next but fails on a star. The second can handle the star. Neither host has to work for every remaining sequence. Keep both and check that **their union of possible continuations** covers every request. The proof uses precisely this rule throughout. Every accepted sequence admits one coherent chain of injections. Composing them places its trees in the original labels.

[`hosts15.txt`](hosts15.txt) supplies the base graphs. Each row consists of a level, `U` or `P`, and decimal adjacency masks in vertex order. A `U` row requests verification of all continuations. A `P` row may supply only some. These are instructions to the builder, never assumptions of the checker. In the base proof, among the 220 supplied graphs at level 13 only 28 are needed as individually complete in the generated proof. Incompleteness of a recorded set of moves need not mean that its graph is incapable of further packings.

[`extra16.txt`](extra16.txt) extends the even levels. The colon separates the graph from a list of possible children two levels below. Their indices count from zero within a level, with the base graphs first. The builder may restrict its search to those children. For the first two requests at orders 16 and 14, it prunes redundant choices when a child has a verified continuation for every remaining request. It keeps alternatives where needed. All the surviving moves must still pass the independent check.

The odd extension groups pairs of odd trees. There are $48{,}629$ choices at order 17 and $7{,}741$ at order 15. An intermediate graph witnesses a whole rectangle of pairs by composing two sets of injections. For some pairs the smaller tree is removed first. Of 376,437,089 pairs, only 3,077 remain outside these rectangles. Their direct splits permit a real choice of continuation at order 13. See [how this works](PAIRS.md) and the [search notebook](../../experiments/codex-tree-lab-20261216/packing/discovery.md).

### The even extension

At orders 18 and 16 there are **2,393,110,440 pairs**. Most can again be placed using rectangles. For 324 pairs the proof supplies 1,023,516 separate witnesses, one for each pair and choice of the tree of order 14. These witnesses can change the placement of both larger trees. A [star construction](../../experiments/codex-tree-lab-20261216/packing/leaves18.md) handles the whole column where the order-16 request is the star.

Two readers independently check the actual images, identify the resulting trees and compute pair coverage. One uses centers and leaf extension, the other uses centroids and a multiset ranking. They share the supplied witnesses, the separate star proof and the verified lower graphs. See [The last 110 pairs](../../experiments/codex-tree-lab-20261216/packing/complete.md) for the argument, record format and negative controls.

### Inspecting individual packings

For the [interactive example](../../experiments/codex-tree-lab-20261216/packing/fifteen.html), replay just the base with `/tmp/parity-replay 15 hosts15.txt --emit | python3 -IB stream.py 15`. This checks all 186,926,208,111,617,864,072,040 choices at order fifteen.

The builder [enumerates trees by adjoining a leaf](trees.hpp), identifies them using balanced parentheses rooted at a center, and [searches for injections](replay.cpp). It uses both directions of search. For the top levels it embeds a proposed smaller graph and reads off a tree. For small remaining problems it places trees and records the successful residual graphs. Omitting a successful placement during this search can only make the separate check harder to pass.

For the base proof, the Python [checker](stream.py) reads every graph and every injection, subtracts the actual edges, recognizes the remaining tree and generates its own complete inventory by splitting at **centroids**. It verifies both roots over the entire language of requests. No table of tree counts is taken on faith. The printed counts also agree with [OEIS A000055](https://oeis.org/A000055).

## Context

The parity strategy goes back to [Fishburn](https://doi.org/10.1002/jgt.3190070309). [Guichard and Massman](https://combinatorialpress.com/jcmcc-articles/volume-008/a-note-on-packing-complete-graphs-with-trees/) reported verification through 11, and [Kwaczyński](https://github.com/pawelkwaczynski/erdos743) gives a computation through 12. [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) reports Lean verification through 14 and partial coverage for order 15. His use of adaptive residuals inspired this computation. Our replay uses no external proof objects. The [earlier Atlas order-ten certificate](../erdos-743/README.md) is a replication. Its historical priority statement is superseded by the 1990 reference above.

The [research notebook](../../experiments/codex-tree-lab-20261216/README.md) includes failed reductions, related structural questions and details of the search.
