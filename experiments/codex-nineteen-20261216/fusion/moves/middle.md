# The two middle vertices need exponentially many choices

The [four moves](../../escape/README.md) use low vertices of a half-complete graph. What happens if we work at its two equal-degree vertices instead? At order 18 we get 128 different changes, **all outside** the range of permutations of the low vertices and spares. Every packing allows at least one. Even allowing many spares, this number of choices is best possible for the two middle vertices.

**Theorem.** Let $k\ge3$. Take $H_{2k}$ and any fixed positive number of isolated vertices. Given a decomposition into trees of orders $2k,2k-2,\ldots,2$, allow each tree to permute the two degree-$k$ vertices and the isolates independently, leaving the other labels fixed. Require the resulting trees to be edge-disjoint. Among lists of graphs up to isomorphism, excluding the original, the smallest list that guarantees an available change for every given decomposition has size

$$
                             2^{k-2}.
$$

The theorem is about these permutations. It leaves open what can be guaranteed by combining them with the [low-row changes](../../escape2/row_limit.md), or by choosing a different initial decomposition for the same trees.

## One direction of the middle edge always works

Put $d=k-1$ and $n=2k$. On labels $0,\ldots,n-1$, join distinct labels whose sum is below $n$. Call $c_j=j-1$ for $1\le j\le d$ the columns and $u_i=n-i$ for $1\le i\le d$ the rows. The columns form a clique and the rows are independent with row $i$ seeing exactly $[i]=\{1,\ldots,i\}$ in the columns. The two remaining vertices $z=d,w=d+1$ see one another and all columns. Call $zw$ the middle edge.

Let $D$ be the owner of $zw$. In $D$ the two ends of this edge have disjoint sets of column neighbors, since a shared neighbor gives a triangle. Choose the end at which $D$ misses column 1, breaking a tie arbitrarily. Call this end $z$, interchanging names if needed. Let $W$ be the set of columns at $z$ belonging to all the other owners together.

In every tree except $D$, transpose $z$ with the same spare vertex. This transfers exactly the edges from $z$ to $W$ onto the spare. The new edges are distinct and no original tree used the spare. All sets $W\subseteq[d]$ containing 1 give the proposed list, with $2^{d-1}$ entries.

The columns still have distinct degrees $n-1,\ldots,n-d$, all above $k$. Outside the columns, $w$ still has degree $k$, and every other degree is smaller since $W$ is nonempty. The original graph and every permutation of just the rows and spares retain two vertices of degree $k$. This proves that the new graphs differ from all those choices.

## One packing for each bipartition

For the lower bound take any unordered bipartition $\{X,Y\}$ of $[d]$, allowing an empty part. Name the parts so that $d\in X$. We construct two trees $A,B$ such that all the other trees avoid $z,w$.

Give $A$ the edge $zw$, the edges from $z$ to $X$ and from $w$ to $Y$, and every edge from $u_i$ to $c_i$. This is a tree on $n$ vertices. For $B$ take the opposite edges from $z$ to $Y$ and from $w$ to $X$. Complete $B$ as follows.

* If $Y$ is empty, attach $u_i$ to $c_{i-1}$ for $2\le i\le d$. This makes a tree on all vertices except $z,u_1$.
* Otherwise choose $t\in Y$. Add $c_dc_t$ to join the two stars of $B$. Attach $u_i$ to $c_{\min(t,i-1)}$ for $2\le i\le d-1$. This makes a tree on all vertices except $u_1,u_d$.

All added edges exist and avoid $A$. The remaining nonisolated graph is $H_{n-4}$.

When $Y$ is empty, the clique $c_1,\ldots,c_d$ remains, and $u_3,\ldots,u_d$ have the first $1,\ldots,d-2$ neighbors respectively. When $Y$ is nonempty, use the following order on the remaining clique of size $d-1$.

$$
             c_1,\ldots,c_{t-1},c_{t+1},\ldots,c_{d-1},c_t.
$$

Each $u_i$ for $3\le i\le d-1$ sees the first $i-2$ members. The new row $c_d$ sees the first $d-2$, since it lost $c_t$. The row $u_d$ sees the first $d-1$. For $d=2$ the new row $c_d$ has size zero and is ignored. These clique and prefix descriptions give the sum rule on $n-4$ labels by placing rows in decreasing order of size after the clique.

Complete the decomposition by stars in this smaller graph. At each step use all edges incident to its first label and discard its first and last labels, leaving the next smaller half-complete graph. Thus each bipartition gives a genuine decomposition with the asserted avoidance.

## Reading the bipartition after any change

Normalize the permutation in $A$ to the identity by a common relabelling. Only the two positions of $B$ at $z,w$ can still affect the union. Its entries $Y$ from $z$, if nonempty, cannot move to $w$ where $A$ already occupies $Y$. Its entries $X$ from $w$ cannot move to $z$ for the same reason. Each nonempty set stays where it is or goes to a spare, with different sets going to different spares.

The columns remain recognizable by their degrees. All noncolumns have degree at most $k$, and there is a unique edge outside the columns, namely $zw$. If its endpoints both see every column, no nonempty set moved and the result is the original graph. Otherwise one endpoint has a proper set of column neighbors. That set is one of $X,Y$. It and its complement recover the unordered bipartition from the unlabelled graph.

Consequently no changed graph can work for two of these decompositions. There are $2^{d-1}$ bipartitions, giving the matching lower bound.

## Check and application

Run `python3 -IB middle.py` in this directory. The [finite check](middle.py) constructs the trees and the literal smaller graph for every bipartition at each even order from 6 through 24. It tries all injections of the two middle labels of $B$ after the normalization, checking recovery on every valid changed result. Two spares suffice for those checks since $B$ can occupy at most two. It also checks recovery on the proposed list. The argument above proves the theorem for all orders.

For $K_{19}$, reverse the even labels by $i\mapsto18-i$ and place the spare at 0. A representative change of the odd host deletes $0$'s edges to $19-j$ for $j\in W$ and adds the edges from $10$ to those same labels. Accepting each of the 128 complements would suffice for arbitrary even requests by the [lower certificate](../../../../certificates/erdos-743-parity/README.md). The theorem supplies the choice of change, leaving the odd packing in those complements to be checked separately.
