# The changed host with three or more hubs

**Proposed characterization for review.** Let $H_n$ join distinct labels from 0 through $n-1$ with sum below $n$. Write $y=n-1$, $z=n-2$ and replace the edge $0z$ by $2z$ to obtain $F_n$. We ask which trees of order $n-2$ can share this host with an intact $H_{n-2}$.

Take a tree $B$ with a center of degree $d$, having $q\ge3$ neighbors that are hubs. They carry $1\le b_1\le\cdots\le b_q$ leaves each. The remaining $d-q$ neighbors of the center are leaves. Put $P=\sum_{i<q} b_i$ and $M=b_q$. Then $F_n$ contains edge-disjoint copies of $B$ and $H_{n-2}$ **if and only if**

$$
\boxed{P\le d\qquad\text{or}\qquad P=d+1\text{ and }b_1\le2.}
$$

This extends the [four-hub case with loads at least two](changed_tie.md). In the [ordinary host](radial.md) the condition is simply $P\le d+1$.

The first loss is at order 17 with $d=5$ and loads $(3,3,3)$. Indeed a lost case has $P\ge6$, $d=P-1$ and $n=2P+M+2\ge17$. At order 19 the only loss is $d=5$ with $(3,3,5)$. The changed host accepts 125 of the 166 shapes considered here. Four loads of three at $d=4$ fail in both hosts. These exclusions concern the intermediate host, leaving other packing strategies open.

## Constructions

The [center-first construction and the load-two construction](changed_tie.md#constructions) work unchanged for $P\le d$ and for $P=d+1$ with $b_1=2$ respectively. The first argument uses only $P<d+1$. In the second, $s_2=b_1+b_2\ge4$, $s_2\le P$, and the center interval has length $P-2\ge2$ even when there are only three hubs. Thus all starts and adjacencies used there still work.

Suppose $P=d+1$ and $b_1=1$. Add two center leaves. Use [strict removal](../../../codex-tree-lab-20261216/packing/chain.md#why-every-composition-works) with parts
$$
1,\ b_{q-1},\ b_{q-2},\ \ldots,\ b_2,\ b_q,\ d+1.
$$
The middle descending list here takes each index from $q-1$ down to 2 once. In particular $b_{q-1}\ge2$, since otherwise $P=q-1$. The center comes last, so all hubs up to the largest can advance on the left, including the tie at $P$. Label 0 is a hub with its one leaf $y$. Label 2 is unchanged since the partial sums jump from 1 to at least 3. It is a leaf at the center. Indeed the center starts at partial sum $P+M$ and ends at $W=2P+M$, so the adjacency test gives $2+P+M\le W<2+W$.

Remove the center edge to 0 and one direct leaf other than 2. Replace $0y$ by $2y$, so 2 takes over the hub of load one. Relabel $0\mapsto1\mapsto2\mapsto0$ to send the occupied edges into $F_n$.

## The proof of necessity

Assume a placement violating the criterion. With $W=n-2$ we have
$$
W=d+1+P+M,\qquad P\ge5,\qquad W\ge2d+5.
$$
In fact $P\ge d+2$ implies $M\ge2$. Otherwise $P=d+1$ with $b_1\ge3$, so $P\ge6$ and $d\ge5$.

We will transfer the occupied edges into $H_n$, sometimes first removing a leaf of $B$. We use the [interval rules](radial.md#looking-from-the-center) for the difference $C$ between $H_n$ and the smaller copy. Here is the notation for the argument.

* At a label $v$ write $K_v=\deg_{H_n}(v)-1$ and $L_v$ for its degree in the smaller copy. The original interval is $[L_v,K_v]$. Its length is $\deg_C(v)-1$. An isolated label reverses a unit cell. A label of degree one has zero length.
* Use original orientation $+$ or reflected orientation $-$, with endpoints $p_v,r_v$ in the chosen orientation. The center interval $I=[\ell,h]$ lies at least as far right as its reflection $J=[m,k]$. Thus $h=W-m$, $\ell=W-k$, and $a=k-m$ is the current center degree minus one plus the number $e$ of extra edges there. If tied use $+$.
* An edge of $C$ requires $p_v+p_w<W\le r_v+r_w$ in orientation $+$ and $p_v+p_w\le W<r_v+r_w$ in orientation $-$. These follow from the tests $K_v+K_w\ge W$ and $L_v+L_w<W$ and also apply to zero lengths.
* Extra edges are those of $C$ outside the current tree. Write $E(v)$ for their number at $v$. An outer label is neither the center nor a hub. Its positive interval length is at most $E(v)$. Each hub has interval length its current load plus $E(v)$.

Away from $y,z$ the three low labels $0,1,2$ are interchangeable. If one of the exceptional edges $0y,1z,2z$ is unused, permute the three low labels into $H_n$. If $0y$ is occupied keep it and send the at most one occupied edge at $z$ to $1z$. Otherwise send the edges at $z$ to $0z,1z$. In $H_n$ the [ordinary bound](radial.md) forces $P=d+1$ with $b_1\ge3$. The [unused-edge contradiction](changed_tie.md#excluding-the-last-case) applies. For clarity, its tight count with $s=\lambda=2$ still has $a\ge4$ and $k-1\ge3$. Thus 0 is neither the center nor the counted hub and cannot contribute a gap cell. The argument forces $0y$ occupied and $0z$ unused, with 0 and 1 hubs whose intervals double at least three cells. Only two can be doubled.

We may now assume **all three exceptional edges are occupied**.

## Transferring the three edges

If $z$ belongs to the smaller copy, its universal vertex $v$ is 1 or 2. Thus $y$ cannot belong to it and is a leaf of $B$. Delete $y$ from $B$. Send $v$ to 0, the other member of $\{1,2\}$ to 1, and the former parent of $y$ to 2. This gives a tree $B'$ and the intact smaller copy in $H_n$ with three extra edges, including $0y$. The new label 0 has $L_0=W-1$. It is outer since it had at most one edge of $B$.

* If the former parent is the center, we have center label $c=2$ of degree $d-1$ in $B'$.
* If it is a hub, we treat this separately in the last section.

If $z$ is absent from the smaller copy, both its edges belong to $B$. It is a hub of load one. Interchange 1 and 2 if necessary to make 1 the center and 2 its grandchild via $z$.

Could $y$ belong to $B$? Its parent 0 would be a hub, of load $b$. Remove $y$ and send the center to 0, its grandchild to 1, and the former parent of $y$ to 2. Now in $H_n$, the center and label 2 must be adjacent in $C$. Their $L$ values are $W-d+1-e$ and $W-1-b-E(2)$ respectively. Their sum below $W$ requires $W-d-b<e+E(2)$. But the left side is at least $1+P$ and the right side at most three, since the two labels already share an edge of the reduced tree. This is impossible.

Thus $y$ belongs to the smaller copy and its universal vertex is 0. Delete the grandchild 2 from $B$ and revert $2z$ to $0z$. This gives $B'$ in $H_n$, with $0z$ extra. We have $L_0=W-1$, center label $c=1$ of degree $d$, and $z$ is now a center leaf. Label 2 had degree $W$ in $F_n$ and was a leaf in $B$, so
$$
L_2=W-1-E(2),\qquad 1\le E(2)\le2.
$$
The lower bound follows since 0 is already the unique universal vertex of the smaller copy.

## The two low center labels

For $c=1$ or $2$ we have at most two extra edges at the center because one of the three is $0z$ or $0y$ respectively. We are in orientation $+$ with
$$
m=c,\quad h=W-c,\quad k=d+e,\quad \ell=W-k,\quad
g=\ell-k=W-2d-2e>0.
$$
Indeed $K_c=W-c$ and the center degree in $B'$ is $d+1-c$. Call the $g$ cells between $k$ and $\ell$ the gap.

The set $D$ of positive intervals reaching beyond $h$ is exactly the labels below $c$. Label 0 occupies $[W-1,W]$. When $c=2$, label 1 must also be positive to cover the cell ending at $W-1$. It cannot be a hub. Its start would be at least $W-1-M-E(1)=d+P-E(1)>k$, whereas a hub starts strictly before $k$. Thus every member of $D$ is outer and starts at or above $W-3$. For label 1 use $E(1)\le2$ since $0y$ is extra. There is no edge within $D$ or from $D$ to the center. These claims follow from the sums of starts, using $W\ge d+8$. Write $T$ for the number of extra edges meeting $D$. Then $T\ge c$, since each member has positive length.

Let $f$ count gap cells covered by outer labels, with multiplicity. Let $r$ count hub incidences among the $3-e-T$ extra edges avoiding $D$ and the center. We claim
$$
f+r\le 2(3-e-T)-\epsilon,\qquad
\epsilon=\begin{cases}1&c=1,\\0&c=2.\end{cases}
$$

An outer label adjacent to $D$ cannot pay for a gap unit. Indeed an outer neighbor of 0 starts at 0 and has length at most three, ending at or before $k$. An outer neighbor of 1 when $c=2$ starts at most at 2, and if positive has length at most two since $0y$ is extra and $y$ has zero length. Here $k\ge d\ge4$, as the original center had a direct leaf. Also members of $D$ themselves start at or above $\ell$. Any positive outer interval at an extra neighbor of the center starts strictly before $k$, so one unit outside the gap pays for that edge first. This leaves only the stated $3-e-T$ edges to pay for $f$ and $r$.

When $c=1$, label 2 has $L_2\ge W-3$. Its edges to 0 and 1 belong to the smaller copy, since $L_0=W-1$, $L_1=\ell$ and $\ell\ge3$. Thus all its $E(2)$ extra incidences are counted among those remaining edges. Its length is only $E(2)-1$ and it is outer. At least one incidence goes unused, proving the claim.

In particular $f<g$ since $g\ge5-2e$. Every hub starts before $k$, so some hub $X$ reaches at least $g-f$ units into the gap. Write $\rho$ for its number of extra edges to $D$. We have
$$
k-p_X\ge1+\rho.
$$
This is immediate for $\rho=0$. If it touches 0 then $p_X=0$ and $k\ge3$. If only 1 then $\rho=1$, $p_X\le2$ and $k\ge4$. At most $r+\rho$ units at this hub came from extra edges. Therefore
$$
M\ge g-f+1-r
 \ge W-2d-5+2c+\epsilon.
$$
For $c=2$ this implies $P\le d$. For $c=1$ it implies $P\le d+1$, which also contradicts our assumptions since the original tree had a hub of load one.

## When the parent of the deleted leaf was a hub

We are left with $z$ in the smaller copy, its universal vertex relabeled 0, and the former parent $Y$ of $y$ now at label 2. Its original load $b$ has dropped by one. It remains adjacent to the center, becoming a center leaf if $b=1$. Write $\eta=E(Y)$, so $e+\eta\le2$ since the edge $0y$ is extra. The center has $a=d-1+e\ge2$.

At most two cells can be doubled. Indeed $B'$ omits three labels and one is $y$, of degree one in $C$. If $b\ge2$, at least three hubs remain. The [interval proof for three hubs](radial.md#looking-from-the-center) therefore gives $\ell>m$ and no hub reaches beyond $h$. That part of the proof needs only $a\ge2$, at most two doubled cells and the usual edge rules. In orientation $+$ we would have $m\le2$ since $K_Y=W-2$. But then $p_Y=W-1-b-\eta<k$ implies $1+P\le W-d-b<m+e+\eta\le4$. So we are in orientation $-$.

If $b=1$ we can check these same conclusions directly, even with just two remaining hubs. In orientation $+$ we would need $W-2-\eta<k$. This is impossible since $2k\le W+a$ by $\ell\ge m$. More explicitly it would give
$$
W<4+2\eta+a=d+3+2\eta+e\le d+7.
$$
In orientation $-$ we have $m<r_Y=2+\eta$. Hence
$$
h-k=W-2m-a\ge P+M-2\eta-e>0.
$$
Any hub $X$ reaching beyond $h$ would have length at least $h+1-k$, forcing
$$
P+1\le E(X)+2\eta+e\le3+\eta\le5,
$$
a contradiction. For the second inequality, among the two extra edges besides $0y$ only $XY$ could count twice at the three labels $X,Y$ and the center.

In both cases the [count for the remaining cells](surplus.md#counting-the-remaining-cells) applies with **two** available extra edges. Here are the details of this reduction. Label 0 is outer and occupies $[0,1]$ in reflected orientation. The extra edge $0y$ has no endpoint at the center, at a hub, or among the labels $D$ extending beyond $h$. It cannot contribute to a gap after $k\ge2$. Count incidences only of the other two edges. The outer-length bound used in the count still holds for every label except 0. This exception has no role in the bound. Its interval is before any gap, does not reach past $h$, and needs no charge even if it meets $D$. For all labels the sum of the two counted incidence numbers at distinct labels is at most three. Thus the proof with $s=2$ gives $m+e\le2$ and
$$
M'\ge W-2d-2
$$
for the largest remaining load $M'$. The count after excluding hubs beyond $h$ does not use a minimum number of hubs.

Since $M'\le M$, this forces $P\le d+1$. The only case left is $P=d+1$, $b_1\ge3$, with equality $M'=M$. The [tight count](changed_tie.md#what-equality-forces-in-the-interval-count) applies with $s=3$, $\lambda=2$ since $a\ge4$. Use the [final two cases for the edge $1z$](changed_tie.md#excluding-the-last-case). Their bounds still hold for three hubs. In detail, every hub ends at most at $k+M+2\le W-d+1<W-1$. If $1z$ belongs to the tree, the intervals at 1 and 2 double the cell ending at 4. The forbidden point $W-3$ is interior to the center interval since $a\ge4$ and $m\le2$. If $1z$ belongs to the smaller copy, the other omitted label and the degree-one label of that copy force $m=0$ as in the tight count. The extra edge from 1 to the degree-one label then wastes an incidence at $[1,2]$, contradicting equality.

This proves necessity.

## Direct and constructive checks

~~~sh
node changed.js --all
python3 -IB changed_all.py
~~~

The [direct search](changed.js) uses the same [enumeration of smaller copies](changed.md#direct-finite-comparison) as before. It skips a proposed center if fewer than $n-2$ labels are within two edges of it even before deleting the extra edges. The optional flag includes all positive loads and $q\ge3$ through order 19. In order from 9 through 19 the numbers of accepted shapes are

~~~text
1 2 5 9 16 24 36 51 70 94 125
~~~

The [construction checker](changed_all.py) verifies all predicted positive placements through order 30. It checks 5,909 center-first placements, 202 ties of minimum load two and 765 ties of minimum load one on their actual edge sets. The all-order argument is a mathematical proof for review.
