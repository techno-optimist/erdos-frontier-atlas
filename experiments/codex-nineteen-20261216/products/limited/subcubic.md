# Maximum degree three

**For every 19-tree and 17-tree of maximum degree at most three, every sequence of remaining requests packs with them in the complete graph on 19 vertices.** This is a finite calculation for independent review. The restriction applies only at orders 19 and 17. In particular, the 18-tree is arbitrary.

[Run the checker](subcubic.py) here with Python 3.9 or later, a C++17 compiler and the [parity prerequisite](../../../../certificates/erdos-743-parity/README.md) in place. This calculation is independent of the large product count at order 19. It uses the [same 505 destinations](../../destinations/BANK.md). To assume their lower-order verification add `--products-only`. The separate continuation proof for the last fifteen pairs always runs.

~~~sh
python3 -IB subcubic.py --threads 4
~~~

## How many pairs?

Root a tree at a vertex with an extra parent outside the tree. Its children are an unordered multiset of at most two such planted trees. For an ordinary vertex root allow three children. The checker builds the multiset counts in increasing order of component size. Choosing $r$ components with repetition among $c$ kinds costs $\binom{c+r-1}{r}$. A single vertex contributes the empty multiset.

Let $P_i$ be the planted count and $V_n$ the vertex-rooted count. Join two planted trees at their roots to count directed-edge roots $D_n=\sum_{i=1}^{n-1}P_iP_{n-i}$. Self-reversing directed edges have two equal halves. There are $S_n=P_{n/2}$ for even $n$ and none for odd $n$. By [tree dissymmetry](README.md#a-separate-check-on-the-size-of-the-rectangle) the free count is

$$
V_n+\frac{D_n+S_n}{2}-D_n=V_n-\frac{D_n-S_n}{2}.
$$

This gives 23,846 shapes at order 19 and 5,098 at order 17. The product readers recover those same two dimensions using the individual shapes. The number of ordered pairs is **121,566,908**.

## How the remaining sixteen pairs fit

1. The [instructions](subcubic.xz.txt) contain 49,754 parent words. They supply 49,745 useful products, with 832,082 outer and 6,659,328 inner injections. The two readers cover 121,566,892 pairs and agree on the identities of the remaining sixteen after translating between their tree numberings. At this point 23,842 rows and 5,084 columns are complete.
2. For one more pair, [the individual list](../singles.txt) supplies both placements directly. The [reader](../singles.py) reconstructs the shapes and checks the remainder against the destination list. It credits only pairs still missing.
3. The [final fifteen](../../hinge/SUBCUBIC.md) use 759 upper placements. A fixed placement of the upper pair need not handle every smaller request. For each choice of the smaller trees, the continuation check must find at least one placement that does. This last step checks 35,191 blocks and 6,854,541 injections. The remaining set is empty.

The two product readers share the bank and earlier packing theorems. The adaptive step uses a separate continuation reader, without a second implementation here.

## Search record

The first list started with [four-leaf instructions](four.txt), then alternated between missing rows and columns, choosing one partner at random for each. Each successful joint placement offered two middle graphs. A graph survived only if it added a pair. Thirty rounds with budgets from 3,400 to 1,800,000 search nodes retained 49,736 words. This left 25 pairs. For nine of them a further joint search, first with 4,200,000 nodes and then 17,000,000 for two that needed another try, added eighteen candidate words. The replay retained nine of these products. None of the search limits is a proof that a placement is impossible.
