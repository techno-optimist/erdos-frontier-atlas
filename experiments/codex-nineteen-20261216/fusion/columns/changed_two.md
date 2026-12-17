# Exactly two hubs after the edge change

**Proposed characterization for review.** Use labels $0,\ldots,n-1$ with $y=n-1$ and $z=n-2$. In the graph $H_n$ of distinct pairs with sum below $n$, replace $0z$ by $2z$ to obtain $F_n$.

Let $B$ have a center of degree $d\ge2$ with two hubs carrying $1\le b\le c$ leaves, and $d-2$ leaves directly at the center. Put $n=d+b+c+3$. Then $F_n$ contains edge-disjoint copies of $H_{n-2}$ and $B$ **if and only if**
$$
\boxed{b\le d\qquad\text{or}\qquad d=2\qquad\text{or}\qquad c-b\le1.}
$$

Each threshold shifts by one from the [ordinary host](two.md), whose test is $b\le d+1$, $d\le3$ or $c-b\le2$. The first changed-host exclusion occurs at order 16, with $d=3$, $b=4$, $c=6$.

Together with [the case of at least three hubs](changed_all.md) this tests every tree of diameter four. At order 19 the ordinary host accepts 175 of the 215 shapes. The changed host accepts 171. The extra losses, listed by center degree and loads, are

~~~text
3   4 9
3   5 8
4   5 7
5   3 3 5
~~~

These tests require an intact smaller half. Other routes to a tree packing are still possible.

## Constructions

For $b\le d$ use the [center-first construction](changed_tie.md#constructions). It works with two hubs as well.

For $b>d$ use the [degree intervals](radial.md#the-degree-intervals) in the ordinary host. Put $W=n-2=d+b+c+1$. A pair $[L,K]$ means that a label with $K=\deg_{H_n}-1$ has degree $L$ in the smaller copy. Include a reverse interval $[j,j-1]$ for each listed $j$. Keep $L=K$ at all remaining labels. Write $Y,X$ for the hubs and $u$ for the center.

| Case | $Y$ | $X$ | $u$ | Other positive intervals | $j$ |
|---|---|---|---|---|---|
| $d=2$ or $b=c$ | $[0,b+1]$ | $[b+d-1,W-1]$ | $[c+1,c+d]$ | $[W-1,W]$ | $c+d$ |
| $d\ge3$, $c=b+1$ | $[0,b+2]$ | $[b+d,W-1]$ | $[b+1,b+d]$ | $[W-1,W]$, $[0,1]$ | $1,b+2$ |

The first row is the first [ordinary placement](two.md#four-placements). The same endpoint and overlap checks there hold for $b=d+1$ too. In particular the only coincidence of right endpoints occurs at $d=2$, $b=c$ and uses both copies of $b+1$. The discarded edges are $XY$ and $0y$, because $[W-1,W]$ is at 0 and its ordinary leaf is $y$. Relabel $0\mapsto1\mapsto2\mapsto0$ to fit in $F_n$.

In row two, all right endpoints are distinct. The positive intervals cover every cell of $[0,W]$ once except for the two reversed cells, each covered twice. Thus the $L$ list replaces one $W$ by 0 in the $K$ list. Place the smaller copy by these degrees. It joins labels whose $L$ sum is at least $W$. A reverse interval at $j$ could produce a nonedge of $H_n$ with a non-reversed label only at an unchanged value $W-j$. These values $W-1$ and $b+d$ are unique and already changed. The reverse intervals are not adjacent to one another in the smaller copy.

By $K_v+K_w\ge W>L_v+L_w$, the difference contains triangle $uXY$. The other positive intervals belong to 0 and $z$. The neighbors of 0 in the difference are $Y,z$, and those of $z$ are $0,X$. Unchanged labels have degree one with no edges between them. Delete $XY$ and $0z$. The remaining hub loads at $Y,X$ are $b+1,b$. Swap labels 1 and 2 to fit in $F_n$.

## Reducing to two extra edges

For necessity suppose a placement exists with
$$
d\ge3,\qquad b\ge d+1,\qquad c\ge b+2,\qquad W=d+b+c+1\ge3d+5.
$$

We transfer to $H_n$, distinguishing its three low labels only by the edges at $y,z$.

**A. One of $0y,1z,2z$ is unused.** Permute $0,1,2$ into $H_n$ so $0y$ or $0z$ is unused there. If $0y$ is occupied, send the at most one occupied edge at $z$ to $1z$ and keep $0y$. Otherwise send the edges at $z$ to $0z,1z$. The difference $C$ between $H_n$ and the smaller copy is $B$ and two extra edges, including $0t$ for $t=y$ or $z$.

**B. All three are occupied.** The tree has no degree-two vertex. Thus $z$ is in the smaller copy and the universal vertex there is 1 or 2. This excludes $y$ from the smaller copy. Remove the leaf $y$ from $B$ and send the universal vertex to 0, the other member of $\{1,2\}$ to 1 and the former parent of $y$ to 2. The occupied edges fit in $H_n$. The difference $C$ is the reduced tree and three extra edges, one of them $0y$. The edges $0z,1z$ are both occupied, with $0z$ in the smaller copy. Label 0 is outer, meaning neither a hub nor the center. Indeed before the transfer it had degree $W$ and $W-1$ edges in the smaller copy.

We use the [interval rules](changed_all.md#the-proof-of-necessity). Write $[p_v,r_v]$ for $[L_v,K_v]$ in orientation $+$ or its reflection $[W-K_v,W-L_v]$ in orientation $-$. The center interval $I=[\ell,h]$ lies at least as far right as its reflection $J=[m,k]$. Use $+$ at a tie. Thus
$$
k=m+a,\qquad h=W-m,\qquad \ell=W-k,\qquad \delta=h-k=\ell-m\ge0,
$$
where $a$ is the length of $I$. Every cell is covered. At most two cells are doubled, since a doubled cell requires an isolated label in $C$ and in case B the omitted label $y$ has degree one in $C$. No cell is tripled. An edge of $C$ satisfies
$$
\begin{array}{ll}
 + & p_v+p_w<W\le r_v+r_w,\\
 - & p_v+p_w\le W<r_v+r_w.
\end{array}
$$

### The former parent cannot be the center in case B

Suppose the center is now 2 and has reduced degree $d-1$. Let $e$ count its extra edges and $E(v)$ the extra edges at $v$, counting all three here. Use the [low-center argument](changed_all.md#the-two-low-center-labels) with the following details to allow $d=3$.

We are in orientation $+$ with $m=2$, $k=d+e$, $h=W-2$ and positive gap $g=\ell-k=W-2d-2e$. Label 0 has interval $[W-1,W]$. Label 1 cannot be a hub since its start would be at least $d+b-E(1)>k$ by $e+E(1)\le2$ if 1 is a hub. Therefore $1z$ cannot be in the reduced tree, since $z$ would be a leaf with parent 1. It belongs to the smaller copy. So $z$ has degree two there and 1 has degree $W-2$, the second largest. Its interval is $[W-2,W-1]$.

The labels 0 and 1 are outer, nonadjacent in $C$ and not adjacent to the center. At least two extra edges meet them since both have positive length. Their neighbors start at most at 1, by the edge rule. A positive outer neighbor has length at most two since $0y$ is extra, so ends at or before $3\le k$. Thus no outer interval meeting either label covers the gap. A positive outer neighbor of the center starts strictly before $k$, so a unit outside the gap pays for any such extra edge first.

Let $f$ count gap cells covered by outer intervals, with multiplicity, and $r$ count hub incidences on extra edges avoiding 0, 1 and the center. The preceding bounds give $f+r\le2(1-e)<g$. One hub $X$ reaches at least $g-f$ units into the gap, since both start before $k$. If $\rho$ of its extra edges meet 0 or 1 then $k-p_X\ge1+\rho$. Indeed a neighbor of 0 starts at 0 and a neighbor of 1 starts at most at 1. Hence
$$
c\ge g-f+1+\rho-(r+\rho)\ge W-2d-1,
$$
which would give $b\le d$. This excludes the case.

## Why a hub must reach beyond the center

In case B the former parent at 2 must now be a hub. Its current load is one less than its original load. Set aside the extra edge $0y$ in case B only. This leaves two active extra edges in either case. Write $e$ for their number at the center, so $a=d-1+e\ge2$.

If $\delta=0$, the [coincident-interval argument](radial.md#looking-from-the-center) shows one hub ends at $m$ and the other shares just the last cell of $I$. Indeed only that cell can be doubled inside $I$, and at most one hub can end at $m$. This second hub extends beyond $h$ since its length is at least $d$.

Suppose then that $\delta>0$ and neither hub extends beyond $h$. We apply the [count for the remaining cells](surplus.md#counting-the-remaining-cells) with two active extra edges. It uses only $\delta>0$, $a\ge2$ and that no hub extends beyond $h$. As in the [reduction with a deleted leaf](changed_all.md#when-the-parent-of-the-deleted-leaf-was-a-hub), the reserved edge in case B has no role. Its endpoint 0 has original interval $[W-1,W]$ and thus requires a little care if the orientation is $+$.

In fact case B would already force orientation $-$. Otherwise the hub at 2 ends at $W-2$, giving $m\le2$. If its original load is $b_*$ and it has $\eta$ active extra edges, its start $W-1-b_*-\eta<k$ implies $b+1\le W-d-b_*<m+e+\eta\le4$, impossible. Thus 0 occupies $[0,1]$ in case B, and the reserved edge contributes neither a gap unit nor a unit beyond $h$.

The count gives $m+e\le2$ and the largest current load is at least $W-2d-2$. It is at most $c$. Therefore $b=d+1$ and all inequalities are tight. We need the consequences of [the tight count](changed_tie.md#what-equality-forces-in-the-interval-count) even when $a=2$, so we give the details.

There is a positive gap $g=W-2k$, since $k\le d+1$. Let $D$ be the outer labels whose positive intervals extend beyond $h$, with $T$ active extra edges meeting $D$. We have $T\ge m$ and no member of $D$ is adjacent to the center. Let $f$ count gap units at outer labels and $r$ count hub incidences on active extra edges avoiding $D$ and the center. The count gives
$$
f+r\le2(2-e-T)+\beta,
$$
where $\beta=1$ if a positive outer interval in orientation $-$ starts at $k$ on an active extra neighbor of the center, and 0 otherwise. Here $g=c+4-2m-2e$, so $f<g$.

Pick a hub $U$ reaching at least $g-f$ units into the gap. Write $\gamma=k-p_U$ and $\rho$ for its number of active extra edges to $D$. Then
$$
c\ge g-f+\gamma-r-\rho
 \ge c+2(T-m)+\gamma-\rho-\beta.
$$
We have $\gamma\ge\rho+\beta$. For $\rho=0$ use the uniqueness of the reflected start at $k$ when $\beta=1$. For $\rho>0$, a neighbor in $D$ starts at or above $h-1$ since its length is at most two. Thus $p_U\le m+1$ and even $p_U\le m$ if that neighbor has length one. In orientation $+$ improve each bound by one. If $\rho=2$ the two neighbors both have length one, since $D$ has no internal edge and each needs an active incidence. If $\rho=\beta=1$ the neighbor in $D$ likewise has length one. These bounds prove the assertion using $a\ge2$. In orientation $+$ the inequality is strict, including when $\rho=0$.

Thus we are in orientation $-$ and have equality everywhere. In particular

* $T=m$ and every cell after $h$ is covered exactly once. Every active extra incidence at $D$ is needed there.
* $\gamma=\rho+\beta\le2$. The hub $U$ does not start at 0. That would require $k=2$, hence $m=e=0$ and $\rho=\beta=0$.
* On every active extra edge avoiding $D$ and the center, a hub endpoint must be $U$ and an outer endpoint must pay for a gap unit. Indeed every incidence in $r$ is needed at $U$, and $f+r$ meets its upper bound.

**Case A.** Label 0 starts at 0. It cannot be the center or $U$, nor be in $D$ since its length is at most $c+2<h$. As an outer label it could not pay for a gap unit. Thus $0y$ cannot be extra since $y$ would have length zero. The edge $0z$ must be extra and must meet $D$ at $z$. This forces the interval $[W-1,W]$ at $z$, so $z$ is absent from the smaller copy. Then $1z$ is in the tree since two extra edges at $z$ would overspend its one cell. If $y$ belonged to the smaller copy the other omitted label besides $z$ would also cover the last cell. So $0y$ is in the tree. Labels 0 and 1 must both be hubs as the center starts beyond $k\ge2$. Their intervals overlap in at least three cells, impossible.

**Case B.** The edge $1z$ cannot be in the tree. Otherwise 1 and 2 would both be hubs starting at 1 and 2 with lengths at least $d+1$ and $d$, doubling at least three cells. Thus $1z$ belongs to the smaller copy. Its label 1 has interval $[1,2]$. Let $o$ be the omitted label besides $y$ and $w$ the degree-one label of that copy. Their intervals end at $W$ and $W-1$ and have lengths at least two and one, since only $y,z$ have $K<2$. No hub reaches $W-1$, since $k+c+2\le d+c+3<W-1$.

If $m=1$, label $o$ alone requires two active extra edges at $D$, contradicting $T=m$. If $m=2$ the two intervals double a cell after $h$. So $m=0$, $D$ is empty and $w$ is outer. The edge $1w$ belongs to $C$ since $w$ is joined only to 0 in the smaller copy. It must be extra since both ends are outer. Yet the endpoint 1 cannot contribute a gap unit. This contradicts equality.

In both cases some hub must therefore reach beyond $h$.

## Crossing the center leaves room for only one cell

Call the crossing hub $X$ and the other $Y$, regardless of load. Write
$$
X=[R,S],\qquad Y=[P,Q],\qquad S>h.
$$
We have $R<h$ by the edge rule. The other hub starts strictly before $\ell$. This was shown above for $\delta=0$. For $\delta>0$ use the [forbidden interior point](surplus.md#no-hub-extends-beyond-the-center). If $P\ge\ell$, its first cell lies in $I$ and cannot be doubled except possibly at its end $k$ in orientation $+$ or $k+1$ in orientation $-$. Either exception would also be covered by $X$.

Consequently $P+R<\ell+k=W$ and $Q+S>m+h=W$. The edge $XY$ is present in $C$ and must be one of the two active extra edges. In particular $e\le1$. Also
$$
W-m+1\le S\le k+c+2
 \quad\Longrightarrow\quad 2m\ge b+1-e\ge4 .
$$
Thus $m\ge2$. In the original orientation the center interval lies within $[2,W-2]$ regardless of the orientation chosen for the argument.

We now show **at most one cell of $I$ is doubled**.

**Case A.** Besides $XY$ the only extra edge is $0t$. If $t$ has zero length it is omitted from the tree yet not isolated in $C$, leaving at most one doubled cell anywhere. Otherwise $t=z$ with original interval $[0,1]$, and $1z$ is in the tree. If $0y$ were in the tree as well then 0 and 1 would both be hubs. Neither is the center since their original $K$ values are $W,W-1$. Consecutive right endpoints and lengths at least $d+1$ give at least three doubled cells. Thus $y$ belongs to the smaller copy, is isolated in $C$, and doubles the original cell $[0,1]$ outside the center interval.

**Case B.** Label 2 is a hub. If $1z$ belongs to the reduced tree, label 1 is another hub since its $K$ value excludes the center. Again their intervals would share at least three cells. Hence $1z$ is in the smaller copy. As before write $o$ for the omitted label besides $y$ and $w$ for the degree-one label in that copy. In original orientation labels 0 and 1 have intervals $[W-1,W]$ and $[W-2,W-1]$. Their neighbors in $C$ are $y,o$ and $o,w$ respectively, by the edge rule.

Label 1 needs an extra edge since it is outer with positive length. With $XY$ and $0y$ already extra, $0o$ must be in the tree and $o$ is a nonleaf. Since $L_o=0$ it cannot be the center. It cannot be the hub at label 2, whose original left endpoint is at least $W-2-(c+2)>1$. Thus $o$ is the other hub. Since $L_w=1$, label $w$ is outer and $1w$ must be the last extra edge. The interval at $w$ has positive length since $K_w\ge2$. It therefore occupies $[1,2]$ in original orientation, already covered by the hub at $o$. This is a doubled cell outside the center interval.

### Reading off the loads

The crossing uses exactly one cell of $I$, since it uses at least one and at most one. Thus $R=h-1$ and $Q\le\ell$. In orientation $+$ the hub rules $R<k$ and $Q\ge m$ force $\delta=0$, $Q=m$. In orientation $-$ we have $R\le k$ and $Q>m$, forcing $\delta=1$, $Q=m+1$.

Put $s=W-S$ and write $A_X,A_Y$ for the interval lengths. Then
$$
A_X-A_Y=
\begin{cases}
1+P-s&\text{in orientation }+,\\
P-s&\text{in orientation }-.
\end{cases}
$$
Let $b_X,b_Y$ denote the two **original** loads in this order.

**Case A.** The only positive intervals besides the center and hubs can be at 0 and $t$, each of length one if outer. Label 0 is always positive because $L_0\le W-1$. In original coordinates the hub nearest $W$ either ends at $W$ at label 0 or ends at $W-1$ just before the outer interval of 0. Indeed the cell ending at $W-1$ needs coverage and the center ends no later than $W-2$. The hub nearest 0 starts at 0 or 1 since only the possible interval $[0,1]$ at $t$ could precede it.

In orientation $+$ this gives $P\le1$, $s\in\{0,1\}$, and the high hub $X$ is at label 0 exactly when $s=0$. Thus $A_X=b_X+2-s$ and $A_Y=b_Y+1$, counting $XY$ and the possibility of $0t$. We obtain $b_X-b_Y=P$. In orientation $-$ the high hub in original coordinates is $Y$. We have $s\le1$, $P\in\{0,1\}$, $A_Y=b_Y+2-P$ and $A_X=b_X+1$. This gives $b_X-b_Y=1-s$.

**Case B.** In original coordinates the hub at 2 ends at $W-2$ and the one at $o$ starts at 0. Only $XY$ is extra at the hubs, and the hub at 2 lost a leaf. In orientation $+$ we have $P=0$, $s=2$, $A_X=b_X$, $A_Y=b_Y+1$, giving $b_X-b_Y=0$. In orientation $-$ we have $P=2$, $s=0$, $A_X=b_X+1$, $A_Y=b_Y$, giving $b_X-b_Y=1$.

Every possibility contradicts $c-b\ge2$. This proves necessity.

## Checks

~~~sh
node changed.js --two
python3 -IB changed_two.py
node changed_search.js
~~~

The [direct comparison](changed.js) places all smaller copies through order 19 and compares the actual attainable sets with the tests. The flag includes every diameter-four tree. For 7 through 19 the numbers of accepted two-hub trees are

~~~text
1 2 4 6 9 12 16 20 25 29 35 40 46
~~~

The [construction checker](changed_two.py) builds the positive placements through order 40. It verifies 2,773 center-first placements, 310 in the first row of the table and 65 in the second. It also checks the exclusions predicted by the formula at orders 16 and 19.

The [targeted search](changed_search.js) performs a second finite check through order 30. It tests all 147 predicted two-hub exclusions plus all 84 predicted losses with at least three hubs. The latter are precisely the shapes with $P=d+1$ and minimum load at least three, for $P$ the sum of all loads except the largest. The search finds **none** of these 231 shapes in the changed host and 190 in the ordinary host. Each target also has a positive control at the same order. All 231 control checks pass, with repetitions among the controls.

Here is how the targeted search works. Choose the two labels omitted by the smaller copy and recursively remove a universal star and its pendant neighbor, as in the direct comparison. On leaving the recursion pool each label has its final degree in the difference. Try every compatible role as center, hub, or outer label, assigning equal-load hubs in order. Require every center–hub edge as soon as both endpoints have been assigned. Discarding two extra edges can lower an individual degree by at most two and all degrees by four in total. For an outer label of positive degree $t$ we charge at least $t-1$ of this total. More than two isolates are impossible.

Once all roles are assigned, the required leaves can be chosen exactly when every subset of center and hubs has at least as many available neighbors outside the core as its total demand for leaves. This is Hall's condition after replacing each vertex by one copy for each leaf it needs. For copies of the same vertex the strongest condition includes them all, since they have identical neighbor sets. No interval inequalities enter this search.

The all-order proof is for review.
