# Finding two-tree witnesses

Consider the half-complete host $H_n$ on labels $0,\dots,n-1$, with an edge between distinct labels when their sum is less than $n$. The half-complete approach to the [tree packing problem](https://www.erdosproblems.com/743) goes back to [Fishburn](https://doi.org/10.1002/jgt.3190070309). [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) discusses a two-order search for $H_{15}$. Here is how we searched for witnesses at order seventeen. The search uses heuristics. Only positive witnesses enter a certificate, so verification never depends on finding all embeddings.

## Two orders of removal

Let $R$ be a tree on seventeen vertices and $B$ one on fifteen. Seek an edge partition

$$
H_{17}=R\sqcup B\sqcup U,
$$

where a separate certificate shows that $U$ accepts arbitrary trees of orders $13,11,\ldots,3$. Such a $U$ has $42$ edges. The top tree $R$ and the second tree $B$ use $16$ and $14$ edges respectively.

For a proposed $56$-edge graph $X$, look for copies of $X$ inside $H_{17}$ leaving a tree of order seventeen. Independently, look for copies of certified graphs $U$ inside $X$ leaving a tree of order fifteen. One $X$ certifies the Cartesian product of the two sets of tree types. We first tried $H_{15}$ and graphs near it, including graphs formed by removing two edges and adding two other edges.

One can also remove $B$ first. A $58$-edge graph $Y$ on seventeen vertices then needs to leave an order-fifteen tree in $H_{17}$ and contain some $U$ leaving an order-seventeen tree. Reversing the order targets a different distribution of difficult pairs. One starting point was $H_{15}$ with two extra leaves attached to label zero. Near this graph, the search found useful $Y$ even after many thousands of choices of $X$ had stopped yielding large gains.

If $B$ is a star, its center needs at least fifteen neighbors in $H_{17}$ because $R$ also uses that vertex. Only labels $0$ and $1$ qualify. At center $0$, the edge to $16$ belongs to $R$, leaving fifteen choices of a second unused edge. At center $1$ there are fifteen choices of a single unused edge. These thirty possibilities suffice to enumerate the star column.

## How to sample difficult rows

Write $t=\lfloor n/2\rfloor$. The vertices $n-1,n-2,\ldots,n-t$ form an independent set whose neighborhoods are the nested prefixes of lengths $1,2,\ldots,t$. The other vertices form a clique.

**Prefix criterion.** Given an $n$-vertex tree $T$, an ordered list $v_1,\ldots,v_t$ can map to these independent vertices in that order exactly when the list is independent and for each $r$,

$$
\left|\bigcup_{i\le r}N_T(v_i)\right|\le r.
$$

Necessity follows from the edge condition. For sufficiency, process the list in order. When the next vertex arrives, assign each of its previously unassigned neighbors a different free slot among the first $r$ clique vertices. The displayed inequality guarantees the slots. At the end assign the remaining vertices arbitrarily to the remaining clique slots. Independence of the list and completeness of the clique account for every edge.

One can cache feasible next choices by the set of vertices already selected, since their union of neighborhoods depends only on that set. Sampling among feasible extensions and varying the choices of free slots produces many placements even for trees with very few leaves. For an order-fifteen tree, add two isolates first. When removing this tree first, reject an assignment that leaves a vertex of degree zero, since the order-seventeen tree needs every vertex.

## Sharing a search across many children

The final search groups possible $U$ by a six-vertex cover, its induced graph and the degrees of its six vertices. For each group, label those vertices $0,\ldots,5$. Pad each $U$ to seventeen vertices with isolates. Its remaining eleven vertices form an independent set and their neighborhoods are six-bit masks. Store each possible child as a multiset of eleven masks. A group can include hundreds of distinct children.

Assign to each host vertex one role from each of $R,B,U$, padding $B$ with two isolates. Every choice must give a sum of degrees equal to the host degree. A cover role can occur once. For the independent roles, maintain the children whose mask multiplicities cover all the roles used so far. A bitset intersection performs this update.

In each tree, keep every vertex of degree at least two as a named role. Pool all leaf roles together, and record how many leaf neighbors each named role needs. As roles are assigned, the edges of $U$ and the two trees' edges between named vertices become mandatory. Reject any repeated demand or request for a missing host edge. Each unassigned edge must eventually realize a leaf attachment in at least one tree.

At a complete assignment, the only remaining ambiguity is which tree receives an edge that can be a leaf attachment in either. Choose among those possibilities with the required incident degrees. Each leaf role now has exactly one neighbor in its tree, and each named vertex has its original number of leaf neighbors. Replacing pooled roles by the original leaf labels gives explicit injections. Reconstruct the actual three edge sets and compare their disjoint union with $H_{17}$.

The degree and adjacency checks are search filters. A time limit or a failed search says nothing about the existence of a packing for that pair.

## Where the first two choices were insufficient

The search began with 376,437,089 pairs. One case worth trying by hand has a 17-vertex tree with two vertices of degree eight at distance two, each with seven leaves. Its companion of order fifteen has vertices of degrees eleven and three at distance two, with all the other neighbors leaves. Numbering shapes from zero in the leaf-extension catalogue gives pair $(1307,10)$.

Trying to leave one universal graph from a fixed list missed this pair. We enumerated placements of the larger tree, then of the smaller one on the remaining edges. Priority went to 42-edge graphs for which deleting a degree-twelve vertex gave a known universal graph on the next level. The first retained graph handled 1,266 of the 1,301 shapes at order thirteen by reaching individually verified order-eleven graphs. Four more graphs filled the gaps, adding 32, 1, 1 and 1 choices. This example does not rule out a single better destination elsewhere.

The same idea resolved the last difficult pairs, including the star column. In the search we needed a total of 51 pairs with lists of destinations, and retained single explicit splits for 3,027 other pairs. A greedy pass cut redundant moves from the lists. On replay the rectangle search recovers one of these 3,078 cells as well. The [grouped proof](../../../certificates/erdos-743-parity/PAIRS.md) rechecks all splits, even that overlap, without using shape names or the order in which we searched.

We also tried a larger inventory of 15,817 graphs at order eleven from the [width census](probes/WIDE.md). This helped find candidate witnesses, but made reconstruction more expensive. Changing the lower placements allowed all the last pairs to use just the 3,130 graphs recognized by a stricter test. A few intermediate graphs elsewhere in the proof still need the full continuation rule at order eleven.
