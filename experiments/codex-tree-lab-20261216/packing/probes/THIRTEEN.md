# The first failure of the recursive test

At minimum width up through 11 vertices there is a [short recursive test](HUBS.md) for whether a graph packs every odd-order family. Require a fully adjacent vertex, a universal smaller host after deleting that vertex, and a packing of all once-subdivided stars. The test **fails at 13 vertices**.

The example also separates two restricted questions. It accepts every mixture of ordinary and once-subdivided stars online, yet fails when a single once-subdivided star is changed to the subdivision of a double star. The failure has a short proof by hand. The claim that the smaller host packs *all* families uses computation.

## The graph

On labels $0,\ldots,12$ use exactly the edges in the following rows. Each row lists all neighbors larger than its label. The seven labels 6 through 12 are independent.

```text
0   1 2 3 4 5 6 7 8 9 10 11 12
1     2   4 5 6 7 8 9 10 11 12
2       3   5 6 7 8   10 11 12
3         4 5 6 7 8 9
4           5 6 7 8
5             6 7
```

The row sizes are $12,10,8,6,4,2$. Deleting vertex 0 leaves one of the 2,677 universal twelve-vertex hosts in the [census](WIDE.md). There is a separate short replay of this assertion below.

Use $D_t$ for the once-subdivided star with $t$ arms. Here is one packing of all six $D_t$. In each row connect the hub through centers $0,\ldots,t-1$ to the listed leaves in order.

| $t$ | Hub | Leaves |
|---:|---:|---|
| 6 | 6 | 10, 11, 12, 9, 8, 7 |
| 5 | 5 | 9, 10, 11, 8, 7 |
| 4 | 7 | 11, 9, 10, 4 |
| 3 | 8 | 4, 12, 3 |
| 2 | 2 | 3, 4 |
| 1 | 1 | 12 |

By the [triangular array argument](HUBS.md), this also supplies the online strategy for every mixture of the two star types.

## The impossible request

Let $B$ be the six-vertex tree with two adjacent vertices of degree three, each supporting two leaves. Subdivide every edge once to obtain $S(B)$ of order eleven. Even the first four requests

$$
 D_6,\quad S(B),\quad D_4,\quad D_3
$$

cannot be packed together. Complete the list with any trees of orders five and three.

All four requests are subdivisions. By the [unique-cover argument](README.md), at stage $t$ the centers $0,\ldots,t-1$ must be the subdivision vertices. Each takes two edges to the exterior. Suppress it to represent those edges by a single pair of exterior labels. The center with largest index spends both its exterior edges, so it joins the exterior for the next stage. All edges among centers remain.

The first hub is 6 or 7. Interchange them to choose 6. Centers 5, 4 and 3 must then use leaves 7, 8 and 9 in that order. Labels 10, 11 and 12 are interchangeable. Thus we may assume the first move in the table.

Before the second move, the following facts follow directly from the rows.

* The available exterior neighbors are $\{5,7\}$ for center 4 and $\{5,7,8\}$ for center 3.
* Among centers 0, 1 and 2 the common exterior neighbors are precisely $\{5,7,8\}$. Neither 4 nor 3 can later enlarge this intersection, because the graph lacks edges $24$ and $13$.

The subsequent hubs for $D_4$ and $D_3$ must therefore be two different members $y,z$ of $\{5,7,8\}$. Name the remaining member $x$. In the projected copy of $B$, the pairs at 0, 1 and 2 must avoid both $y,z$. The pair at 3 must avoid $y$, hence is $\{x,z\}$. The pair at 4 is $\{5,7\}$.

There is no possible role for 8.

* If $y=8$, the pairs at 3 and 4 coincide, impossible in a tree.
* If $x=8$, the pairs at 3 and 4 are $\{x,z\},\{y,z\}$. Thus $z$ has degree two, absent from $B$.
* If $z=8$, both $y$ and $z$ are leaves on $x$. All three other pairs in $B$ must touch its other degree-three vertex. Yet the only common available neighbor of centers 0, 1 and 2 after excluding $y,z$ is $x$ itself.

This proves the obstruction. The graph is a particular host for the odd orders, and the complete graph remains a different packing problem.

## Replay

```sh
python3 -IB exception.py
c++ -std=c++17 -O3 child.cpp -o child
./child
```

[exception.py](exception.py) checks the six positive rows, reconstructs the child masks, and directly enumerates the projected pairs for the four negative requests. The surviving counts after successive requests are **12, 1,152, 7,392, 0**.

[child.cpp](child.cpp) checks all 364,485 families on the child itself. For each largest tree, it unions the suffixes covered by every available placement of the two largest trees, stopping when complete. The [twelve-edge search](ELEVEN.md) handles the remaining three orders. This check uses no input bank or precomputed membership result. It took about eighteen seconds on one core.
