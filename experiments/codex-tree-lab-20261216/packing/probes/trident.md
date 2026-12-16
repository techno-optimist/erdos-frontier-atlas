# Three odd arms and a missing common leaf

For the [Gyárfás–Lehel tree packing problem](https://www.erdosproblems.com/743), [Fishburn's half-complete graphs](https://doi.org/10.1002/jgt.3190070309) separate the even and odd tree orders. Let $H_n$ have vertex set $\{0,\ldots,n-1\}$ with distinct $i,j$ adjacent when $i+j<n$. Consider packing trees of orders $2m,2m-2,\ldots,2$ in $H_{2m}$. They have $m^2$ edges altogether, exactly the number available.

There is a tempting induction. Deleting vertex $m$ gives $H_{2m-1}$ after closing the gap in the labels. So delete one leaf from each of the even trees, pack the shortened trees into this smaller host and restore the leaves at the new vertex. This works exactly when the chosen attachment vertices occupy its $m$ neighbors without repetition. Call a packing obtained this way a *common-leaf packing*. Any common leaf has host degree $m$, so swapping the twin vertices $m-1,m$ if necessary puts it at label $m$.

**Theorem.** Let $T$ be a spider with three arms, each of odd length at least three. Write $2m$ for its number of vertices. Take the remaining trees of orders $2m-2,\ldots,2$ to be stars. There is an edge partition of $H_{2m}$ into these trees, but no common-leaf packing.

For instance, the arm lengths at order 18 are $(11,3,3)$, $(9,5,3)$, $(7,7,3)$ and $(7,5,5)$. This independent argument gives a special case of the [general obstruction](pruning.md). The obstruction concerns the proposed induction. The construction below works at every order in this family.

## The ordinary packing

The host splits into a clique $C$ with labels $0,\ldots,m-1$ and an independent set $L$. The vertex of *rank* $r$ in $L$, with label $2m-r$, sees precisely the first $r$ labels in $C$.

Choose a distinguished arm. Place the hub $c$ at clique label $m-3$. Going out from the hub, use these parts for the three arms.

* On each of the two ordinary arms, alternate $L,C,L,C,\ldots,L$.
* On the distinguished arm start $L,u,v$, where $u$ has clique label $m-1$ and $v$ has clique label $m-2$. If the arm continues, use $C,L,C,L,\ldots,C,L$ for the rest.

There are $m-3$ unassigned clique vertices. Give them the labels $0,\ldots,m-4$ in order from each tip inward, taking the arms in any order. For each such label $j$, give its next neighbor toward the tip low rank $j+1$. If that neighbor also touches a clique vertex farther out, the farther vertex has a smaller label. The two remaining neighbors of the hub on the ordinary arms get ranks $m-2,m-1$ in either order. The neighbor between $c$ and $u$ gets rank $m$. All required edges are now present.

After taking $T$, use every remaining edge incident to clique vertex $j$ as a star, in increasing label order, skipping $c$. For $0\le j\le m-4$, the star has
$$
(2m-1-j)-2-j=2m-3-2j
$$
edges. Indeed $j$ has two tree edges and no tree edge to an earlier clique label. At $v$ there are three edges left. If the distinguished arm has length three then $v$ is a leaf, and otherwise its extra tree edge goes to an earlier clique label. In either case its tree edges and edges to earlier centers use $m-2$ of its $m+1$ incident edges. At $u$ there is one edge left, since the edge to $v$ belongs to $T$. The required sizes sum to all available edges.

## Why the common leaf cannot work

Suppose there is such a packing, with common leaf $z$ at label $m$ in $L$. Identify each tree vertex with its image and write $p(x)$ for the label of a clique vertex $x$. Write the arm lengths as $2a+1,2b+1,2d+1$, so $m=a+b+d+2$.

The hub lies in $C$. If it were in $L$, the first vertex on each arm would be excluded from $L$, leaving room for at most $1+a+b+d=m-1$ vertices in this independent set. With the hub in $C$, each arm can contribute at most $a+1,b+1,d+1$ vertices respectively to $L$. Since these bounds sum to $m+1$, two arms attain their bounds and alternate, ending in $L$. Call them the full arms. The third arm $D$ falls short by one. All edges of $T$ within $C$ lie on $D$. There is one such edge if $D$ ends in $C$ and two if it ends in $L$, as is seen by counting the edges incident to low vertices on $D$.

### A restriction on the early labels

Make a forest $F$ on $C$ by joining the two neighbors of each degree-two vertex of $T$ in $L$. For each leaf of $T$ in $L$ other than $z$, place a mark at its neighbor. These edges form a forest since a cycle would give a cycle in $T$.

For any proper prefix $P_t$ of $t$ clique labels, the low vertices of ranks $1,\ldots,t$ have all their neighbors inside $P_t$, and none of these vertices is $z$. Each gives either a forest edge or a mark, hence
$$
 t\le |E(F[P_t])|+\#\{\text{marks in }P_t\}.
$$
The number of marks is therefore at least the number of components of $F[P_t]$.

Apply this to the prefix $P$ strictly before the hub, of size $p(c)$. Each component lies along one arm and contains at most one mark. Thus every component has a mark. In particular every vertex in $P$ lies on an alternating terminal segment leading to a leaf in $L$ other than $z$. It follows that

1. every vertex in $P$ has tree degree two, and the neighbor $w$ of $z$ is outside $P$,
2. there are no tree edges inside $P$, and no tree edge from $c$ to $P$.

Indeed, a clique-to-clique tree edge breaks the alternating segment. On $D$ there is either no low tip or a second break separating the hub side from the low tip.

### Counting edges required by early star centers

All $m-1$ smaller stars have distinct centers in $C$, because each uses one of the edges from $z$ and these edges cannot repeat. For the order-two star use its other endpoint as center. Their centers are exactly $C\setminus\{w\}$.

List the centers in decreasing star size. For a set $S$ consisting of the first $k$ centers, the stars require $k(2m-2-k)$ distinct edges. There are only
$$
 \sum_{x\in S}(2m-1-p(x)-d_T(x))-\binom k2+|E(T[S])|
$$
available edges incident to $S$. The subtraction counts the available edges internal to $S$ only once. Consequently
$$
 \sum_{x\in S} p(x)-\binom k2
 \ \le\ \sum_{x\in S}(2-d_T(x))+|E(T[S])|. \tag{1}
$$

Let $e$ be the first center outside $P$ and $t$ the number before it. Such a center exists because $c$ is a center. In (1) with $k=t+1$, the preceding labels have sum at least $\binom t2$. The preceding vertices all have degree two and no tree edges among them. Thus
$$
 p(e)-t\le 2-d_T(e)+|N_T(e)\cap P|. \tag{2}
$$
The hub cannot be $e$ because then the right side is $-1$, whereas $t\le p(c)$. Hence $p(e)>p(c)\ge t$. The right side in (2) must be positive. There are just two possibilities.

* If $e$ is a tree leaf then $D$ ends in $C$. There is no mark on $D$, hence no vertex of $D$ in $P$. The right side is one.
* If $e$ has degree two, it must have a clique neighbor in $P$ along $D$. This requires a low tip on $D$ distinct from $z$. Only the outermost of the two clique-to-clique edges on $D$ can reach $P$. The vertex $e$ is on the inner side of that edge, in the unmarked component between the two breaks. The right side is again one.

In either case $p(e)=p(c)+1$, the common leaf $z$ lies on a full arm and the component of $e$ in $F$ has no mark. Once the mark of $z$ is omitted, every component of the full forest $F$ has at most one mark. In particular the hub component has just the mark from the other full arm. Applying the prefix inequality to $P_{m-1}$ forces every component there to have a mark. Therefore $e$ must be the last clique label, giving $p(c)=m-2$.

But $w$, the neighbor of $z$ on a full arm of length at least three, has two neighbors in $L$. Every host edge from $w$ to $L$ must lie in $T$, since none is incident to a smaller star center. Thus $m-p(w)=2$, so $p(w)=m-2=p(c)$ even though $w\ne c$. This is impossible.

## Finite cross-check

Run `python3 -IB middle.py` from this directory. The checker builds and verifies ordinary packings for all eleven spiders in the family through order 18. It independently looks for common-leaf packings by enumerating the choice of low vertices, the common leaf and the clique ordering. For a fixed ordering, the eligible low ranks are nested intervals. Matching them greedily suffices, since the number of low edges incident to every remaining center is fixed by the clique ordering. The checker then tries every assignment of edges between centers, allowing edges to be left for a later star. It finds no common-leaf packing in these cases.
