# Two trees with few leaves

**Every pair of trees of orders 19 and 17 with at most five leaves each packs into $K_{19}$ with every choice of the remaining trees.** This is a finite computational result for review. Counts are of unlabelled shapes.

[Combining the proofs](../union.md) allows each tree to have at most five leaves **or** maximum degree at most three, independently. That gives 140,771,040 pairs under the stated replay assumptions, using a [supplementary search](../../hinge/MIXED55.md).

| Leaves allowed on each tree | Trees on 19 | Trees on 17 | Pairs | Product instructions |
|---|---:|---:|---:|---:|
| At most four | 461 | 286 | 131,846 | [1,259](four.txt) |
| At most five | 3,712 | 1,782 | 6,614,784 | [10,299](five.txt) |

In a tree with $L$ leaves, the sum of $d(v)-2$ over vertices of degree at least three is $L-2$. At five leaves, the branching degrees can be 5, or 4 and 3, or three 3s. At four leaves a tree either has one vertex of degree four or two of degree three, with all other nonleaves of degree two. There is no restriction on the lengths of the paths between these vertices and the leaves. The result also includes paths and all three-leaf trees. For comparison, [Uyar's order-15 result](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) includes the case of at most three leaves each on the 15- and 13-trees. The calculations here use the [Atlas parity certificate](../../../../certificates/erdos-743-parity/README.md) as a prerequisite.

For a different restriction, [maximum degree three](subcubic.md) allows many more leaves. It gives 121,566,908 pairs with all smaller requests arbitrary. The two families overlap.

[Two spiders](spiders.md) allows a single branching vertex per tree and no limit on its degree. There are 83,848 pairs. The check uses 2,369 instructions plus individual and adaptive placements.

## Why the list is short

An instruction places just one tree. Its unused edges form a middle graph. Any embedding of the middle graph back into the starting graph that leaves a valid tree is another possible first choice. Inside the middle graph we can also look for many possible second trees. A successful second removal leaves one of the [505 graphs](../../destinations/BANK.md) that accommodate all smaller odd trees. Every first choice works with **every** second choice for the same middle graph. The [product calculation](../README.md) describes the encoding. A copy of the order-17 half graph is a shortcut for every column.

We restrict both axes before taking the union. The even trees still have the other half of the complete graph. No high-degree columns are assumed and no claim about the other rows is needed.

For four leaves we tried the first 1,000 instructions of the large search. Of these, 218 contributed. They left 23,384 missing pairs. We then sampled a missing partner per active row, alternating which order came first. We tried to place the two trees jointly, increasing the search budget as progress slowed. For each success both candidate middle graphs went back into the product test. The final file needs 4,384 outer and 31,317 inner injections. The two readers agree on every total.

The five-leaf calculation starts with all 1,259 instructions from the four-leaf file, then repeats the sampling procedure in the larger rectangle. The first 1,000 instructions alone leave 327,128 pairs to cover. The first two rounds of joint search, at 3,400 nodes per trial, bring the gap count down to 49,577. At 10,000 retained instructions there are still 407 gaps. The last two are filled in separate rounds allowing up to 1,800,000 nodes. Both readers check **82,927 outer and 653,841 inner injections** and agree on all 6,614,784 pairs. The longer file includes its shorter prefix, so run it on its own.

## A separate check on the size of the rectangle

The [first reader](generate.cpp) filters the full tree catalogues by counting degree-one vertices. The [second](verify.cpp) never receives a catalogue index. It subtracts each injection, identifies the tree by a [different ranking method](../rank.hpp), checks its leaves, and assigns each distinct rank a number in order of appearance. It keeps a fixed rectangular array with the dimensions computed below. Its proof can pass only if the entire rectangle is marked.

Here is a count that does not use either tree generator. Let $A(x,y)$ count planted trees by vertices and leaves. A planted root has an extra parent outside the counted tree. The root is a leaf exactly when it has no children. A single vertex therefore contributes $xy$. All larger planted trees are obtained by putting a nonempty multiset of planted trees below a new root. If $a$ different child shapes have the same size and leaf count, selecting $m$ of them with repetition has $\binom{a+m-1}{m}$ possibilities. [The counter](check.py) adds each size in order.

For $n\ge2$ the polynomial for **vertex-rooted** trees is the coefficient of $x^n$ in $A+x(y-1)A$. Indeed the root now counts as a leaf when it has just one child. The formula for **unrooted** trees is

$$
[x^n]\left(A+x(y-1)A-\frac{A^2-A(x^2,y^2)}2\right).
$$

To see the correction, the directed-edge-rooted trees correspond to ordered pairs of planted trees. The undirected-edge-rooted ones correspond to unordered pairs. The difference is the number of unordered pairs of *distinct* types. For each free tree, distinguish either a vertex or an undirected edge. Its center, a vertex or an edge, gives one canonical choice. Every other choice corresponds to a directed edge. From a chosen vertex point toward the center, using the central edge itself for either endpoint of a central edge. From a chosen noncentral edge point away from the center. The correspondence respects isomorphism. Subtracting the directed-edge count therefore leaves one copy per free tree.

## Replay

Use Python 3.9 or later, LZMA and a C++17 compiler. Run here.

~~~sh
python3 -IB check.py --threads 2 --five
python3 -IB check.py --threads 2
~~~

Each command verifies the destination list and its lower proof. If those have already been checked, use `--products-only`. The earlier parity result remains an input. The driver checks that a damaged seed, a repeated image, truncation, trailing data and an incomplete product list all fail. The two reader processes exchange placements through a pipe. No binary proof file is needed.
