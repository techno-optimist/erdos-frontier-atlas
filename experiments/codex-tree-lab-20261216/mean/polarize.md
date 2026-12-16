# Moving branches to count disjoint subtrees

On a tree $T$ put
$$
 B_T(y,z)=\sum_{S\subseteq V(T)} y^{|S|}(1+z)^{|E(T[S])|}.
$$
The coefficient of $y^i z^j$ counts choices of $i$ vertices and $j$ edges between them. Equivalently it counts unordered collections of $i-j$ pairwise disjoint nonempty connected vertex sets covering exactly $i$ vertices. Indeed the chosen edges form a forest, and within each of its components every tree edge must have been chosen. An edge between different sets is allowed.

**Theorem.** For each realizable degree list the breadth-first greedy tree maximizes $B_T$ coefficient by coefficient. For each fixed order and degree cap $\Delta\ge2$, the greedy tree $G_m$ of [the vacancy argument](slots.md) does the same. In either problem, any other tree has a strictly smaller coefficient for at least one pair $i,j$ with $i-j=1$.

In particular let $D(T)$ subdivide each edge of an $m$-vertex tree once. Then
$$
              Q_T(x):=\sum_{j=0}^m i_{m-j}(D(T)) x^j=B_T(x,1/x).
$$
Take as $S$ the omitted original vertices and choose the edges whose subdivision vertices are selected. Thus all coefficients of the reverse independence polynomial are maximized together. Moreover $[x]Q_T$ counts the ordinary nonempty subtrees and is strictly maximized.

The single-subtree comparison by order is known, see [Andriantiana, Wagner and Wang, Theorem 1](https://doi.org/10.37236/3101). The shape argument below uses a branch comparison like the exchange condition of [Andriantiana, Razanajatovo Misanantenaina and Wagner](https://doi.org/10.37236/9770). We include the proof for the joint counts.

## Reflecting two branches

Start with a pair of roots, either the endpoints of an edge or two neighbors of a common vertex. In the first case grow away from the edge, in the second away from the common vertex, leaving the rest of the tree untouched. Call the two sides left and right.

At each paired location match children on the left with children on the right in any way, usually matching every child on the smaller side. Continue recursively at matched child pairs. An unmatched child and all its descendants form a single attachment to this location. Move every attachment from the right to the left vertex at the same location. This gives a tree, since only the endpoints at which whole branches hang have changed. With maximum-cardinality child matchings the two degrees at each paired location are merely sorted, so the whole degree list is preserved.

**Every coefficient of $B$ weakly increases under this move**, even if some child matchings have smaller cardinality. To see this, fix membership in $S$ at all unpaired vertices. At each paired location fix whether zero, one or both vertices lie in $S$. A location with just one member is called split. It has a free bit specifying the side of that member. These bits leave $|S|$ fixed.

Most edge contributions to $|E(T[S])|$ are now constant, the same before and after moving. These include the initial edge or the two edges to the common vertex, the edges internal to whole attachments, and edges linking two consecutive paired locations unless both are split. The variable contributions have two forms.

* Between consecutive split locations there is one contributing edge if their bits are equal, and none otherwise.
* At a split location an attachment whose root belongs to $S$ contributes one edge if its side agrees with the bit. After the move every such test asks for the left side.

Expand each variable factor as $1+z\,\mathbf1_{\rm test}$. For each choice of tests contributing a power of $z$, the equality tests group the split bits into connected components, including isolated bits. An attachment test prescribes a bit in such a component. The number of assignments is either zero due to inconsistent prescriptions, or two to the power of the number of components without a prescription. Moving all prescriptions to the left always attains the latter number. The constant edge factors also have nonnegative coefficients. This proves the comparison.

If there is at least one attachment on each side, the ordinary subtree count strictly increases. Choose one on each side and split just the locations on the path between their two paired locations, including the endpoints. This may be a single location. Mark just the two attachment roots in addition, leaving every other vertex unmarked. With $k$ split locations choose the $k-1$ equalities on the path and the two attachment tests. There were no solutions before and there is one afterwards. This gains in $[y^{k+2} z^{k+1}]B$. Thus we can repeat such moves until no permitted pairing has attachments on both sides. The strictly increasing integer subtree count ensures termination.

## Why the terminal tree is greedy

First use only maximum-cardinality child matchings. Take any two distinct vertices $u,v$. Let $A_u,A_v$ be their respective branches after excluding at each the edge toward the other. Start at the midpoint of the $u,v$ path, an edge or a common vertex, and insist that the path vertices be paired all the way to $u,v$. This is possible since one prescribed child pair can always be extended to a maximum-cardinality matching.

Suppose $|A_u|\ge|A_v|$. In the paired region starting at $u,v$ every matched location contributes equally many vertices on each side. An attachment on the $v$ side would require some attachment on the $u$ side to make up the size, impossible at termination. It follows that

1. $\deg u\ge\deg v$.
2. Every child branch at $u$ off the path is at least as large as every child branch at $v$ off the path. Indeed we may prescribe that particular child pair as well, and again there are no attachments on the $v$ side.

Root at a centroid, so every first-level branch has at most half the vertices. Such a vertex exists by moving into a branch of size more than half while one exists, which strictly decreases the largest branch size. Across every parent-child edge the side containing the parent is at least as large. Thus degrees do not increase along such an edge, and every sibling branch of the child is at least as large as every branch immediately below that child.

Now every rooted branch on level $k$ is at least as large as every rooted branch on level $k+1$. The first step follows from the sibling comparison and containment of descendants. For the induction compare children of a level-$k$ vertex $u$ with children of a level-$(k+1)$ vertex $v$. If $v$ is a child of $u$, use the same sibling comparison and containment. Otherwise their rooted branches are disjoint and the inductive size comparison allows us to use item 2. The same argument with item 1 gives the degree comparison across successive levels.

Within each sibling group order children by decreasing rooted branch size. This makes each entire level nonincreasing in branch size because children of an earlier parent dominate children of a later parent by item 2. Degrees are also nonincreasing by item 1. Hence the breadth-first ordering lists the degrees in nonincreasing order. For a prescribed list this determines the tree up to isomorphism, since the next available children are assigned consecutively to each parent.

Finally, when only a cap is prescribed, allow one extra kind of move. If two nonleaf vertices $u,v$ both have degree below $\Delta$, pair along their path as before, then use one fewer than the maximum number of child pairs at $u,v$ only. This leaves attachments on both sides. After moving, the larger degree there is the old larger degree plus one, at most $\Delta$. Thus at termination at most one nonleaf has degree strictly below $\Delta$. For $m\ge2$ the degree sum $2m-2$ now fixes the sorted list by distributing $m-2$ extra units over the initial degrees one, filling earlier vertices to capacity first. This gives $G_m$. The one-vertex case is immediate.

## Check

Run `python3 -IB polarize.py` with [the checker](polarize.py) and [slots.py](slots.py) in the same directory. For each of the 987 unlabelled trees through order 12, it computes $B$ by choosing edges first and completing their vertex set arbitrarily. It tests the subdivision identity against the independence polynomial and makes 7,809 comparisons for fixed degree lists and caps, including strictness for the ordinary subtree count.
