# Exactly which branches survive the changed host?

**Proposed characterization for review.** This completes the [necessary condition](changed.md) in the case of at least four hubs with at least two leaves each.

Use distinct labels $0,\ldots,n-1$, let $z=n-2,\ y=n-1$, and let $F_n$ be the ordinary sum host $H_n$ with edge $0z$ replaced by $2z$. Let $B$ have order $n-2$, center degree $d$, and $q\ge4$ hubs carrying $2\le b_1\le\cdots\le b_q$ leaves. The other neighbors of the center are leaves. Put $P=\sum_{i<q}b_i$.

Then $F_n$ contains edge-disjoint copies of $H_{n-2}$ and $B$ **if and only if**
$$
P\le d\qquad\text{or}\qquad P=d+1\text{ and }b_1=2.
$$

The single change can cost an entire boundary case. For example, take $n=23$, center degree 8 and four hubs with three leaves apiece. There are four more leaves at the center. The two copies [fit in the original host](radial.md) but fail in the new one. This is the smallest such loss among the trees considered here. At equality with $b_1\ge3$ we have $d\ge8$ and at least twelve leaves at the hubs.

## Constructions

**When $P\le d$.** Add two leaves at the center. In the [strict construction](../../../codex-tree-lab-20261216/packing/chain.md#why-every-composition-works), order the parts as $d+1,b_q,\ldots,b_1$. The first part outlasts all but the last of the hubs since $P<d+1$. This puts the center at 0 and reserves a whole $H_{n-2}$. One central leaf is $y$, since it has only the neighbor 0 in the host. Delete it and one other central leaf. The occupied edges now map into $F_n$ by the cycle $0\mapsto1\mapsto2\mapsto0$.

**When $P=d+1$ and $b_1=2$.** Use the ordinary $H_n$ first. Write $W=n-2=2P+b_q$ and $s_j=b_1+\cdots+b_j$. Use reflected [intervals](radial.md#looking-from-the-center), so a pair $[p,r]$ specifies $K=W-p$ and $L=W-r$. These are the original host degree minus one and the degree in the smaller copy respectively.

| Role | Interval |
|---|---|
| Label 0 | $[0,1]$ |
| Label 1, hub of load $b_2$ | $[1,s_2]$ |
| Label 2, hub of load 2 | $[2,3]$ |
| Label 3, reversed | $[3,2]$ |
| Hub $j$ for $3\le j\le q$ | $[s_{j-1},s_j]$ |
| Center | $[s_q,W-2]$ |
| Label $v=n-3$ | $[W-2,W]$ |

All listed starts are distinct. Give the remaining labels $K=L$. The positive intervals cover $[0,W]$ once except for the extra covering of $[2,3]$, cancelled by the reverse interval. Thus the $L$ values give the degree list of $H_{n-2}$ with two isolates. Place that copy using these degrees. Its edges have $L$ sum at least $W$. Only at label 3 did $L$ increase, from $W-3$ to $W-2$. To create a nonedge of the original host would require an unchanged label of value 2. Its sole possible label $v$ is already changed.

Read the difference graph by $p_i+p_j\le W<r_i+r_j$ between nonleaves. The center joins precisely the hubs among the other nonleaves. The hubs do not join one another. Label $v$ joins $0,1,2$, and 0 also joins $y$. All unchanged labels are leaves, with no edges between them. Leave $0v,1v$ unused and replace $0y$ by $2y$. This gives the required tree. In particular $v$ and $y$ are the two leaves at 2, and the load at 1 is $s_2-2=b_2$. Apply the same cycle of labels as before. The edge $2y$ maps to $0y$ and the two edges at $z$ map to $1z,2z$, as required in $F_n$.

## What equality forces in the interval count

We already know $P\le d+1$. To exclude equality with $b_1\ge3$ we need a detail about when the [count for the remaining cells](surplus.md#counting-the-remaining-cells) can be tight. This section records that detail for the two ordinary-host applications below.

Use $s$ extra edges, either 2 or 3. Write $d'$ for the current center degree and $a=d'-1+e$ for its interval length, where $e$ counts extra edges at the center. We will have $a\ge s+1$. Use $\lambda=s$ unless one extra edge has been [left out of the count](changed.md#the-full-bound), in which case $\lambda=s-1$. This left-out edge is between outer labels and cannot contribute a gap cell or a cell after $h$.

Suppose the current largest load $M\ge2$ attains the lower bound
$$
M=W-2d'-2\lambda+2.
$$
Use the earlier notation $I=[\ell,h]$, $J=[m,k]$, $a=k-m$, $D$ the labels reaching beyond $h$, and $T$ the number of extra edges meeting $D$. We have $m+e\le\lambda$. The gap is positive, since otherwise the bound would be nonpositive. For its length $g$ we have
$$
M=g+2m+2e-2\lambda.
$$

As in the count, $f$ is gap coverage by outer labels and $r$ counts incidences at hubs of the extra edges away from $D$ and the center. Set $\beta=1$ if a positive interval in reflected orientation starts at $k$ at an outer label joined by an extra edge to the center, and 0 otherwise. The bound $f+r\le2(\lambda-e-T)+\beta$ with $T\ge m$ gives $f<g$. Choose a hub $X$ reaching furthest into the gap. Write $\gamma=k-p_X$ and let $\rho$ count its edges to $D$ that are extra edges. Then
$$
M\ \ge\ g-f+\gamma-r-\rho
\ \ge\ M+2(T-m)+\gamma-\rho-\beta .
$$
The last two terms combined with $\gamma$ are nonnegative. If $\rho>0$, the earlier estimate at its neighbor $v\in D$ even gives
$$
\gamma\ge a+1-E(v)\ge a-s+\rho+\beta>\rho+\beta,
$$
where $E(v)$ counts incident extra edges. This is impossible. Equality therefore forces all the following.

1. $T=m$ and the cells after $h$ are covered exactly once. Each uses a distinct extra edge meeting $D$.
2. $\rho=0$ and $\gamma=\beta\le1$. The orientation must be reflected, since either the exceptional start occurs or $X$ starts at $k$. Thus $p_X\ge k-1$.
3. Every counted extra edge avoiding $D$ and the center spends both incidences on the count. A hub endpoint must be $X$, because all $r$ incidences are needed there. An outer endpoint must contribute a gap unit. Indeed $f+r=2(\lambda-e-T)+\beta$ and at most $\beta$ of those gap units can come from any other edges.

We only use the third observation to rule out incidences that could not possibly contribute. The reserved edge in the case $\lambda=s-1$ is excluded throughout.

## Excluding the last case

Suppose $P=d+1$ with $b_1\ge3$. Then $d\ge8$ and $W=2d+2+b_q$.

**An exceptional edge is unused.** The three exceptional edges of $F_n$ are $0y,1z,2z$. If any is unused, permute the low labels $0,1,2$ into the ordinary host. If $0y$ was used, keep its labels and send the one possible used edge at $z$ to $1z$. Otherwise leave $0y$ unused in the ordinary host. These choices are possible since the three low labels are interchangeable away from $y,z$.

Apply the tight count with $s=\lambda=2$ and $d'=d$. In reflected orientation label 0 has start 0. It can be neither the center nor the hub $X$ of the count, since $k-1\ge6$. Its interval cannot reach $h$, since it starts at 0, has length at most $b_q+2$ as a hub or at most two as an outer label, and $h=W-m\ge W-2$. If it is outer, it cannot pay for a gap cell.

The edge $0y$ cannot be unused. It would be an extra edge with an outer endpoint $y$ of zero interval length and no endpoint in $D$ or at the center. Thus $0z$ is unused. This edge must meet $D$ by observation 3, since 0 could not pay for it and $z$ has degree at most two. Therefore $z$ reaches beyond $h$. Its only possible positive interval is $[W-1,W]$ since its $K$ value is 1, so $z$ is omitted from the smaller copy. The edge $1z$ must be in $B$, as two extra edges at $z$ would overspend its one cell after $h$.

If $0y$ belongs to the smaller copy, the other omitted label besides $z$ has $K\ge2$ and interval ending at $W$. It would double the last cell, contrary to observation 1. So $0y$ belongs to $B$. Labels 0 and 1 are both hubs, since neither is the center and $y,z$ are leaves. Their intervals start at 0 and 1. They have lengths at least four and three respectively, counting the extra edge $0z$. This gives at least three doubled cells when only two are possible.

**All three exceptional edges are used.** Follow the [reduction to three extra edges](changed.md#the-full-bound). Delete leaf $y$ from $B$ and send the universal vertex of the smaller copy to label 0. Now $y$ had parent 2 under the new names. The new label 0 has interval $[0,1]$ in reflected orientation. In the ordinary host one of the three extra edges is $0y$.

If the former parent 2 is the center, $d'=d-1$ and the largest load meets the tight bound with $s=\lambda=3$. This forces reflected orientation. But then the center starts at 2, impossible since $h\ge W-3$ and $a\le d+1$.

If the former parent is a hub, write $P'$ for the new sum excluding the largest load. The earlier reduction gives $P'\le d$ by leaving $0y$ out of the count. As only one leaf has gone, $P'=d$. Thus $d'=d$, the largest load remains $b_q$ and the tight count applies with $s=3,\ \lambda=2$. In particular $m\le2$, $k\le d+1$ and every hub ends at or before
$$
k+b_q+2\le W-d+1<W-1.
$$
Here only the two unreserved extra edges can increase a hub length.

The edge $0z$ belongs to the smaller copy since $z$ belongs to it and 0 is universal. Consider $1z$.

* If it belongs to the reduced tree, 1 is another hub. Its interval starts at 1 with length at least three. The hub at 2 has length at least two. They double the cell ending at 4. Its [forbidden interior point](radial.md#looking-from-the-center) in reflected orientation is $W-3$, which lies strictly inside the center interval since $m\le2$ and $a\ge7$.
* If it belongs to the smaller copy, $z$ has degree two there. Its other neighbor 1 has degree $W-2$ there, since in a half-complete graph the two neighbors of the degree-two vertex have the two highest degrees. The interval at 1 is $[1,2]$. Let $o$ be the omitted label besides $y$ and let $w$ be the degree-one label of the smaller copy. Both have original $K$ at least two, since neither is $y$ or $z$. Their intervals end at $W$ and $W-1$ with lengths at least two and one respectively. Hence $m=0$. If $m=1$, the first interval alone needs at least two extra edges at $D$, since its label is neither a hub nor the center. If $m=2$, the two intervals overlap beyond $h$. Both alternatives contradict observation 1. Now $w$ is an outer label since it ends at $W-1$ and the center ends at $W$. The edge $1w$ is in the difference, since $w$ is joined only to 0 in the smaller copy. It must be extra as both ends are outer. It avoids the center and the empty $D$, yet the endpoint 1 cannot pay for a gap unit. This contradicts observation 3.

All cases have been excluded, proving the characterization.

## Replay

Run the [construction checker](changed_tie.py) with Python 3.9 or later.

~~~sh
python3 -IB changed_tie.py
~~~

Through order 35 it checks 1,710 center-first placements and 341 boundary placements by constructing the actual smaller host and tree. It identifies the first extra exclusion from the formula. The separate [direct comparison through 19](changed.md#direct-finite-comparison) does not depend on either construction.

To check the first extra exclusion directly, run [the targeted search](changed_23.js) with Node.js.

~~~sh
node changed_23.js
~~~

This counts pairs of edge sets on the labeled host. Each tree has four hubs with three leaves apiece. The center has degree $n-15$.

| Order | Ordinary host | Changed host |
|---:|---:|---:|
| 23 | 39 | 0 |
| 24 | 196 | 56 |
| 25 | 728 | 224 |

Choose the two omitted labels for the smaller copy. Then recursively choose a universal vertex and pendant neighbor in that copy, deleting the edges of its universal star. The last two interchangeable vertices are ordered just once. On leaving the recursion pool a label gets its final degree in the difference. Only two edges may still be discarded, so degrees at most 3 must be leaves or omitted labels of the tree, 4 through 6 must be hubs, and $d$ through $d+2$ must be the center. Reject impossible degrees and missing center–hub edges. Also reject if the degrees already require more than four incidences of discarded edges or if more than two labels are isolated. For every surviving image try every pair of edges to discard and check the target tree directly. No interval argument enters this search.

The all-order characterization is a proof for review.
