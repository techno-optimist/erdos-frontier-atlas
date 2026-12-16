# Which trees leave a smaller half-complete graph?

Research draft for independent review. This concerns a sufficient construction for [Erdős problem 743](https://www.erdosproblems.com/743). The unrestricted conjecture is outside its scope.

Use the half-complete graph $H_k$ on labels $0,\ldots,k-1$, with an edge $ij$ for distinct labels satisfying $i+j<k$. Reversing the labels exchanges this convention with the increasing-degree convention. The complement is $H_{k-1}$ and an isolated vertex, up to relabeling.

Call a tree $T$ of order $k$ **strictly removable** if it can be placed in $H_k$ with residual edges forming a copy of $H_{k-2}$. The two spare labels are isolated in the residual. Write $H_0$ for the empty graph. Strictly removable trees at all orders give a packing in the complete graph by working down the two parities separately. An arbitrary initial segment is also allowed if the corresponding two lower hosts have already been verified for arbitrary trees.

[Fishburn (1983)](https://doi.org/10.1002/jgt.3190070309) introduced this parity strategy and proved removal for several classes, including unimodal triple stars. [Uyar, sections 3–6](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) reports a Lean verification using broader residuals up to order fourteen and includes examples where strict removal fails. The [nested-label approach](https://itsdavis.com/solved-conjectures/results/gyarfas-lehel-nested-label-packing/proof/) poses a different recognition problem about translations of graceful labelings. Here we derive a characterization of the rigid single step. We make no priority claim.

## The test

For $k\ge 3$ delete the original leaves once, leaving a tree $C$ called the core. Each vertex $v$ of the core has positive weight $w_v=d_T(v)-1$. Their total is $W=k-2$. The original tree can be recovered by adding $w_v+1-d_C(v)$ leaves at $v$.

**Theorem.** A tree is strictly removable if and only if some linear order of the weighted core produces all its edges by this rule.

1. Start at the two ends of the order. The total on each side is the weight of its current vertex.
2. While the two current vertices differ, link them. On the side with smaller total, advance one place inward and add the next weight to that total. At a tie advance the left side.
3. Stop when the two positions agree.

The test and the construction of a successful pair of vertex maps both take linear time on adjacency lists in the word RAM model. At most four orders need to be tried.

For example, take two vertices with two leaves each, joined through an intermediate vertex. The weights along the core are $2,1,2$. In any order that would make the middle vertex the center of this three-vertex path, that vertex would have to outlast an endpoint with weight at least 2. Its weight is only 1. This is the seven-vertex obstruction.

## Why the labels form a chain

Set $J_i=d_{H_k}(i)-1$. Thus

$$
 J_i=k-i-1-\mathbf{1}_{2i<k}.
$$

The values decrease from $W$ to 0 in steps of one, repeating just $\lfloor W/2\rfloor$. For $H_{k-2}$ on $k$ labels with two spare isolates the degree multiset is this same list with one $W$ replaced by 0. Indeed the labels $1,\ldots,k-2$ induce a copy of $H_{k-2}$ in $H_k$, and their degrees in this copy are $J_i$.

If $T$ has a strict placement, a leaf at label $i$ leaves residual degree $J_i$. Each vertex of $C$ at label $i$ lowers $J_i$ to $J_i-w_v$. Draw an arrow between those two values. The multiset calculation gives one unit of net outflow at $W$, one unit of net inflow at 0, and balance at all intermediate values. Each arrow descends strictly. Following one path from $W$ must end at 0, after which no arrows remain since a nonempty acyclic directed graph cannot be balanced everywhere. Hence the weights are the successive drops on one chain.

Write the vertices in that order as $v_0,\ldots,v_{t-1}$. Put $S_0=0$ and $S_{j+1}=S_j+w_{v_j}$, so $S_t=W$. Up to swapping the two equal-degree twins in the host, the labels are

$$
 i_j=S_j+\mathbf{1}_{2S_j>W}\qquad(0\le j\le t).
$$

Here $J_{i_j}=W-S_j$, and $i_t=k-1$ is a sentinel. The choice of the smaller index at equality accounts for the tie convention.

Let $f(i_j)=i_{j+1}$ for $j<t$, with $f(i)=i$ at every other label. Take for the residual the pairs

$$
 f(i)+f(j)<k,\qquad i\ne j.
$$

The image of $f$ contains $1,\ldots,k-2$ once each and $k-1$ twice. The two preimages of $k-1$ are isolates. This gives a copy of $H_{k-2}$, lying inside $H_k$ because $f(i)\ge i$. Its degrees are exactly the prescribed residual degrees $J_{f(i)}$.

This residual is forced by those labeled degrees. To see uniqueness, a half-complete graph is built by successively adding isolated or universal vertices. In the above convention one can remove label 0 as a universal vertex, then the last label as an isolate, then repeat. In any graph with the same labeled degrees we can remove those same labels in that same order, forcing all their incident edges. Extra isolates can be removed at the start.

## Why every composition works

Conversely start with **any** positive composition of $W$. Form the labels and $f$ as above. In the difference of the two hosts the vertices outside the chain have degree 1 and those on it have their prescribed degrees $1+w_{v_j}$. Two unchanged labels cannot be joined in the difference. For distinct core indices $a,b$, the edge rule is

$$
 S_a+S_b\le W < S_{a+1}+S_{b+1}.
$$

In fact for distinct partial sums $s,s'$ the corresponding labels sum to less than $k$ exactly when $s+s'\le W$. This follows by considering whether both, one or neither value exceeds $W/2$.

The initial pair $(0,t-1)$ satisfies the rule if $t>1$. At a current pair $(a,b)$ the running totals are $S_{a+1}$ and $W-S_b$. When the left total is smaller or equal, the next pair $(a+1,b)$ still satisfies the inequalities unless the indices meet. Otherwise $(a,b-1)$ does. Each step discards one vertex from the active interval, joined to one vertex still in it. The $t-1$ edges thus form a tree on the core. There are exactly $k-1$ edges in the host difference, since $|E(H_k)|=\lfloor k^2/4\rfloor$. Its $k-t$ leaves account for the remaining $k-t$ edges. This proves the characterization in both directions. The order-two tree is immediate.

For a concrete placement, assign the core labels first. At a moved label $i$ the unchanged neighbors in the removed tree are exactly the unchanged labels in $[k-f(i),k-i)$. Use them for its original leaves. These intervals are disjoint, and their total length is $k-1$. Take the unique preimages of $1,\ldots,k-2$ as the labels of the smaller host.

## How to avoid trying all permutations

If $C$ has at most two vertices, any order works. Otherwise each advance creates a new edge sharing one endpoint with the previous edge. Once a vertex is consumed it never returns. The edges incident to each vertex form one consecutive block. At each transition between successive edges, record their common vertex. After suppressing adjacent repetitions this list visits every vertex of degree at least two in $C$ exactly once. Consecutive records are adjacent, so the vertices of degree at least two in $C$ induce a path, possibly a single vertex. This is the spine of the caterpillar $C$.

Try both spine directions and both assignments of the bipartition of $C$ to left and right. All proposed edges cross the two sides, since the same vertex stays on its own side until consumed and only the final survivor is seen at the meeting. List vertices on each side in their order of introduction. Concatenate the left list with the reversal of the right list.

For each spine vertex in order, append it to its own side and append its pendant core neighbors to the opposite side. This is the required order of introduction, up to permutations of those pendants. Indeed the first edge of a new block joins the previous spine vertex to the current one. The block then visits the pendants and ends with the edge to the next spine vertex. At the initial block there is no previous spine vertex, and at the final block there is no next one.

In a nonfinal block the opposite side must consume all the pendants before the spine vertex advances. The comparison at the last pendant suffices, because the weights are positive. Changing the order of pendants keeps that comparison and the subsequent cumulative totals unchanged. In the final block only the pendants before the last edge must be consumed. Putting a heaviest pendant last minimizes their total and preserves feasibility, including the tie convention. This argument also covers a one-vertex spine.

Thus a fixed arbitrary order of each block with a heaviest pendant last in the final block suffices. Run the test on each candidate and compare the resulting core to the input. Each candidate can be checked by comparing its edges with the original core edges directed away from an arbitrary root, using one parent comparison in each direction per edge. [The reference implementation](chain.py) uses sets instead for the comparison.

## Two consequences

**Diameter at most four.** Suppose the tree has a central vertex $x$ with $q\ge2$ nonleaf neighbors, each carrying $p_i\ge1$ leaves. Additional leaves at $x$ are allowed. Arrange the $p_i$ in increasing order. The exact test becomes

$$
 p_1+\cdots+p_{q-1}\le d_T(x)-1.
$$

The core is a star. One can put $x$ on the right to let the pendants win ties, and reserve the largest load for the last edge. If the inequality fails even this best choice cannot work.

**A limitation of removing the two largest trees together.** Consider asking to leave copies of $H_{n-2}$ and $H_{n-3}$ after removing the two largest trees in $K_n$, with those copies allowed to overlap in vertices. If $T_n$ is a star, all remaining edges are in a $K_{n-1}$. Fix the copy of $H_{n-2}$ in that clique. Its complement is $H_{n-1}$, so the proposed split works precisely when $T_{n-1}$ is strictly removable. Taking two hubs with at least two leaves apiece joined through a single degree-two vertex therefore blocks this split for every $n\ge8$. With all other trees stars the original packing still exists. After removing the largest star, the one nonstar case is covered by the [Gyárfás–Lehel theorem](https://www.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf).

## Checks

Run `python3 -IB chain_check.py` from this directory. For each order through 15 this compares the entire accepted set with an independent direct injection search for $H_{k-2}$ in $H_k$, without using the chain theorem or quotienting by twin swaps. Every positive map is checked on its actual edge sets. Two damaged maps must be rejected. The counts for orders 2 through 15 are

```text
1  1  2  3  6  10  20  38  76  150  299  600  1199  2407
```

The last count agrees with Uyar's order-15 strict step. [The growth calculation](chain_count.md) explains how fast the class grows.
