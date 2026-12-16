# A centered path forces a linear number of exchanges

The [five-point collision](rooted-fixed.md) rules out a single fixed partition for the [rooted question](rooted.md). Suppose we can change the partition after seeing every tree and root. Start with the [usual parity split](complete.md) in any labeling. One exchange sends an odd edge to the even side and an even edge to the odd side. How many exchanges might be unavoidable?

**Exact family.** For each $n=2q+1$ with $q\ge1$, root a path of order $n$ at its midpoint. For every smaller order from 2 up take a star rooted at a leaf. The least number of exchanges over **all** rooted packings and labelings is
$$
                              q-1.
$$
This value also holds if we append a center-rooted star at order $2q+2$. In particular no constant budget of exchanges suffices. We obtained this family by looking at the last request missed by two exchanges on nine vertices.

## The positions are forced

Name the vertices $x_1,\ldots,x_n$ so that for $j\ge3$ the star of order $j-1$ has center $x_j$. For the single edge call its nonroot endpoint the center. The [deletion rule](anticipation.md) says we must peel leaves from the path, so every prefix is a subpath. Indeed the star at $x_j$ takes all edges to earlier vertices except the one to its path neighbor.

Write $r=x_k$ for the midpoint. Suppose first that $k\ge3$. The $k-2$ stars at positions 3 through $k$ have used $k-2$ distinct earlier labels as roots. The midpoint itself is already reserved. Thus when $x_{k+1}$ is added, only one of the first $k$ labels is still free for its root. After that the next star has to use $x_{k+1}$, and so on. The consecutive terms of $x_{k+1},\ldots,x_n$ cannot be adjacent in the path, since that edge is excluded from the later star. They have to grow the subpath at alternating ends.

But just before reaching $r$, the first $k-1$ positions are in one arm. The remaining arm lengths are $q-k+1$ and $q$, differing by at least two. Alternation is impossible.

We can therefore name $x_1=r$, interchanging the first two labels if necessary. Now each star at $x_j$ must use $x_{j-1}$ as root, starting at $j=3$. The arms alternate from $x_2$ onward. Conversely this works. The singleton takes $x_n$. Up to reflection the whole order is forced.

## The graph of odd orders

Write $B_i=x_{2i+1}$ for $0\le i\le q$ and $C_i=x_{2i}$ for $1\le i\le q$. The path runs from $C_q$ down the $C$ arm to $C_1$, then through $B_0$ and up the $B$ arm to $B_q$.

The odd graph $F$ has precisely these edges.

* The $C_i$ form a clique.
* The $B_i$ form the path in their index order.
* $C_i$ sees exactly $B_0,\ldots,B_{i-1}$ across the two groups.

Indeed, for every even position the odd star and the path together supply all edges to earlier positions. At $x_2$ the path supplies the single edge. An odd position contributes just the path edge to its predecessor on the same arm.

## An optimal repair

Delete from $F$ the $q-1$ path edges $B_{i-1}B_i$ for $2\le i\le q$. Add instead $C_iB_i$ for $2\le i\le q$. The new graph is $H_{2q+1}$.

To check this, use $B_0,C_2,C_3,\ldots,C_q$ as the ordered clique and $C_1,B_1,\ldots,B_q$ as the independent set. Clique vertex number $i$ sees exactly the first $i+1$ independent vertices. Give it label $q-i$ and give the independent vertices increasing labels $q,\ldots,2q$. Adjacency is exactly the strict sum condition. Reversing the exchanges therefore suffices to realize $F$.

## Why no other labeling does better

Every copy of $H_{2q+1}$ has a vertex cover of size $q$. We show that **any** choice of $q$ vertices in $F$ leaves at least $q-1$ edges uncovered. Each uncovered edge must enter the odd side in a separate exchange.

Let $t$ be the number of selected $B$ vertices. There are then $t$ unselected $C$ vertices. For $t=0$ the entire path is uncovered. For $t=1$ at most two path edges are covered. If the selected vertex is $B_0$ it covers only one. Otherwise the unselected clique vertex has an uncovered edge to $B_0$. Either way at least $q-1$ edges remain.

For $t\ge2$ start by counting $q-2t$ uncovered path edges and $\binom t2$ uncovered clique edges. There are at least two extra edges to count.

* If $B_0$ is unselected, all $t$ remaining clique vertices see it.
* If $B_0$ is selected but $B_1$ is not, the endpoint $B_0$ cost us only one path edge. At least $t-1$ unselected clique vertices see $B_1$.
* If both are selected, the endpoint cost and the double count of $B_0B_1$ give two corrections to the path bound.

The total is at least
$$
            q-2t+\binom t2+2=q-1+\frac{(t-2)(t-3)}2\ge q-1.
$$
For the even extension the spanning star exhausts its center. Deleting it recovers the same forced odd graph with one extra isolate. The cover argument and the construction both allow that isolate.

## Check

Run `python3 -IB rooted_distance.py`. The [script](rooted_distance.py) searches the possible path growth orders and root assignments for small examples, checks the repair edge by edge, and minimizes the number of uncovered edges over all $q$-sets through order 19. The proof above works for all $q$.
