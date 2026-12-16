# Why the two largest trees cannot always share a side

The [join at order 16](joint.md) leaves an 82-edge graph on the other side of $K_{18}$. It fails for **a path of order 18 together with any of 47 shapes of order 17**, regardless of the smaller trees assigned to that side. A counting argument gives the exact failures of one necessary test. There is a more general obstruction to making this change of orders.

## No fixed host, even with freedom to redistribute the edges

**Claim.** For every $n\ge7$, no graph on $n$ vertices with exactly the required edge count can accommodate every sequence of trees of orders

$$
                         n,\ n-1,\ n-4,\ n-6,\ \ldots
$$

down to 2 or 3.

Request stars at the two largest orders. The spanning star exhausts its center. The second star must cover all remaining labels, so its center too is universal in the original graph.

Now request paths at every order. Their maximum degrees sum to $n-1$, so both universal vertices must receive the maximum degree from **every** path. For odd $n$ the three-vertex path has only one internal vertex. For even $n$ the single edge must join the universal vertices, and these same vertices must be the two internal vertices of the four-vertex path, requiring the edge again. This proves the claim.

The obstruction concerns one fixed assignment of orders to one fixed host. It leaves room for [choosing a split after seeing the trees](exchange.md).

## Which edge can cross the split?

Use [Fishburn's parity split](https://doi.org/10.1002/jgt.3190070309) with $H_k$ on labels $0,\ldots,k-1$, joining distinct labels summing to less than $k$. Its complement is a reversed copy of $H_{k-1}$ and an isolate. Exchange the requests of orders $n-1$ and $n-2$ and give $H_n$ any one additional edge $e$ from its complement. This gives the correct number of edges on each side. Set

$$
                         u=\lfloor(n-3)/2\rfloor .
$$

Write $M_s(G)$ for the maximum number of distinct edges meeting at least one of at most $s$ chosen vertices of $G$. This is the unweighted objective in [maximum $k$-vertex cover](https://arxiv.org/abs/1810.03792). For a partition of the edges of $G$ into the requested trees, counting at a maximizing set gives

$$
                       M_s(G)\le\sum_T M_s(T).                 \tag{1}
$$

**Claim.** All inequalities (1) on both sides hold for every choice of trees if and only if both endpoints of $e$ have labels at least $u$.

Indeed, every $k$-vertex tree satisfies $M_s(T)\ge\min(2s,k-1)$, with equality for a path. The smaller color class has size $b\le k/2$ and meets all edges exactly once. Use the whole class if $b\le s$. Otherwise its $s$ largest degrees sum to at least $s(k-1)/b\ge2s-s/b>2s-1$. A path has maximum degree two, proving equality.

For $1\le s\le\lfloor k/2\rfloor$ we have $M_s(H_k)=s(k-s)$. Replacing a chosen label by a smaller unused one cannot reduce coverage because its neighbors outside the pair include those of the larger label. On the first $s$ labels sum $k-1-i$ for $0\le i<s$ and subtract the $\binom{s}{2}$ edges counted twice. For $s<\lfloor k/2\rfloor$ this maximizing set is **unique**. Every other size-$s$ set can be shifted down to $\{0,\ldots,s-2,s\}$, which loses one edge since both sets induce cliques. For larger $s$ than half the order all edges are covered.

On each original half $H_k$ the sum of the path bounds $\min(2s,j-1)$ over its parity orders $j=k,k-2,\ldots$ is exactly $M_s(H_k)$, by summing the progression. For $1\le s\le u$ the exchange does not change either sum. The side losing an edge automatically passes. On the side gaining one, coverage increases precisely when the new edge meets the unique maximizing set of $H_n$. Avoiding every such set means avoiding the first $u$ labels. For $s>u$ the path sum on the gaining side increases by one, enough for the added edge. On the other side the new sum is the entire new edge count. This proves the claim.

At order 18 the surviving transfers number $\binom{11}{2}-4=51$ out of 72, since just four edges of $H_{18}$ lie entirely on labels 7 through 17. All 51 fail the two-star requirement above.

## The exact sequences detected by the test

Suppose $e$ meets the first $u$ labels. A full subdivision means replacing every edge of a tree by a two-edge path with a fresh middle vertex. Some inequality (1) fails **precisely** for the following choices, with all lower orders unrestricted.

| Order | Tree of order $n$ | Tree of order $n-1$ |
|---|---|---|
| $2m$ | Path | Full subdivision of an $m$-vertex tree |
| $2m+1$ | Full subdivision of an $(m+1)$-vertex tree | Any tree with a perfect matching |

To see the strict margins for $1\le s\le u$, consider the smaller color class of each of the two trees. If its average degree exceeds two, taking its largest degrees gives $M_s>2s$, using the whole class if necessary. Otherwise the following cases suffice.

* In an even-order tree on $2b$ vertices the classes must be balanced. For $s\le b-2$ we have $M_s>2s$ unless the tree is a path. Choose a class containing a vertex of degree at least three. If the $s$ largest degrees sum to at most $2s$, every remaining degree is at most one. This accounts for at most $b+s\le2b-2$ edges, a contradiction.
* For an even-order tree at $s=b-1$, $M_s=2s$ precisely when there is a perfect matching. A perfect matching forces at least one missed edge. Otherwise all edges can be covered by $b-1$ vertices. Indeed in any forest one can recursively put a leaf edge in a matching and its nonleaf endpoint in a cover, then delete both endpoints. Either endpoint works in a single-edge component. This gives equal sizes for a matching and a cover.
* In an odd-order tree on $2b+1$ vertices the smaller class now has size $b$ and average degree two. If any degree there exceeds two, the same top-degree argument gives strictness for $s\le b-1$ since $b+s<2b$. Otherwise suppressing those $b$ degree-two vertices gives a tree on $b+1$ vertices. For this full subdivision $M_{b-1}=2b-2$. Indeed deleting **any one edge** still leaves a matching of size $b$. Root the original tree at the original endpoint of the deleted edge. Match every subdivision vertex to the farther of its two original neighbors. Hence $b-1$ vertices must miss at least two edges.

Outside the table at least one strict margin pays for the extra edge at every $s\le u$. In the table both largest trees attain $2u$ at $s=u$ and every lower tree has a color class of size at most $u$, so the path sum is attained. The first $u$ host labels meet one more edge, proving failure.

For $n=18$ and $e=\{1,17\}$ these numbers are 77 and 78. The 47 free trees of order nine give 47 distinct full subdivisions, since the smaller color class identifies precisely the vertices to suppress.

Run `python3 -IB exchange.py` here. The [check](exchange.py) counts the subdivisions and tests admissible transfers at order 18 by counting covered edges on all subsets. At orders 7 through 10 it compares the table against every transferred edge and every pair of largest trees, taking paths at the smaller orders.

## Why the star moves are forced in every universal parity host

The same count explains a useful restriction on [searching for smaller hosts](discovery.md). Let $G$ have exactly the required edge count for orders $k,k-2,\ldots$, ending at 2 or 3. Allow any number of host vertices. Assume the all-star sequence packs. Then the following are equivalent.

1. The incidence inequalities (1) hold for the all-path sequence.
2. In a packing of the stars, removing them from largest to smallest leaves each removed center isolated. In fact this holds for every such packing.

Take the first $s$ stars, where $1\le s\le\lfloor k/2\rfloor$. Their centers meet at least $s(k-s)$ edges, the exact sum in (1) for the paths. Since this bound increases strictly up to $\lfloor k/2\rfloor$, the centers are distinct. No smaller star can meet any of these centers, since that would add a further edge. This proves the forward implication.

Conversely, induct on the number of stars in a packing as in 2. For $s\ge\lfloor k/2\rfloor$ the path bound is the entire edge count. For smaller positive $s$, a set containing the first center covers at most
$$
                   k-1+(s-1)(k-1-s)=s(k-s)
$$
edges, using induction on the residual graph. A set avoiding the center covers at most
$$
                     s+s(k-2-s)=s(k-1-s)
$$
edges. Thus the test holds and for $k\ge3$ the first center is the unique vertex of degree $k-1$. For $k=3$ uniqueness follows directly from the two-edge star.

In particular, if $G$ handles **every** sequence of the given parity orders, the largest star has a fixed edge set whenever requested. Removing it therefore leaves a graph that handles **every** sequence of the remaining orders. This justifies generating candidates by adding a star with its center outside the support of a universal smaller graph. The lemma does not force that center to be adjacent to the smaller star centers, and it gives no analogous fixed residual for an arbitrary largest tree.

There is also an exact rule for a largest **path**. Suppose the stars can be removed as above and the largest request is a $k$-vertex path. Put $s=\lfloor(k-1)/2\rfloor$ and take the first $s$ star centers. They meet $s(k-s)$ edges. In any successful packing the path must use $2s$ of these edges, since all smaller requests together have only $s(k-s)-2s$ edges. Consequently these $s$ centers are pairwise nonadjacent internal vertices along the path. For even $k$ the one edge outside these centers, the final two-vertex star, must also lie in the path.

Conversely, any such path placement can be followed by stars of all remaining orders. It takes exactly two spokes at each of those first $s$ centers, since no edge of the path joins two of them. In even order it also takes the final single edge. The remaining spokes at each center give exactly the smaller stars in succession, again leaving each center isolated on removal. Iterating this observation, any prefix of largest paths that extends to a packing can be kept in place while replacing the entire remaining suffix by stars.

Two terminal constraints survive beyond paths. When $k=2b$ and the largest tree has a perfect matching, the first $b-1$ centers can meet at most $k-2$ of its edges. The last two-vertex star must be used by the largest tree and must belong to its perfect matching. When $k=2b+1$ and the largest tree is a full subdivision, the same first $b-1$ centers miss at least two of its edges by the matching argument above, forcing both edges of the last three-vertex star into that tree.
