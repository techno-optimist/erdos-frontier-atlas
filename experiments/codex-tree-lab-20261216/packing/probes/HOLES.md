# Two arbitrary trees with every edge subdivided once

This online construction for [Erdős problem 743](https://www.erdosproblems.com/743) works at arbitrary order. Its key step is a separate tree-labeling lemma with a forest of forbidden pairs. This strategy and the [edge exchanges](EXCHANGE.md) give separate guarantees.

Write $S(F)$ for the tree obtained from $F$ by subdividing every edge once. In particular $D_t=S(K_{1,t})$. When $t=0$ use a single vertex for $D_0$.

**Theorem.** In the half-complete graph $H_{2q+1}$, request trees of orders $2t+1$ for $t=q,q-1,\ldots,1$. At each stage one can choose an ordinary star or $D_t$. At **any two stages** one can instead choose $S(F)$ for an arbitrary tree $F$ with $t$ edges. These requests always pack. The algorithm embeds each tree before learning the next one.

The [Gyárfás–Lehel theorem on two nonstars](https://www.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf) allows two general trees among ordinary stars in a complete graph. Here any number of subdivided stars may occur around the exceptions, which have a prescribed subdivision structure. We make no priority claim.

## Even orders and further exceptions

Split $K_n$ into its two half-complete graphs as in [Fishburn](https://doi.org/10.1002/jgt.3190070309). On $0,\ldots,n-1$ take pairs with sum below $n$ for $H_n$. The rest give $H_{n-1}$ in reversed order with one spare vertex. Pack the two parities independently from large to small.

At order $N=2t+1+\delta$, where $\delta=0$ for odd orders and $1$ for even orders, the usual choices are an ordinary star or $D_t$ with $\delta$ direct leaves added at its hub. An **exception** starts with a rooted tree $F$ with $t$ edges. Take $S(F)$ and add $\delta$ direct leaves at the root. Count earlier exceptions in the same parity by $d$.

The first exception can be arbitrary in either half. The second can be arbitrary in the odd half. The extra direct leaf generally prescribes the root on the even side. For the second even exception we give a sufficient condition depending on the current state. A [separate finite argument](CENTROID.md) also covers every prescribed root that is a centroid adjacent to a leaf of $F$ through $t=15$.

For any $d$, each of the following conditions suffices for a further exception, including at even orders. All refer to $F$ **before subdivision**. At odd orders the root can be chosen freely.

* If the components after removing the root have sizes $s_1\le\cdots\le s_k$, it suffices that $d(s_i-1)\le\sum_{j<i}s_j$ for every $i$. The components may have arbitrary shapes.
* With $m$ vertices at distance at least two from the root, it suffices to have $dm$ leaves adjacent to the root.
* For a spider of maximum arm length $H$ with its center as root, $d(H-1)$ one-edge arms suffice, regardless of the number or lengths of the other arms.

The last two statements follow from the depth criterion below. There is room for much more branching than a count of all deeper vertices would suggest. For instance, a complete binary tree of height $h\ge1$ can be used with $2d(h-1)$ additional direct leaves at its root.

## Keeping track of missing labels

At the current stage use $t+\delta$ centers $c_1,\ldots,c_{t+\delta}$, an exterior hub $h$ and a list $z_1,\ldots,z_{t+d}$. These labels are distinct. Some $z$ labels may have no remaining incident edges. The residual edges consist of

* a clique on the centers,
* each center joined to $h$,
* for $1\le i\le t$, the edges from $c_i$ to a set $A_i$ of exactly $t-i+1$ labels in $z_i,\ldots,z_{t+d}$.

Thus each suffix has exactly $d$ missing choices at its row. The initial $H_N$ has this form with $d=0$, $c_i=i-1$, $h=t+\delta$ and $z_i=N-i$.

For $t\ge1$, an ordinary star takes all $2t+\delta$ edges at $c_1$. Delete that center, its row and the first list entry. The remaining description is unchanged with $t$ decreased by one.

For either kind of subdivision request, choose distinct labels $x_i\in A_i$ in order $i=t,\ldots,1$. Take $z_i$ whenever available. No larger row can have chosen that label. If $z_i$ is missing, any unused choice works by the row size. Put $x_{t+1}=h$.

We will put the vertices of $F$ on these $t+1$ labels with its root at $h$, except where we explicitly reroot an odd-order request. Rank $i$ must have a parent of larger rank $p(i)$. For each $i$ there are at most $d$ forbidden larger ranks, precisely the $b\le t$ with $b>i$ and $x_b\notin A_i$. Indeed $x_b$ belongs to the suffix starting at $i$. The hub is always available.

Once the parent ranks are chosen, take $x_i c_i$ and $c_i x_{p(i)}$ for each $i\le t$. At even orders take $hc_{t+1}$ as well. For the usual subdivided star all parents are the hub. The last center has now spent all its exterior edges. Promote it to be the new hub, using its untouched clique edges. For each remaining row the new exterior set is

$$
 (A_i\cup\{h\})\setminus\{x_i,x_{p(i)}\}.
$$

It has size $t-i$ and excludes $z_i$ by the priority rule. Shift the list by dropping $z_1$. For an exception also append the old $h$, increasing $d$ by one. For an ordinary subdivision request no row needs the old $h$. The smaller state again satisfies all three conditions. The final order two, when present, takes its single edge.

## Ordering a tree against a forest

**Lemma.** Let $G$ be any forest on the numbered vertices $1,\ldots,t$. Add a fresh rank $t+1$. Every tree $F$ of order $t+1$ can be labeled bijectively by these ranks so that

1. ranks increase toward the vertex labeled $t+1$,
2. the ranks in **each whole component** left by deleting that vertex form an independent set of $G$.

In particular no edge of $F$ is forbidden by $G$. There is no restriction on the numbering of the forest.

**Proof.** Bipartition $G$ into sets $A,B$ with $|A|\ge |B|=b$. Root $F$ temporarily at any vertex. Choose a deepest vertex $y$ whose descendant subtree, including itself, has more than $b$ vertices. Such a vertex exists since $|F|=t+1$. Each child subtree of $y$ has at most $b$ vertices and together they have at least $b$.

We will use $y$ for rank $t+1$. Order the components of $F-y$ by increasing size. Reserve ranks from $B$ for the first $b$ places and from $A$ for the rest. At most one component crosses this boundary, and its size is at most $b$ since components of sizes at most $b$ already total at least $b$. If there is no crossing, the components can use arbitrary disjoint sets of ranks on their allotted sides.

Suppose the crossing component needs $r$ ranks from $A$ and $k$ from $B$, with $r+k\le b$. Restrict $A$ to any $b$ of its vertices. In this balanced bipartite forest there is a vertex of degree at most one on the $A$ side. Indeed, if there are $l>0$ vertices per side, the total degree on that side is at most $2l-1$. Remove such a vertex together with its neighbor, or any vertex of $B$ if isolated. Repeat $r$ times. The removed $A$ vertices have no neighbors among the remaining $b-r\ge k$ vertices of $B$. Take any $k$ of those, obtaining the required independent set. All the other components can draw their ranks from what remains on the designated side.

Inside each component assign the given ranks in decreasing order away from $y$, parents first. This proves both assertions. The same proof works for a **prescribed** $y$ if the components of $F-y$ of size at most $b$ total at least $b$.

### Consequences for the second exception

At $d=1$, place a forbidden edge between each rank and its forbidden larger parent if one exists. These edges form a forest, since the smallest rank of a cycle would have two forbidden larger parents. The lemma gives exactly the required order when $F$ can be rerooted. At $d=0$ there are no forbidden pairs at all, so any prescribed root works. This completes the proof of the theorem.

At $d=1$ on the even side the prescribed-root condition of the lemma suffices. Without such a condition the abstract ordering claim for a fixed root can fail. For $t=2$, forbid the pair $1,2$. If $F$ is a three-vertex path rooted at an endpoint, its only increasing labeling has that pair as an edge. The unrooted labeling places rank 3 in the middle. This is a limitation of the rank condition alone.

## Coloring for more exceptions

For any $d$, greedily color the forbidden graph in **decreasing** rank order with $d+1$ colors. At most $d$ larger ranks are forbidden at a step. To keep each component of $F$ minus its root in one color, assign the components in decreasing size, always choosing the largest remaining color class.

When the component of size $s_i$ is next, the total remaining capacity is

$$
 s_i+\sum_{j<i}s_j\ge s_i+d(s_i-1)>(d+1)(s_i-1)
$$

under the size condition in the introduction. Thus some class has at least $s_i$ places. As in the lemma, number each component in decreasing order away from the root. This works for a prescribed root. The actual coloring can also succeed when the numerical condition fails.

## Assigning ranks in blocks

Call a nonroot vertex active if it is at depth at least two or has children. The other nonroot vertices are leaves adjacent to the root. At each positive depth with active vertices write their child counts in decreasing order $b_1\ge\cdots\ge b_s$. Use the following number of extra slots at that depth.

$$
 E=\max\bigl(\{0\}\cup\{db_i-(s-i):1\le i\le s\}\bigr).
$$

**Criterion.** It suffices to have at least $\sum E$ leaves adjacent to the root, summing over the active depths.

Give each depth a consecutive block of $s+E$ ranks. Work from the deepest depth upward, beginning with the smallest ranks. Assign the active vertices in the order of their child counts. By the time vertex $i$ in its block is reached, all its children already have ranks. Their combined forbidden sets exclude at most $db_i$ slots. There are at least $db_i+1$ unassigned slots in this block, so choose one that is allowed. The parent is always higher than its children. Place the remaining leaves at all unused ranks below the root. They can always join the hub.

At $d=0$ every $E$ vanishes. In general $E\le d\sum b_i$ at each depth, giving the $dm$ bound in the introduction. For spiders each nonterminal depth costs at most $d$, and for the binary tree at most $2d$. In fact a spider with $p_j$ arms of length $j$ only needs

$$
 p_1\ge d+\sum_{j=2}^{H-1}\max(0,d-p_j)
$$

when $H\ge2$. At depth $j\ge2$ the $p_j$ terminal vertices give slots after the vertices with children.

For a fixed root the bound of $d$ short arms for a spider with arms of lengths one and two is sharp in the **abstract forbidden-rank problem** when $d\le t$. Forbid all higher parents among the top $d$ nonroot ranks at every row. Each of those ranks must then be a leaf attached to the root. This says nothing about whether such forbidden sets must occur in an actual packing.

## Checks

Run both checks from this directory with Python 3.9 or newer.

```sh
python3 -IBO holes.py
python3 -IBO order_check.py
```

The [packing implementation](holes.py) compares the actual placed trees with the requested shapes after subdivision and removes every physical edge from an independent copy of the initial half. One sequence on $H_{360}$ and three on $H_{361}$ exercise 66, 66, 65 and 67 exceptions respectively among the usual requests. It also tests the forest algorithm on paths and on spiders with all arms of length two against every possible assignment of one forbidden larger nonroot rank wherever possible, through $t=9$ for paths and $t=8$ for the spiders. This gives 46,233 and 5,167 tests respectively.

The [separate ordering check](order_check.py) takes the output of the two ordering algorithms and reconstructs the tree using a different shape comparison. It checks every edge order and tests independence of each entire branch. There are four parts.

* Every labeled forest on $t$ vertices against every unrooted tree on $t+1$ vertices for $1\le t\le6$, giving 34,129 pairs.
* Every assignment of one forbidden higher nonroot rank wherever possible for $t=7,8$ against all the tree shapes, giving 253,440 pairs.
* The prescribed-root construction against every forest and every rooted shape through $t=5$, checking the 2,308 returned orders. A two-rank obstruction must reject the fixed root.
* All branch-size and color-capacity partitions meeting the size criterion for $1\le t\le13$, $1\le d\le4$, giving 5,982 checks.

These are implementation tests. The proof of the unrestricted-size ordering lemma is the balanced-forest argument above.
