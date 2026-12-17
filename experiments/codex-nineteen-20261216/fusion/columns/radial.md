# How much room can an intact smaller half leave?

**Proposed characterization, for independent review.** Write $H_n$ for the graph on labels $0,\ldots,n-1$ whose edges join distinct labels of sum below $n$. Let $B$ be a tree on $n-2$ vertices with a center $u$ of degree $d$. It has $q\ge3$ neighbors called hubs with $b_1\le\cdots\le b_q$ leaves each, all $b_i\ge1$. The remaining $d-q$ neighbors of $u$ are leaves.

There are edge-disjoint copies of $B$ and $H_{n-2}$ in $H_n$ **if and only if**

$$
\boxed{\displaystyle b_1+\cdots+b_{q-1}\le d+1.}
$$

Their vertices may overlap freely. There is no requirement at all on the two unused edges.

This gives a barrier for order 19. Suppose we want the seventeen-tree $B$ in $H_{19}$ while reserving a whole $H_{17}$ for a shortened spanning tree and the smaller odd requests. Of 166 possible $B$ here, 40 make this impossible. In particular **four branches of three leaves** need $9\le5$. Changing the two attachments anywhere in the host cannot fix this. A different intermediate graph or a change to the parity split is still possible. See [a direct packing for a particular pair](../../adaptive/README.md) and [an exchange that reuses a donor](README.md).

## Sufficiency

Add two leaves to the center. The new tree of order $n$ has central degree $d+2$. The [strict removal criterion for diameter four](../../../codex-tree-lab-20261216/packing/chain.md#two-consequences) gives a placement leaving $H_{n-2}$ exactly when the displayed inequality holds. Delete the two added leaves. This direction does not require $q\ge3$.

## The degree intervals

For the converse, fix the smaller copy with two spare labels as isolates. Let $C$ be the difference between the two hosts. It has $n-1$ edges, namely $B$ and two extra edges. Set $W=n-2$, and at every host label $v$ put

$$
K_v=\deg_{H_n}(v)-1,\qquad L_v=\deg_{H_{n-2}}(v).
$$

Here the second degree is in the chosen copy. The larger host joins $v,w$ exactly when $K_v+K_w\ge W$ and the smaller when $L_v+L_w\ge W$, for distinct labels. Indeed $K_i=n-1-i-\mathbf1_{2i<n}$, and the same formula for the smaller host, adding one to recover its degree, gives the second test. In particular

$$
\deg_C(v)-1=K_v-L_v.
$$

For each nonleaf of $C$ (degree at least two), draw the interval $[L_v,K_v]$. Its length counts **unit cells**, with shared boundary points costing nothing. A leaf has zero length. An isolated label gives an interval in reverse, with $L_v=K_v+1$. Only the two labels omitted by $B$ can be isolated.

Every unit cell of $[0,W]$ is covered, at most two cells are covered twice, and none is covered three times. To see this, the $K$ values are $0,\ldots,W$ with $\lfloor W/2\rfloor$ repeated. The $L$ values replace one $W$ by a zero. Counting values at least $j$ gives a net excess of one across $[j-1,j]$. Thus every extra covering comes from an isolated label with $K=j-1,L=j$. Two such labels at the same cell are impossible, since $j-1$ and $j$ cannot both be repeated values.

There is one more constraint. **If the cell ending at $j$ is doubled, no positive interval contains $W-j$ in its interior.** Otherwise its label would be joined to the corresponding isolated label in the larger host but not the smaller. Indeed $K_v>W-j$ and $L_v<W-j$ give the two required comparisons with $j-1$ and $j$ respectively.

## Looking from the center

We may reflect all intervals in the midpoint of $[0,W]$. Use the original orientation $(+)$ if the center interval lies at least as far right as its reflection. Otherwise use the reflected orientation $(-)$. Write $[p_v,r_v]$ for each resulting positive interval. For nonleaves the edge rule in $C$, and the forbidden interior point when cell $[j-1,j]$ is doubled, are as follows.

| Orientation | Edge in $C$ | Forbidden point |
|---|---|---|
| $+$ | $p_v+p_w<W\le r_v+r_w$ | $W-j$ |
| $-$ | $p_v+p_w\le W<r_v+r_w$ | $W-j+1$ |

Let $e$ count the extra edges at $u$. Its interval $I$ and the reflected interval $J$ have length $a=d-1+e\ge2$. Write

$$
I=[\ell,h],\quad J=[m,k],\quad
h=W-m,\quad k=W-\ell=m+a,\quad
\delta=\ell-m=h-k\ge0.
$$

Every hub $v$ is adjacent to $u$, so

| Orientation | Required endpoints |
|---|---|
| $+$ | $r_v\ge m,\quad p_v<k$ |
| $-$ | $r_v>m,\quad p_v\le k$ |

The distinction at equality matters. An interval can touch an end of $J$ without sharing a cell with it.

**Claim.** We have $\delta>0$, and no hub reaches beyond $h$.

If $\delta=0$ we are in orientation $+$ and $I=J$. A hub ending at $m$ is unique if present, since $m<\lfloor W/2\rfloor$. Every other hub must share at least one cell with $I$. Only the final cell can be shared. For any other cell in $I$ ending at $j$, the forbidden point $W-j$ is inside $I$. So there are at most two hubs, a contradiction.

Suppose now a hub $X$ has $r_X>h$. It shares

$$
c=\min(a,h-p_X)
$$

cells with $I$. This is positive since $p_X\le k<h$, and it is at most two.

* **If $c=2$**, the other hubs can share no cells with $I$, with $X$ or with each other. Since they start at or before $k<h$, they must end at or before $\min(\ell,p_X)$. This bound is at most $m+1$ in orientation $+$ and $m+2$ in orientation $-$. Indeed for $a=2$ use $p_X<k$ or $p_X\le k$ respectively. Otherwise $p_X=h-2$ forces $\delta\le1$ or $\delta\le2$ respectively. Take two other hubs in interval order. The earlier must end at least at $m$ or $m+1$ respectively, so the later has length at most one.
* **If $c=1$**, necessarily we are in orientation $-$, with $\delta=1$ and $p_X=k=h-1$. Other hubs cannot share the last cell of $I$, which is already doubled. No earlier cell of $I$ can be doubled either, since for $\ell<j\le k$ the forbidden point $W-j+1$ is inside $I$. Thus every other hub ends at $\ell=m+1$, using $r_v>m$. Two such intervals share their last cell. At least one has length one, or they would share another cell as well.

In each case there is a hub $Y$ of length one ending at or before $\ell$. Then $p_X+p_Y<k+\ell=W$ and $r_X+r_Y>h+m=W$. The edge $XY$ belongs to $C$. The two edges of $B$ or more at $Y$ are already its entire degree in $C$, and none goes to another hub. This contradiction proves the claim.

## Paying for the two ends

Call all labels other than the center and hubs **outer labels**. A positive interval at such a label has length at most its number of incident extra edges, hence at most two. By the claim, only outer labels can cover the $m$ cells after $h$. Let $D$ be the set of those that cover any. For $v\in D$ we have $p_v\ge h-1$. Thus $D$ has no internal edge in $C$, since

$$
2(h-1)-W=a+\delta-2>0.
$$

In particular $m+e\le2$. Indeed each cell after $h$ needs an incidence of an extra edge at a member of $D$. An extra edge joining the center to such a member cannot pay for one of these cells. Its outer endpoint would have to start at or before $k<h$, using at least one unit outside the cells after $h$. Thus we can charge all $m$ units to distinct extra edges away from the center.

We want

$$
b_q\ge W-2d-2,
$$

which is the proposed inequality because $W=d+1+\sum_i b_i$. If $I$ and $J$ meet or touch, we have $W\le2m+2a\le2d+2$, which suffices.

Suppose then that $J$ and $I$ have a gap of $g=W-2m-2a>0$ cells, from $k$ to $\ell$. The required lower bound becomes

$$
b_q\ge g+2m+2e-4.
$$

No member of $D$ is adjacent to the center now, since $h-1>k$. Let $t$ count the extra edges meeting $D$, so $t\ge m$. Let $f$ count the cells of the gap covered by outer labels, with multiplicity.

### A boundary case

If some $v\in D$ has $p_v=h-1$, its interval has length two and covers just one cell after $h$. Both extra edges meet $v$, so $D=\{v\}$, $m=1$ and $e=0$. Any nonleaf neighbor $w$ of $v$ has $p_w\le m+1$ by the edge rule. If $w$ is an outer label, its interval has length at most one since at most one extra edge can join it to $v$. It ends at or before $m+2\le k$. Thus $f=0$.

Every hub starts at or before $k$, and some hub must reach the end of the gap. Its interval has length at least $g$, at most one unit of which comes from an extra edge. So $b_q\ge g-1$, more than the required $g-2$.

### The remaining case

Every $v\in D$ has $p_v\ge h$. Any nonleaf neighbor $w$ of $v$ then has $p_w\le m$. If $w$ is an outer label, its interval ends at or before $m+2\le k$. It contributes nothing to $f$.

Let $r$ count incidences at hubs of the $2-e-t$ extra edges avoiding both the center and $D$. For an outer label joined by an extra edge to the center, its interval starts at or before $k$. If the interval is positive and starts before $k$, it spends at least one unit outside the gap, paying for that incidence. The only possible exception is in orientation $-$, if the interval starts exactly at $k$. There is at most one positive interval starting there in this orientation. Its original $K$ value must be $W-k=\ell>W/2$, which is unique. Write $\beta=1$ if this exception occurs at an outer label joined to the center, and 0 otherwise. Thus

$$
f+r\le 2(2-e-t)+\beta.
$$

Each gap unit at an outer label has been charged to one of its own incidences on the remaining edges, apart from the possible single exception. The hub incidences on those edges are separate.

If $f\ge g$, the required bound is immediate. For $\beta=0$ use $f\le4-2e-2t$ and $t\ge m$. For $\beta=1$ use also $b_q\ge1$.

Otherwise a hub $X$ reaches at least $g-f$ units into the gap, since all hub intervals start at or before $k$. Let $\rho$ count extra edges from $X$ to $D$. This hub's interval includes at least $\rho+\beta$ units at or before $k$.

* If $\rho>0$, we have $p_X\le m$, giving at least $a\ge2$ units. There are only two extra edges and $\beta=1$ uses one away from $D$.
* If $\rho=0$ and $\beta=1$, uniqueness of the start at $k$ forces $p_X<k$.

At most $r+\rho$ units of the interval length are from extra edges at $X$, as it was already adjacent to the center in $B$. It follows that

$$
b_q\ge b_X\ge (g-f)+\rho+\beta-(r+\rho)
          \ge g+2e+2t-4\ge g+2e+2m-4.
$$

This proves necessity.

## Why require three hubs?

Take two hubs carrying four leaves each and join them through a middle vertex with no direct leaves. Here $d=2$ and $4>d+1$. Yet this eleven-tree fits beside $H_{11}$ inside $H_{13}$. In order from 0, map the smaller host to

~~~text
0 2 3 4 6 5 1 8 9 10 11
~~~

Use middle 5, hubs 1 and 7, and leaf sets $\{8,9,10,11\}$ and $\{0,2,3,4\}$ respectively. The extra edges are $0$–$12$ and $1$–$7$.

## Replay

Run the [small check](radial.py) with Python 3.9 or later.

~~~sh
python3 -IB radial.py
~~~

It checks the two-hub exception, the order-19 shape count and explicit constructions for all accepted shapes at that order. At smaller orders it enumerates placements of the smaller host directly and compares the attainable shapes with the inequality. The all-orders argument above is a mathematical proof for review.
