# How much freedom is there in the split?

Suppose we want to pack a list of trees of orders $2,3,\ldots,n$ into $K_n$. Before seeing the trees, we give each order a color $c_i$ and partition the edges of $K_n$ into hosts of those colors. A tree must use only its own color. Vertices can be shared. We can relabel all the hosts together.

**If the two largest orders have different colors, just two lists force the parity split.** One list consists of stars. In the second list, replace the two largest stars by paths. For these lists to work, the colors must alternate and the hosts must be the half-complete graph $H_n$ and its complement, up to relabeling.

Here $H_j$ has labels $0,\ldots,j-1$ with distinct labels adjacent when their sum is less than $j$. The complement on $j$ points is a copy of $H_{j-1}$ plus an isolated point, as one sees by reversing the labels.

This is a restriction on fixing the hosts **before** seeing the trees. [Changing the hosts in response to the input](../escape/README.md) remains an option. So does keeping both of the largest trees in one host.

## A classification for any number of colors

For $n\ge 2$, the following are equivalent.

1. The fixed split supports every list in which each tree is a star or a path.
2. It supports both the all-star list and the list in which just the largest order of each color is changed from a star to a path.
3. Up to relabeling, edge $\{v_j,v_i\}$ for $j<i$ has color $c_i$, and
   $$c_i\in\{c_{i-1},c_{i-2}\}\qquad (4\le i\le n).$$

Read the word starting at order two. There are at most two colors. They alternate until the first repeat, if any. From that repeat onwards, every order is the same color. In particular different colors at the top force alternation throughout.

There are exactly $n-1$ possibilities up to renaming. The first repeat can occur at any order from 3 to $n$, or never. With $q$ named colors and unused colors allowed, this gives $q+(n-2)q(q-1)$ words. At 19 the 682,076,806,159 set partitions of the eighteen orders reduce to 18 candidates. Only one separates 18 and 19.

### All stars determine the edge colors

There are exactly as many requested edges as available edges. The largest star uses every edge incident to its center $v_n$. No smaller tree can touch that center. Continue in the remaining complete graph until a single edge remains. Either orientation of that edge works. This proves the claimed form of the coloring.

In particular a group with orders $a_1<\cdots<a_s$ uses precisely the edges from each $v_{a_j}$ to every vertex of lower index. Its last star reaches every one of the first $a_s$ vertices. It has no incident vertex beyond them.

### One long path detects every gap in its own color

Fix one group and consider its largest path together with its smaller stars. Write $k$ for its largest order. Its path has to span the first $k$ vertices. We show that a successful placement reduces to the identical test at the previous occurrence of this color.

For $k\le 3$ the path is a star. For $k\ge 4$ there are three cases.

* **The color is absent at both preceding orders.** Then $v_{k-1}$ and $v_{k-2}$ each have just one neighbor in the group, namely $v_k$. The only path containing both of those forced leaves and their common neighbor has three vertices. This fails.
* **The preceding order has the same color.** The star of order $k-1$ needs $k-2$ edges at its center. The spanning path needs at least one more. Thus the center is universal in the group and is an endpoint of the path. Any two universal vertices can be exchanged while preserving this graph. Take the center to be $v_k$. Deleting it removes that star and shortens the path by one. We have the test at order $k-1$.
* **The preceding order has a different color and the one before it has this color.** Vertex $v_{k-1}$ has only the edge to $v_k$. Delete this forced endpoint and edge from the path. On the remaining $k-1$ vertices the path has order $k-1$ and the star of order $k-2$ is present. Use the preceding center argument, taking $v_k$ as the universal vertex. This gives the test at order $k-2$. When $k=4$, choose the endpoint of the order-two star that is also an endpoint of the remaining path.

The two successful reductions are reversible. Attach a new universal vertex to an endpoint of the shorter path and use its other edges for the displaced star. In the two-step case also append the pendant vertex. This proves an exact test even for one group in isolation.

Starting at the largest order of each color visits all its occurrences down to order two or three. Thus condition 2 forces condition 3. When the largest two colors differ, only the two largest paths and the all-star list are needed. Retain one path at a time, replacing the other color wholesale by its stars. This gives the two individual tests since the colors have disjoint edge sets. Indeed, if both tests pass at consecutive sizes $i,i-1$ with distinct colors and $i\ge4$, then $c_{i-2}=c_i$ and the test at $i-2$ passes. Induct downwards. This proves the opening assertion even if extra colors were allowed initially.

### Every allowed word really works for paths and stars

First pack the two parities independently in $H_n$ and $H_{n-1}$. In a current $H_j$, a star at 0 leaves $H_{j-2}$ and two isolated vertices after shifting labels. A path can use all the edges with sums $j-1$ and $j-2$. Follow the labels $j-1,0,j-2,1,\ldots$ alternately from the ends towards the middle. Again the remainder is $H_{j-2}$ and two isolated vertices. Stop at the last edge or the three-vertex star, as appropriate.

For a word with a repeat and two colors, let $b$ be the last order of the color that stops first. This color occurs exactly at the orders $b,b-2,\ldots$ down to two or three. In the parity packing, the edges of just those requests form a copy of $H_b$ after the larger requests of that parity have been peeled off. Give those edges the first color and **all** other edges the second. In the coloring forced by stars the same group also forms $H_b$ with isolated vertices, by the alternating-word labeling below. The two edge colorings are therefore isomorphic. Transport the whole packing by one permutation. The one-color case needs no transport.

For the alternating word the isomorphism to the stated hosts can also be read directly. Assign $v_n,v_{n-1},v_{n-2},\ldots$ the labels $0,n-1,1,n-2,\ldots$. At each step the next low label is universal among those remaining, then the next high label is isolated among those still remaining.

This proves condition 1. The implication from 1 to 2 is immediate.

## What this leaves open

The argument classifies hosts for paths and stars. Arbitrary trees impose more tests. For instance, at order 19 one could reserve $H_{17}$ for odd orders through 17. The other host would then be $H_{18}$ with one new universal vertex. It would have to accept the 19-tree and **all** the even requests together. The theorem gives no such guarantee.

For background see [Gyárfás and Lehel](https://users.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf) on path and star packing, [Fishburn](https://doi.org/10.1002/jgt.3190070309) on the half-complete graphs and [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) on strict peeling and its limitations for general trees. The point here is the converse question about a prescribed division of the edges. We make no priority claim.

## Check by placing edges

Run `python3 -IB check.py --through 9` here. The [direct search](check.py) generates each set partition once and takes the edge colors forced by stars. For each request it tries paths by walking unused same-color edges without repeating a vertex. For stars it tries every possible center and all subsets of the right size. It makes no assumption about which labels to remove. The reductions above are used only to predict the answers for comparison.

| Order | Partitions | Pass every single path test | Separate the largest two | Of those, pass the two-path list | Rejected single path lists |
|---:|---:|---:|---:|---:|---:|
| 4 | 5 | 3 | 3 | 1 | 2 |
| 5 | 15 | 4 | 10 | 1 | 16 |
| 6 | 52 | 5 | 37 | 1 | 102 |
| 7 | 203 | 6 | 151 | 1 | 603 |
| 8 | 877 | 7 | 674 | 1 | 3,539 |
| 9 | 4,140 | 8 | 3,263 | 1 | 21,179 |

The test also changes the largest order in every color simultaneously, and tries all path and star combinations for every surviving partition. The last column counts individual failed requests across all partitions. The program checks a missing edge and the word `AABA` on orders two through five. That word passes the size-five path test alone and fails at size four.
