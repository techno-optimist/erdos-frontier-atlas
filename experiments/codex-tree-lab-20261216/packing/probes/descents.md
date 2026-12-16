# How the first exception controls the second

Use the online rules and notation of [HOLES.md](HOLES.md) for two even exceptions. Both underlying roots may be prescribed. Number the first rooted tree $F_1$ in decreasing depth-first preorder, with the root first. There is no restriction on its shape.

Let $t$ be the number of edges of the second underlying tree $F_2$, assumed positive. Count only the ordinary **subdivided** stars between exceptions in $r$. Any number of ordinary stars is allowed. Write

* $b$ for the number of vertices of degree at least three in $F_1$,
* $b_r$ for the number of these with at most $r$ proper descendants in the specified rooting.

Put $L(0)=0$ and $L(u)=\lfloor\log_3(2u+1)\rfloor$ for $u\ge1$. A prescribed centroid of $F_2$ works whenever its number of adjacent leaves is at least
$$
 \min\{K(t),\, L(b),\, L(1+b_r)\},
$$
where $K$ is the [size bound](ternary.md). These conditions are checked before subdivision and before the additional direct leaf at the prescribed root.

In particular **one adjacent leaf suffices at every order** if $b\le3$ or $b_r\le2$. A further argument below gives the same conclusion for $r\le2$ with no restriction on the first tree. The numbering does not require knowing the second tree or the intervening requests.

## A weighted path separator

If every component of the forbidden forest has at most $u$ vertices of degree at least three, the [bipartition interpolation proof](ternary.md) works with $L(u)$ in place of $K(t)$. A tree with $u=0$ is a path, so the two bipartition sizes differ by at most one. Treat components separately as in that proof.

For a tree with $u>0$ give each branch vertex weight one and all other vertices weight zero. Choose a weighted centroid, meaning a vertex whose removal leaves components of weight at most $u/2$. One exists by moving toward any side of weight greater than half until no such side exists. At this vertex at most two directions have weight at least $u/3$. Indeed, if there are three or more directions then the centroid itself has weight one. Extend a path along all such directions, continuing along a forward direction of weight at least $u/3$ as long as possible. The continuation is unique if it exists, since its original side has weight at most $u/2$.

Each component left off the path has at most $\lfloor(u-1)/3\rfloor$ branch vertices, since deletion cannot increase degree. The sweep needs one vertex set aside on the path and at most $L(\lfloor(u-1)/3\rfloor)$ more off it. The sum is $L(u)$. The application to whole branches of $F_2$ is unchanged.

## The missing labels

Between the exceptions there is one missing label per row. At a current size $s$ write $m_i\in\{i,\ldots,s+1\}$ for the index absent at row $i$, $1\le i\le s$. The initial size immediately after the first exception is $s_0$, so $F_1$ has ranks $1,\ldots,s_0+2$. If $p(i)$ is the parent rank, the update of [HOLES.md](HOLES.md) gives
$$
 m_i=p(i)-1,\qquad 1\le i\le s_0 .
$$
The old hub at the root becomes list entry $s_0+1$. The top nonroot rank $s_0+1$ was a child of the root and its row is gone. Thus each vertex $v$ of rank at least two contributes exactly $\deg_{F_1}(v)-1$ occurrences of its index $v-1$ in the missing list. Rank one is a leaf.

An ordinary star removes the first row and subtracts one from the surviving indices. For an ordinary subdivision write $J=\{i:m_i=i\}$ and denote by $\xi_i$ the index chosen by the priority rule at row $i$. Off $J$ it is $i$ itself. On $J$ it is the next larger member of $J\cup\{s+1\}$, since larger rows use all the other entries above $i$. The new missing indices are
$$
 m'_i=\max(m_i,\xi_i)-1,\qquad 1\le i<s .
$$
Indeed row $i$ loses its chosen entry, and the suffix loses entry $i$. The two distinct indices $m_i,\xi_i$ include $i$.

In both kinds of step the new multiset is the old multiset with one occurrence deleted and all remaining indices decreased by one. For a subdivision, before omitting row $s$, the maxima replace each element of $J$ by its successor, inserting $s+1$ in place of the smallest element if $J$ is nonempty. The omitted maximum at row $s$ is always $s+1$. In particular no multiplicity increases, and a surviving index still corresponds to a unique original vertex.

At the second exception a forbidden arc from $i$ to $j>i$ requires $m_i=\xi_j$. Since the $\xi_j$ are distinct, any vertex of indegree at least two needs a distinct original index of multiplicity at least two. Each vertex has at most one outgoing arc. Thus there are at most $b$ vertices of degree at least three, giving the bound $L(b)$.

## The depth-first improvement

Call $m_i=i$ a diagonal occurrence. If a target index is diagonal, or is the terminal $s+1$, any rank $j$ with that chosen index $\xi_j$ belongs to $J$. Its row cannot have an outgoing arc, since all higher ranks have chosen indices greater than $j=m_j$.

Consider an original nonroot vertex $v$ with $d>0$ proper descendants. Set $u=v-1$. Its descendants occupy exactly $[u-d+1,u]$ in the first numbering. On this interval the initial missing indices are at most $u$, since all their parents lie in the same subtree. In particular $m_u=u$.

After $a$ intervening ordinary stars and $k$ ordinary subdivisions, every current row in
$$
 [u-d+1-a,\ u-a-k]
$$
has missing index at most $u-a-k$. For a star both endpoints and the missing indices shift down by one, discarding the first row. For a subdivision only the right endpoint moves down by one. If any row remains in the new interval, the old right endpoint was itself a row and was diagonal. Thus for any diagonal row in the new interval the successor used in the update was at most that old endpoint. This proves the invariant by induction.

When $d>r$, the interval has positive length. If the original index still occurs, its current value $u-a-r$ is positive and is therefore diagonal. The original root always corresponds to the terminal index. Hence every vertex of degree at least three with an outgoing arc requires a distinct original branch vertex counted by $b_r$. Each component has just one sink, since it is a tree with outdegree at most one. This proves the bound $L(1+b_r)$ and completes the argument.

## Up to two intervening subdivisions

There is a little more information at equality $d=r$. Suppose a vertex of degree at least three in the forbidden forest has an outgoing arc, and its original branch vertex $v$ has exactly $r$ proper descendants. The forbidden vertex is off the diagonal, so its chosen index is its own row. That row is $v-1-a-r$, hence corresponds to original row $w=v-1-r$. It is positive since it has survived the ordinary stars.

In the depth-first traversal $w$ is the first vertex visited after the entire subtree at $v$. Thus $p(w)$ is a strict ancestor of $v$ with more than $r$ proper descendants. Its index $p(w)-1$ at row $w$ starts more than $r$ above the row. It therefore stays strictly above the row throughout all $r$ subdivision updates. Each star shifts both down by one. At the second exception this missing index is diagonal or terminal by the preceding argument applied to $p(w)$. Consequently the outgoing arc goes directly to a sink.

When $r\le2$, a nonroot branch vertex with at most $r$ proper descendants can only have exactly two children and no further descendants. It has original degree three. Thus every nonsink branch vertex in the forbidden forest has degree exactly three and is adjacent to the sink. Removing the sink of any component leaves paths. This permits interpolation with one set-aside vertex. In the one component where an intermediate count is needed, set aside its sink and switch the remaining paths one by one. Each switch changes the count by at most one, and removing the sink can shorten the original interval by at most one at either endpoint. The original endpoints are available without any deletion. This proves the one-leaf assertion.

## Replay

Run `python3 -IBO descents.py`. Starting from every ordered rooted first tree on three through nine vertices, the script updates actual row sets for all intervening sequences. In 213,474 states it checks the multiplicity and diagonal conclusions and the degree bounds for the resulting forbidden arcs. It adds seeded examples through 60 vertices. Finally it rejects a numbering with increasing parents $4,4,5,6,6$ on ranks $1,\ldots,5$. Without depth-first order, rank three in that example already has two incoming arcs and one outgoing arc before any intervening request. The failure concerns the invariant only.
