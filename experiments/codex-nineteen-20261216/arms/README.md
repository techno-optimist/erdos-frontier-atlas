# Two branches on a star

**Result at order 19, for review.** Take one tree at each size through 19. In the tree of order 17, start with a star, mark two leaves $v,u$ and attach $a$ new leaves to $v$ and $b$ to $u$. Use a starting star of order $17-a-b$. All four rows below admit a packing into $K_{19}$ with every other tree unrestricted.

| $a$ | $b$ | Final degree at the original center $x$ | Other nonleaf degrees |
|---:|---:|---:|---|
| 2 | 1 | 13 | 3, 2 |
| 2 | 2 | 12 | 3, 3 |
| 4 | 1 | 11 | 5, 2 |
| 4 | 2 | 10 | 5, 3 |

The first row was in [the twelve high-degree cases](../../codex-tree-lab-20261216/packing/branches19.md). The other three have lower maximum degree. All four have diameter four, so they are outside the [double stars](../double.md).

The trick is to agree on **which donor gets a spoke** before switching the two centers. That lets us grow a second branch while building the first.

## Starting point

Use either [restoration of the star](../../codex-tree-lab-20261216/packing/leaves19.md). Its center is $x$, its leaf set $A$ has size 16, and the two labels outside it are $w,y$ with $y=18$. Every other tree with an edge is a **donor**. Color each edge outside the star by its donor, writing $c(e)$ for this color. Call the donors of orders 2 through 16 ordinary. None contains $x$. Among them only even orders can contain $y$.

For $v$ in $A$, form the [groups of donor colors](../double.md#which-labels-can-move-together) by joining $c(vz)$ to $c(xz)$ for $z=w,y$. Give each group weight equal to its number of edges from $v$ to other members of $A$. Keep the groups of weight zero for the next step. Write $L(v)$ for the number of positive groups and $p(v)$ for the number of donors containing $v$. We use three facts from the [counting argument](../double.md#why-a-good-second-center-exists).

* The weights sum to 15, and $L(v)\ge p(v)-2$.
* The sum of $p(v)$ over $A$ is at least 143.
* Some $v$ has $L(v)\ge8$. Use such a $v$ first.

## Borrow one or two edges

Look for a label $u$ in $A$ other than $v$, and $b$ distinct neighbors of $u$ in $A$ other than $v$. Require the following edges in ordinary donors.

* For $b=1$, take a leaf $u$ with its neighbor.
* For $b=2$, take both edges at a degree-two $u$ in one donor, or one edge in each of two donors where $u$ is a leaf.

In each supplying donor we use **all** its edges at $u$. For every chosen neighbor $s$ let $t=c(us)$. Make two changes to the groups.

1. Subtract one unit from the group of $c(vs)$ and join that group to the group of $t$. Repeat for each $s$. Each step loses at most one positive group. If the subtraction empties a group, the subsequent union costs nothing more.
2. Forbid the group of $c(vu)$, even if other colors have joined it. Its weight still includes the edge $vu$ and so is positive.

Pick groups of total remaining weight $a$. Transpose $x,v$ in every donor of every picked group, including any colors that started with weight zero. As in the double-star construction, every leaf except $v$ gets a spoke from $v$ if the group of its original edge to $v$ was picked, and from $x$ otherwise. Keep $xv$ and $xu$.

Now replace $u$ in each supplying donor by $v$ if picked, by $x$ otherwise. This replacement is injective. That donor initially avoided $x$, and after a transposition it avoids $v$. The group agreements guarantee that it gets exactly the spokes to its chosen neighbors. Give its old edges at $u$ to the new tree. Thus $b$ leaves are on $u$. Those were precisely the units subtracted in step 1, so there are exactly $a$ leaves on $v$. All other donor shapes survive. The exchanges can cross the old parity split.

### Why the sum exists

The allowed positive list has at least $8-b-1$ entries and sum at most $15-b-1$. Thus for $b=1$ there are at least six with sum at most 13. For $b=2$ there are at least five with sum at most 12.

Among lists of **at least five** positive integers of sum **at most 13**, only two fail to give both 2 and 4.

* Missing 2 forces at most one 1 and no 2. This leaves $1,3,3,3,3$.
* Missing 4 allows at most one 2 and at most three 1s. With no 1 the sum is at least $2+4\cdot3$. With one 1 there is no 3, so even $1+2+3\cdot5$ is too large. With two or three 1s neither 2 nor 3 is possible. Only $1,1,1,5,5$ remains.

Both exceptions have length five and sum 13. Neither applies here.

## Finding the two edges

Fix any $v$ and put $B=\{v,w,y\}$. Write $P,D,F$ for the number of occurrences, sum of degrees and number of leaf occurrences of these three labels in ordinary donors. An occurrence means a label in one donor. We have

$$
P\le 15+15+8=38,\qquad D\le45,\qquad F\ge 2P-D.
$$

For the degree bound, each of these labels uses at least three edges outside the ordinary donors. Indeed $v$ occurs in all three largest trees unless it is label 0 in the second restoration. There the spanning tree uses at least two edges at 0. The label $w$ has at least two spanning edges, including $xw$, and occurs at order 18 unless it is 0. In that case it also has the edge to $y$ in the spanning tree in addition to $xw$ and a shortened-tree edge. Finally $y$ is a leaf in the spanning tree and the universal vertex of the even host. Its order-18 tree has to use the edge to the unique degree-one vertex there and at least one further edge at $y$.

Over all occurrences in ordinary donors, sum $3-\deg$. Each donor of order $k$ contributes $k+2$, giving **165**. The labels in $B$ contribute $3P-D$. Occurrences outside $B$ adjacent to it contribute at most $2D-F+2$. To see this, bound each positive contribution by 2 and charge it to an incident edge from $B$. A leaf in $B$ can pay at most 1 because its neighbor has degree at least two, except in the order-two donor. We allow both ends of that edge as exceptions.

Thus these two parts together contribute at most
$$
3P+D-F+2\le P+2D+2\le130.
$$
If the requested pair of edges did not exist, the remaining occurrences could contain no degree-two vertex and at most one leaf per label. They would contribute at most $2\cdot15=30$. That would give $165\le160$. This proves existence for $b=2$.

## Finding one edge even when the first center fails

Suppose there is no eligible leaf for $b=1$ at our chosen $v$. Every ordinary leaf edge must then meet $B$. At least four odd ordinary donors have a leaf edge avoiding $w$. Indeed a donor with no such edge is a star centered at $w$, by taking a vertex farthest from $w$. Four such stars already need $2+4+6+8$ edges at $w$. Each of the four or more available edges must touch $v$, since these odd donors avoid $y$. For every $z\in A$ different from $v$, some such edge avoids $z$. We can therefore use $z$ as our second center in place of $v$ if $L(z)\ge8$.

Otherwise $p(z)\le9$ for all fifteen alternatives. Since $p(v)\le17$, their sum is at least $143-17=126$. At least six of them have $p(z)=9$ and hence $L(z)=7$.

Outside $B$ there are at most seven occurrences of degree at least three in ordinary donors. Every branch at such a vertex must meet $B$, by following it out to a leaf. This rules out odd donors, which avoid $y$. In each even donor at most one such vertex occurs. Two would have at least four disjoint branches pointing away from their connecting path. Only orders 4 through 16 can contribute.

Choose a $z$ among the six or more with at most one such high-degree occurrence. Of its seven positive groups, at most two involve the orders 18 and 19. Every other group is a single ordinary donor with neither $zw$ nor $zy$, because both joins use a color at $x$. Its weight is the degree of $z$ in that donor. At most one of these weights is 1 since a leaf at $z$ must then have neighbor $v$. At most one exceeds 2. So at least three weights are 2.

Carry out the one-edge choice at $z$ instead. At least five positive weights remain. A failure in the sum test needs total 13, so after the single subtraction the forbidden group must have weight exactly 1. The subtraction and union touched at most two of the three 2s. Forbidding a 1 leaves at least one 2, excluding both exceptional lists. This proves the last case.

## Check the construction

From this directory use Python 3.9 or later.

~~~sh
python3 -IB check.py
~~~

The [checker](check.py) enumerates 179 short lists and 2,082 possible arithmetic operations in the seven-group fallback. It reconstructs the 102 initial packings from the [double-star page](../double.html). Among 919 choices of second center it takes the first example available of each kind and tries both values of $a$.

| Edges supplied | Checks of all 171 edges and all donor shapes |
|---|---:|
| One leaf | 1,838 |
| Two edges in one donor | 1,574 |
| One leaf in each of two donors | 1,838 |

It rejects a wrong branch size, a missing edge, a repeated edge, a repeated endpoint and a wrong donor shape. The examples illustrate the exchanges. The counting proof covers all starting packings of the prescribed form.

## Beyond nineteen

[Growing more branches](growth.md) gives conditional results starting with a star in a packing at a larger order. It includes an example of three branches with 2, 2 and 22 leaves at order 69. The [checker](growth.py) exercises the subset sums, the two-branch switch and its iteration.
