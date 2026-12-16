# Leaving any number of edges unused

**Proposed extension for review.** In the graph $H_n$ of pairs of distinct labels with sum below $n$, reserve an entire copy of $H_{n-2}$. How big a tree with branches of length two still fits?

Let $s\ge2$. Take a tree $B$ of order $n-s$ with center $u$ of degree $d$. Besides its direct leaves it has $q\ge s+1$ neighbors called hubs, carrying $1\le b_1\le\cdots\le b_q$ leaves respectively. Then $H_n$ contains edge-disjoint copies of $H_{n-2}$ and $B$ **if and only if**

$$
\boxed{\displaystyle \sum_{i=1}^{q-1} b_i\le d+s-1 .}
$$

Exactly $s$ edges are unused. This includes [the two-edge test](radial.md). The hub count matters. Even two unused edges can behave differently with [only two hubs](two.md).

The extra case $s=3$ gives an [obstruction after changing the odd host](changed.md). In particular, moving the edge $0$–$17$ to $2$–$17$ still does not fit four branches of three leaves beside an intact $H_{17}$.

## Start with intervals

Sufficiency follows by adding $s$ leaves at $u$ and using [strict removal](../../../codex-tree-lab-20261216/packing/chain.md#two-consequences). For necessity take the difference $C$ between $H_n$ and the smaller copy. It consists of $B$ and $s$ extra edges. Put $W=n-2$. By the vertex count on $B$, our goal is equivalent to

$$
b_q\ge W-2d-2s+2.
$$

Use the [degree intervals](radial.md#the-degree-intervals). At each nonleaf $v$ of $C$, the interval starts at the degree in the smaller copy and ends at the degree in $H_n$ minus one. Its length is $\deg_C(v)-1$. The multiset calculation there applies without change. Every unit cell of $[0,W]$ is covered. A doubled cell comes from a label isolated in $C$. There are now **at most $s$ doubled cells**, and none is tripled.

As [before](radial.md#looking-from-the-center), reflect all intervals if necessary so the center interval $I=[\ell,h]$ is at least as far right as its reflection $J=[m,k]$. Denote the resulting intervals by $[p_v,r_v]$. Let $e$ count the extra edges at the center. Then
$$
a=d-1+e\ge s,\quad k=m+a,\quad \ell=W-k,\quad h=W-m,\quad
\delta=\ell-m=h-k\ge0.
$$

For convenience these are the interval rules. The forbidden point cannot be interior to any interval if the cell ending at $j$ is doubled.

| Orientation | Edge of $C$ between nonleaves | Required at a hub | Forbidden point |
|---|---|---|---|
| Original $(+)$ | $p_v+p_w<W\le r_v+r_w$ | $p_v<k,\ r_v\ge m$ | $W-j$ |
| Reflected $(-)$ | $p_v+p_w\le W<r_v+r_w$ | $p_v\le k,\ r_v>m$ | $W-j+1$ |

The coincidence $\delta=0$ is impossible. Take orientation $+$ in this case. At most one hub ends at $m$, since this original end value is below the repeated value $\lfloor W/2\rfloor$. Every other hub must overlap $I$ in at least one cell. Only the last cell of $I$ can be doubled because of the forbidden point rule. This would allow at most two hubs.

## No hub extends beyond the center

Suppose the furthest right hub $X$ has $r_X>h$. It shares
$$
c=\min(a,h-p_X)
$$
cells with $I$, all doubled, since $p_X\le k<h$.

Every other hub $Y$ starts strictly before $\ell$. Indeed if $\ell\le p_Y$, then its first cell, ending at $j=p_Y+1$, lies in $I$. In orientation $+$ the forbidden point $W-j$ is interior to $I$ unless $j=k$. In orientation $-$ the forbidden point $W-j+1$ is interior unless $j=k+1$. In both exceptions $X$ also covers that cell, giving a triple covering.

Hence $p_X+p_Y<k+\ell=W$ and $r_X+r_Y>h+m=W$. The $q-1$ edges from $X$ to other hubs are all extra edges. This forces $q=s+1$, uses every extra edge, and gives each $Y$ length at least two.

Put $t=\min(\ell,p_X)$, and let $P$ be the earliest start among the $s$ intervals at those other hubs. Their total length is at most

$$
\max(0,t-P)+s-c.
$$

Indeed $I$ and $X$ cover $[t,r_X]$, and no hub extends past $r_X$. Every unit above $t$ and any duplicate below it must use the remaining allowance of $s-c$ doubled cells. Since the total length is at least $2s$, necessarily $P<t$.

Take an interval starting at $P$, of length $L$. In orientation $+$ we have $t-m\le c-1$, because $\ell-m=h-k\le h-p_X-1$ and $p_X-m\le a-1$. Also $P+L\ge m$. In orientation $-$ we have $t-m\le c$ by the weak inequalities, but $P+L\ge m+1$. Thus in either case $t-P\le c-1+L$. This leaves at most $s-1$ units of length for $s-1$ intervals of length at least two. This contradiction proves the assertion.

## Counting the remaining cells

Call all labels except the center and the hubs outer labels. At each label let $E(v)$ be its number of incident extra edges. At an outer label the length of a positive interval is at most $E(v)$. Also
$$
E(v)+E(w)\le s+1\qquad (v\ne w)
$$
since only the edge $vw$ could be counted twice.

Let $D$ be the labels whose intervals reach beyond $h$. All are outer. Each $v\in D$ has $p_v\ge h+1-E(v)$. For two in $D$,
$$
p_v+p_w\ge 2h+2-(s+1)=W+a+\delta+1-s>W.
$$
Thus $D$ has no internal edge in $C$.

There are $m$ cells after $h$. Each needs one incidence of an extra edge at a member of $D$. If such an edge joins the center to that member, the interval there starts at or before $k<h$, so we can spend a unit before $h$ on the center edge first. Thus the $m$ cells cost distinct extra edges away from the center, giving $m+e\le s$. If $I$ and $J$ meet or touch, we have
$$
W\le2m+2a\le2d+2s-2,
$$
as required.

Otherwise there is a positive gap of $g=W-2m-2a$ cells between $J$ and $I$. The goal becomes
$$
b_q\ge g+2m+2e-2s.
$$
No member $v$ of $D$ can be adjacent to the center, since now $h-k=\delta=a+g>s$ and $p_v\ge h+1-s>k$. Write $T$ for the number of extra edges meeting $D$, so $T\ge m$.

**Where can an outer label pay for a gap cell?** A nonleaf neighbor $w$ of $v\in D$ starts at $p_w\le W-p_v\le m-1+E(v)$. If $w$ is outer then
$$
r_w\le m-1+E(v)+E(w)\le m+s\le k.
$$
Thus no outer label meeting $D$ pays for a gap cell. Members of $D$ themselves start beyond the gap, since $h+1-s>\ell$.

An outer label joined by an extra edge to the center also starts at or before $k$ if it has a positive interval. If it starts before $k$, charge its center edge to a unit outside the gap first. A start exactly at $k$ is possible only in orientation $-$. Such a start requires original right endpoint $W-k=\ell>W/2$, which is unique. Write $\beta=1$ if this exception occurs at an outer label adjacent to the center, and 0 otherwise.

Let $f$ be the number of gap cells covered by outer labels, counting multiplicity. Let $r$ count hub incidences on the $s-e-T$ extra edges avoiding both $D$ and the center. We have proved
$$
f+r\le 2(s-e-T)+\beta .
$$
Each gap unit at an outer label is paid for by a separate outer incidence of these remaining edges, with at most the stated exception. If $f\ge g$ the desired bound follows already, since $T\ge m$ and $b_q\ge1$.

**One hub must cover what remains.** Suppose $f<g$. All hubs start at or before $k$, so one hub $X$ reaches at least $g-f$ units into the gap. Let $\rho$ count extra edges from $X$ to $D$. The interval of $X$ includes at least $\rho+\beta$ units at or before $k$.

* If $\rho>0$, choose a neighbor $v\in D$ of $X$. Then $p_X\le m-1+E(v)$. Also $E(v)+\rho+\beta\le s+1$. The edge $vX$ can be counted twice, and the possible exceptional center edge is separate. Hence $k-p_X\ge a+1-E(v)\ge\rho+\beta$.
* If $\rho=0$ and $\beta=1$, uniqueness of the start at $k$ gives $p_X<k$.

At most $r+\rho$ units of this hub's length can come from extra edges, since the center was already its neighbor in $B$. Therefore

$$
b_q\ge (g-f)+\rho+\beta-(r+\rho)
\ge g+2e+2T-2s\ge g+2e+2m-2s.
$$

This proves the claim.

See the [direct finite comparison](changed.md#direct-finite-comparison) for examples with three extra edges.
