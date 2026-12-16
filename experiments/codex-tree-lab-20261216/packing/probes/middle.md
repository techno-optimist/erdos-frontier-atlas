# Which packings can grow from a common leaf?

Consider the half-complete graph $H_n$ on labels $0,\ldots,n-1$. Distinct labels $i,j$ are adjacent when $i+j<n$. Packing the even-order trees in $H_{2m}$ and the odd-order trees in a complementary $H_{2m-1}$ is [Fishburn's approach](https://doi.org/10.1002/jgt.3190070309) to the [Gyárfás–Lehel problem](https://www.erdosproblems.com/743).

Take an arbitrary tree $T$ of order $2m$ and stars of all smaller even orders. Their $m^2$ edges fill $H_{2m}$ exactly if they pack. Deleting a middle vertex of degree $m$ leaves $H_{2m-1}$. Could we shorten each tree by one leaf, pack the odd orders, then restore every deleted leaf at that one new vertex? Equivalently, can we pack with one host vertex a leaf in every tree?

**Ordinary packing always works.** We give a direct proof below. The common-leaf requirement is stricter. For instance, a spider with three arms of lengths $3,3,3$ packs with the smaller stars in $H_{10}$ but cannot have a common leaf. The [forced order of the stars](pruning.md) gives an exact recursive test and two infinite families of obstructions. A [marking criterion](marks.md) decides all possible common leaves of a given tree in linear time. [Three odd arms](trident.md) gives a direct placement and a second proof for spiders with three odd arms of length at least three.

Nothing here settles arbitrary choices of the smaller trees. For background, [Gyárfás and Lehel, Theorem 1](https://users.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf) cover at most two nonstars in the complete graph. [Fishburn's abstract](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.3190070309) describes special tree classes for half-complete hosts. [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) treats same-parity lookahead and particular paired-spider families. No priority is claimed here.

## When a specified leaf works

**Proposition.** Let $z$ be a leaf of $T$. A common-leaf packing with $z$ at the common vertex exists in each of the following cases.

* $T$ is a path.
* The neighbor of $z$ has degree at least three.
* The distance from $z$ to the first vertex of degree at least three is even.

We use the constructive direction of the [block rule](pruning.md). Root $T$ at $z$. In one block, first delete $q-1$ successive leaves other than $z$. Then delete a vertex with $q$ leaf children together with those children. The vertex has one further edge toward $z$. Keep the root and its neighbor throughout. A common-leaf packing of the smaller tree with its smaller stars gives a common-leaf packing before these $2q$ deletions. A path of even order can be reduced to the edge at $z$ by repeatedly taking $q=1$ at its far end.

Here are three useful deletions. Suppose $u$ has $h\ge1$ children, all leaves. A block can remove $u$, all its children and $b$ other leaves if $0\le b<h$ and $h+b$ is odd. Indeed, set $q=(h+b+1)/2$. The preliminary deletions take $h-q$ children and the $b$ other leaves, making $q-1$ deletions. So an odd $h$ permits removal by itself, an even $h$ permits removal with one other leaf, and two groups of opposite parities can be combined by taking $b$ to be the size of the smaller group.

### Clearing a rooted subtree

Suppose an even-order subtree hangs by a single edge toward $z$. If its root $r$ has at least two children, then the entire subtree can be removed by blocks using only its own vertices. We prove this by induction on its order. A path rooted at one end is also removable when its order is even.

First suppose some vertex $u$ at depth at least two below $r$ has children but only leaf children. Remove $u$ by the preceding rule, using an additional leaf if required. Prefer an additional leaf in the same branch from $r$ but outside the subtree at $u$ when one exists. If another branch is needed, take its leaf instead. The root still has at least two children, except possibly when it originally had two and its other branch was a single leaf that was taken. In that exception the branch containing $u$ was just a path to $u$ followed by its leaf children, since there was no additional leaf there. An even path rooted at $r$ remains. Thus the induction applies.

Otherwise each child of $r$ has only leaves below it, possibly none. If they are all leaves, remove $r$ and its odd number of children in one block. If $r$ has at least three children, remove one nonleaf child and its children, taking one additional leaf if needed and preferring a nonsingleton branch for it. This leaves at least two children at $r$ or just a path of order two. Finally, if $r$ has two children, let their numbers of children be $h>b\ge0$. The subtree order is $3+h+b$, so these counts have opposite parity. Remove the child with $h$ children together with both groups of leaves, leaving an edge from $r$ to its other child. This proves the claim.

If the first branch vertex is at even distance from $z$, its rooted subtree has even order. Clear that subtree and then the even path left at $z$. This proves the third case of the proposition.

### When $z$ is next to a branch

Let $w$ be the neighbor of $z$, with at least two children when the tree is rooted at $z$. We induct on the order of the tree. The same deletion at depth at least two below $w$ preserves at least two children at $w$ or leaves an even path with endpoint $z$, exactly as in the rooted argument.

We may therefore assume that each child of $w$ has only leaves below it. If all are leaves the tree is a star, which packs by the terminal rule in [the exact test](pruning.md). If $w$ has at least three children, remove a nonleaf child and its leaves, taking one other leaf if needed and preferring a nonsingleton branch for it. If only one child then remains it is a leaf, which would give an odd-order tree, so the induction applies.

If $w$ has exactly two children with $a,b$ children of their own, then $4+a+b$ is even. For odd $a,b$, remove the two groups separately, including each group's parent. For even $a,b$, take one positive group with its parent and one leaf from the other branch. If that other branch was a singleton it has now gone. Otherwise it has an odd number of leaves and can be removed as well. The edge $wz$ remains. This proves the proposition.

## Ordinary packing

If some leaf meets a branch vertex, apply the proposition. Otherwise choose a leaf with a degree-two neighbor, unless $T$ is just an edge. Remove that leaf and its neighbor and use induction for ordinary packing on $2m-2$ vertices. Shift the smaller host labels up by one. Place the removed neighbor at zero and the removed leaf at $2m-1$. Restore both tree edges. The remaining $2m-3$ edges at zero give the required star of order $2m-2$. The induction need not preserve a common leaf.

## Finite check

[pruning.py](pruning.py) constructs actual placements for positive cases and checks the edge partition. [census.py](census.py) generates tree shapes in memory and tests them. The table concerns the common-leaf restriction with all smaller even orders stars.

| Order | Unlabelled trees | No common leaf |
|---:|---:|---:|
| 6 | 6 | 0 |
| 8 | 23 | 0 |
| 10 | 106 | 1 |
| 12 | 551 | 1 |
| 14 | 3,159 | 2 |
| 16 | 19,320 | 4 |
| 18 | 123,867 | 6 |

Through order 18, the failures are precisely the trees satisfying the bipartition obstruction in [the proof](pruning.md). At order 22 that obstruction no longer accounts for every failure. Run `python3 -IB census.py` for the table and the example on 22 vertices. The [separate spider checker](middle.py) uses direct clique orderings and allocations of edges between star centers.

### A smaller search through order 32

The positive proposition shows that any failure must have a branch vertex and every terminal path must have odd length at least three. Here a terminal path runs from a leaf to its nearest branch vertex. This reduces the search considerably. The degree sum gives at least $b+2$ leaves for $b$ branch vertices, so the order is at least $b+3(b+2)=4b+6$.

Suppress all degree-two vertices and remove the leaves. What remains is a tree on the $b$ branch vertices. Thus even at order 32 it suffices to take cores with at most six vertices. Give each edge a positive integer length and attach multisets of terminal paths of odd lengths at least three, keeping every core degree at least three after those attachments. This generates every candidate. A rooted encoding records the terminal multiset and the sorted pairs consisting of a child-edge length and the child's encoding. Taking the minimum over core roots identifies precisely the isomorphic copies, since each encoding reconstructs the tree.

Run `python3 -IB twig.py` for this [compressed search](twig.py), which also checks the overlapping orders from 10 through 18. Each candidate is tested by the block rule. The two last columns count failures of disjoint kinds.

| Order | Candidates | Bipartition obstruction | Strict triangle inequalities |
|---:|---:|---:|---:|
| 20 | 25 | 11 | 0 |
| 22 | 59 | 22 | 1 |
| 24 | 135 | 43 | 1 |
| 26 | 332 | 86 | 3 |
| 28 | 834 | 175 | 6 |
| 30 | 2,144 | 356 | 12 |
| 32 | 5,611 | 738 | 21 |

Thus 22 is the first even order requiring the second obstruction. The [two families](pruning.md) explain every failure through order 32. The [linear-time test](marks.md) extends this conclusion to order 34 and finds a first additional obstruction at order 36.
