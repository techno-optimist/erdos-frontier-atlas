# Changing the root after subdivision

The [online construction](probes/HOLES.md) works with two ordinary operations in [Fishburn's parity halves](https://doi.org/10.1002/jgt.3190070309). One is an ordinary star. The other is a star with every edge subdivided once, with one extra leaf attached to its hub at even orders. An **exception** uses an arbitrary tree $F$ in place of that underlying star. Write $S(F)$ for the full subdivision. At even orders the extra leaf can be required at any prescribed original vertex of $F$.

Here are two extensions, one for each parity.

* **Even.** Allow two exceptions with **arbitrary prescribed vertices**, both at arbitrary stages, provided all requests after the second exception are ordinary stars. Ordinary stars and the usual subdivided stars with an extra leaf are allowed before and between the two. The construction is online. At the second exception we change which vertices of a path are placed on clique labels.
* **Odd.** At the first exception, **every** placement in the current half-complete graph works with the subsequent online guarantee, including a second arbitrary exception and a mix of both ordinary operations. We can also measure exactly how far the first placement is from the nesting condition for [strict removal](chain.md).

The earlier [prescribed-root tests](probes/CENTROID.md) and [bounds based on the first placement](probes/descents.md) give sufficient conditions with a stronger continuation in the even case. For example, they allow arbitrarily many usual subdivided stars after a successful second exception. Our even construction may spend clique edges that those methods preserve.

## 1. The even move

At order $2t+2$ use the state of [the online algorithm](probes/HOLES.md), reversing its center order. Write the centers as $c_0,\ldots,c_t$. For the second exception the following properties suffice.

1. The centers form a clique. Every edge meets a center. The edges from $c_j$ to lower-index centers and exterior vertices form **row** $j$, of size $2j+1$.
2. Distinct exterior labels $x_0,\ldots,x_t$ are available with $x_0$ adjacent to every center and $x_j$ adjacent to $c_j$. For each $j$ at most one earlier $x_i$, $1\le i<j$, is missing at $c_j$.

Indeed, in the online state with one previous exception, $x_0$ is the common hub. The $j$ other exterior neighbors at center $c_j$ lie in a list of size $j+1$, with lists nested as $j$ increases. Choose the distinct $x_j$ greedily for $j=1,\ldots,t$. All earlier choices lie in the current list, proving property 2. With zero previous exceptions there are no missing pairs.

Forbid the pair $ij$ on $1,\ldots,t$ whenever $i<j$ and $c_jx_i$ is absent. The forbidden graph is a forest, since the largest label in a cycle would have two forbidden predecessors. By the [forest ordering lemma](probes/HOLES.md), or `2 below, assign ranks $0,\ldots,t$ to $F$ so that each nonzero rank $j$ has one parent $i<j$ and all those pairs are allowed. This gives a free root at rank 0. Write $k$ for the rank where the extra leaf is actually required.

**Placement.** Use the path $P$ from 0 to $k$, including both endpoints.

* Original vertex $i$ goes to $c_i$ on $P$ and to $x_i$ off $P$.
* For an edge from parent $i$ to child $j$ on $P$, use subdivision vertex $x_i$. For every other edge use subdivision vertex $c_j$.
* Place the extra leaf at $x_k$.

Each pair $c_i,x_i$ is used exactly once each. The edges $c_i x_i$ are all taken. The other edge in row $j>0$ is $c_jx_i$ when the parent and child are both on the path or both off it. If the edge exits the path, it is the clique edge $c_jc_i$. Thus every edge required is present.

Row 0 is exhausted, and row $j>0$ retains $2j-1$ edges. These rows are exactly the remaining ordinary stars, taken in descending order. In particular this proof allows a prescribed endpoint even if no increasing labeling toward that endpoint avoids the forbidden pairs.

**A continuation rule.** At any later stage suppose the remaining rows run from $s$ to $u$ with sizes $2(j-s)+1$ for $s\le j\le u$, counting only lower active centers and exterior neighbors. The largest ordinary star always takes row $u$. If $c_s$ still sees every higher active center, the usual subdivided star with one extra leaf also fits. Take $c_s$ as hub and its one exterior neighbor as direct leaf. For each higher $j$ choose an exterior endpoint at $c_j$ avoiding all endpoints already chosen, including the direct leaf. This works since row $j$ has at least $j-s+1$ exterior neighbors. The arms go through these $c_j$, so the same conditions on row sizes hold with $s$ increased by one. In particular arbitrary mixtures continue if every vertex of $P$ except 0 has no child off $P$, since then the clique on $c_1,\ldots,c_t$ remains intact.

## 2. A sparse bipartite ordering lemma

The forest lemma used above has a slightly wider form. Let $G$ be any bipartite graph on ranks $1,\ldots,t$ with at most $t$ edges. Every tree $F$ of order $t+1$ can be assigned the ranks $0,\ldots,t$ increasingly away from 0, with each entire branch at 0 independent in $G$. Cycles are allowed in $G$. This is a sufficient condition that also applies if some rows have more than one missing earlier label.

Let $A,B$ be the color classes, of sizes $a\ge b$. Temporarily root $F$ arbitrarily. As in [the forest proof](probes/HOLES.md), choose a deepest vertex $y$ whose descendant subtree has more than $b$ vertices. In $F-y$ each child component has size at most $b$, and the component toward the temporary root, if any, has size at most $a$. Give $y$ rank 0.

Group whole components into $C,D,E$ as follows. Begin $C$ with a largest component and add components greedily while its size stays at most $a$. If nothing remains then $b=0$ and the assertion follows. Choose any single remaining component as $E$, and put all others in $D$. Writing $c,d,e$ for their sizes, we have
$$
               c\le a,\qquad e\le\min(c,b),\qquad d<b .
$$
Indeed the only possible component larger than $b$ went into $C$, and $e>a-c$ by maximality.

Choose the $a-c$ lowest-degree ranks of $A$. Together they meet at most $d$ ranks of $B$. If they all have degree at most one, this follows from $a-c\le d$, since $e\le b$. Otherwise the $c$ unchosen ranks each have degree at least two, so the chosen ranks see at most $t-2c=d+e-c\le d$ edges.

Use the chosen ranks and $e-(a-c)=b-d$ nonneighbors from $B$ for $E$. What remains of $A$ goes to $C$ and what remains of $B$ to $D$. Each group is independent. Assign the ranks in each group in increasing order with parents before children. This proves the lemma.

## 3. All odd placements are growth orders

Let $m\ge1$. Use $H_{2m+1}$ on labels $0,\ldots,2m$, joining distinct labels summing to less than $2m+1$. Write
$$
             c_j=m-j\quad(1\le j\le m),\qquad
             v_j=m+j\quad(0\le j\le m).
$$
The $c_j$ form a clique and the $v_j$ an independent set. The exterior neighbors of $c_j$ are exactly $v_0,\ldots,v_j$.

**Every** embedding of $S(U)$, for an arbitrary tree $U$ of order $m+1$, places the originals at the $v_j$. Indeed the centers cover every edge, and a size-$m$ cover of $S(U)$ must be exactly its subdivision vertices, by [the cover observation](probes/README.md). Alternatively deleting any original leaves a perfect matching, obtained by rooting $U$ there and pairing every subdivision vertex with its child. Deleting a clique label from the host would make such a matching impossible.

Now $c_1,\ldots,c_j$ represent $j$ distinct edges of $U$ on its first $j+1$ originals. This is a forest with $j$ edges and hence a tree on all $j+1$. It follows that $c_j$ represents precisely an edge from $v_j$ to some $v_{p_j}$ with $0\le p_j<j$. Conversely every such growth order gives a placement.

In the state of [the online algorithm](probes/HOLES.md) with no previous exception, the lists have no gaps, giving exactly this half-complete graph. Its hub is $v_0$ and its row choices are forced to be $v_j$. The construction above describes **all** the possible first placements. In every one, $c_1$ can become the next hub. Thus the same guarantee applies starting from any first placement, with the later choices made by the algorithm.

## 4. The exact cost in breaks of nesting

After taking $S(U)$, the clique is unchanged and the remaining exterior neighborhoods are
$$
                  A_j=\{v_0,\ldots,v_{j-1}\}\setminus\{v_{p_j}\}.
$$
Call the transition from $j$ to $j+1$ a break if $A_j$ is not a subset of $A_{j+1}$. This is exactly the condition $p_{j+1}\notin\{p_j,j\}$.

Without breaks, these sets of sizes $0,1,\ldots,m-1$ identify the residual with $H_{2m-1}$ and two spare isolates. Indeed use $c_1$ as an exterior label and list the other exterior labels in the order in which they enter the sets. Conversely, in a half-complete graph the neighbors of any two vertices outside the pair are comparable by inclusion. This remains true after adding isolates. A break violates comparability at $c_j,c_{j+1}$.

**Theorem.** Delete the leaves of $U$ once and let $\ell$ count the vertices of degree one in the resulting core. The minimum number of breaks over all placements is
$$
                              \max(0,\ell-2).
$$
In particular strict removal holds exactly when $U$ is a caterpillar, including the cases of a single vertex or empty core.

To see the lower bound, root $U$ at its first original. In a run with no break the sequence of parents stays put or advances to the child just added. It lies along one path directed away from the root. Every core vertex occurs as a parent. Of the $\ell$ leaves of the core, all but at most one are terminal in the rooted core. The exception can only be the vertex where one enters the core from the root, including when that vertex is itself the root. Each run can visit at most one such terminal vertex. Thus at least $\ell-1$ runs are needed.

For the upper bound, an empty or one-vertex core is immediate. Otherwise root at a leaf of the core. At each core vertex introduce all its children in one block. If it has a core child, introduce one such child last, and process its block immediately next. After that subtree, process any pending core children recursively in the same fashion. Only blocks ending at a terminal core vertex can be followed by a break. There are $\ell-1$ terminal core vertices and the last one has no following block. This proves the formula.

At order 19, the 106 underlying shapes of order ten split into **72, 30 and 4** requiring zero, one and two breaks respectively.

## Replay

Run `python3 -IB subdivision.py`. The [checker](subdivision.py) enumerates every parent word through $m=9$, compares the minimum cost by free tree shape with the core formula and tests strict removal using the [general recognition algorithm](chain.py). It checks the sparse lemma on all bipartite graphs with at most as many edges as vertices through five numbered vertices. For even orders through 14, it tries every list with at most one missing predecessor per row against every tree shape and every marked original vertex, then checks the physical placement and peels the remaining stars. At order 14 alone this tests 55,440 marked placements. A repeated label and a missing direct edge must both be rejected.

These finite checks supplement the arguments at arbitrary order. They do not imply universality for choices outside the stated families.
