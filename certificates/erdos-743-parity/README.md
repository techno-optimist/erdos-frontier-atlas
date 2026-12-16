# Tree packing through order 15

**Finite computational result.** Every choice of unlabelled trees $T_2,\ldots,T_{15}$ with $|V(T_j)|=j$ decomposes $K_{15}$ into edge-disjoint copies of those trees. This covers **186,926,208,111,617,864,072,040** shape sequences. A one-vertex tree can be placed anywhere. The general [Erdős problem 743](https://www.erdosproblems.com/743) remains open.

This is an AI-assisted computational proof for independent review. We give the reduction, a compact list of graphs, a program that constructs explicit injections, and a separate checker that proves coverage directly from the injections. No formalization or priority claim is intended.

## Check it

From this directory with Python 3.9+ and a C++17 compiler (`c++`, GCC or Clang) run

```sh
python3 -IB verify.py
```

A local run took under a minute. The program uses a temporary build directory and streams the proof between processes. The [receipt](receipt.json) pins the graph list, inventory, and replay counts. For an inspection of just the underlying proof, the following pipeline works in Bash.

```sh
set -o pipefail
c++ -O3 -std=c++17 replay.cpp -o /tmp/parity-replay
/tmp/parity-replay 15 hosts15.txt --emit | python3 -IB stream.py 15
```

The last program accepts only after checking **862,644 injections** among **20,539 blocks**. It does not read the graph list or rely on a success message from C++. To inspect the independent negative controls separately run `python3 -IB controls.py`. See the [stream specification and checker argument](FORMAT.md).

## Divide the edges once

Number the vertices from zero. In $H_k$ use all distinct pairs with sum less than $k$. This graph has $\lfloor k^2/4\rfloor$ edges. Removing its universal vertex zero and the resulting isolate $k-1$ leaves $H_{k-2}$ after shifting the surviving labels down by one. The difference in edge counts is $k-1$.

The two computations prove that **each** of the following tasks is possible for arbitrary choices of the indicated shapes.

| Host | Orders of trees | Edges |
|---|---|---:|
| $H_{15}$ | 15, 13, 11, 9, 7, 5, 3 | 56 |
| $H_{14}$ | 14, 12, 10, 8, 6, 4, 2 | 49 |

Use the identity map on the first host and $i\mapsto 14-i$ on the second. The mapped pairs in the second have sum at least 15 and exhaust the complement. This proves the result on all 105 edges.

It also proves every smaller order. To deduce universality of $H_{k-2}$, request the largest star in $H_k$ together with any desired smaller shapes. For $k\ge3$ that star has to use vertex zero as its center. All smaller trees of positive size in edges must therefore use the indicated copy of $H_{k-2}$. Iterate and combine consecutive halves.

## How a short computation covers many sequences

Think of a graph as the edges still available. To remove a tree with $k$ vertices, choose an injection of a smaller graph into the available one. Its edges are reserved. The leftover $k-1$ edges have to be a tree of the requested shape. An injection can be used again for every request for which those reserved edges suffice.

At one order a decision may depend on the next few shapes. Suppose a particular largest tree can leave either of two hosts. The first can handle a path next but fails on a star. The second can handle the star. Neither host has to work for every remaining sequence. Keep both and check that **their union of possible continuations** covers every request. The proof uses precisely this rule throughout. Every accepted sequence admits one coherent chain of injections. Composing them places its trees in the original labels.

[`hosts15.txt`](hosts15.txt) is the compressed certificate. Each row consists of a level, `U` or `P`, and decimal adjacency masks in vertex order. A `U` row requests verification of all continuations. A `P` row may supply only some. These are instructions to the builder, never assumptions of the checker. Among the 220 supplied graphs at level 13 only 28 are needed as individually complete in the generated proof. At level 12 the analogous count is 29 out of 93. Incompleteness of a recorded set of moves need not mean that its graph is incapable of further packings.

The builder [enumerates trees by adjoining a leaf](trees.hpp), identifies them using balanced parentheses rooted at a center, and [searches for injections](replay.cpp). It uses both directions of search. For the top levels it embeds a proposed smaller graph and reads off a tree. For small remaining problems it places trees and records the successful residual graphs. Omitting a successful placement during this search can only make the separate check harder to pass.

The Python [checker](stream.py) reads every graph and every injection, subtracts the actual edges, recognizes the remaining tree and generates its own complete inventory by splitting at **centroids**. It verifies both roots over the entire language of requests. No table of tree counts is taken on faith. The printed counts also agree with [OEIS A000055](https://oeis.org/A000055).

## Context

The parity strategy goes back to [Fishburn](https://doi.org/10.1002/jgt.3190070309). [Guichard and Massman](https://combinatorialpress.com/jcmcc-articles/volume-008/a-note-on-packing-complete-graphs-with-trees/) reported verification through 11, and [Kwaczyński](https://github.com/pawelkwaczynski/erdos743) gives a computation through 12. [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) reports Lean verification through 14 and partial coverage for order 15. His use of adaptive residuals inspired this computation. Our replay uses no external proof objects. The [earlier Atlas order-ten certificate](../erdos-743/README.md) is a replication. Its historical priority statement is superseded by the 1990 reference above.

The [research notebook](../../experiments/codex-tree-lab-20261216/README.md) includes failed reductions, related structural questions and details of the search.
