# The two-hub exception, exactly

**Proposed characterization for review.** As in [the three-or-more case](radial.md), ask when the graph $H_n$ of pairs with sum below $n$ admits edge-disjoint copies of $H_{n-2}$ and a given tree $B$ of order $n-2$. The two remaining edges are free.

Let $B$ have exactly three nonleaves. Its middle vertex $u$ has degree $d\ge2$, including $d-2$ direct leaves. Its two other neighbors carry $b,c$ leaves respectively, where $1\le b\le c$. Thus $n=d+b+c+3$.

**The two copies fit if and only if at least one of these holds.**

* $b\le d+1$.
* $d\le3$.
* $c-b\le2$.

The first condition is the [strict construction after adding two leaves to the middle](radial.md#sufficiency). The other two explain why all such pairs fit through order 21. The first exclusion occurs at $n=22$ with $d=4$ and loads 6 and 9. Fitting the two copies does not ensure that the remaining edges restore a desired spanning tree.

## Four placements

It remains to prove sufficiency with $c\ge b\ge d+2$. Use the [degree interval notation](radial.md#the-degree-intervals), in the original orientation. Put $W=n-2=d+b+c+1$. A pair $[L,K]$ means that a label of original value $K=\deg_{H_n}-1$ has degree $L$ in the smaller copy. A pair $[j,j-1]$ in reverse denotes an isolated label in the difference of the hosts.

In the table $Y,X$ will be the hubs with loads $b,c$, and $Z$ will be a leaf of $B$. Use one reversed interval for each listed $j$. Give all remaining labels $L=K$.

| Case | $Y$ | $X$ | $u$ | $Z$ | $j$ |
|---|---|---|---|---|---|
| $d=2$ or $c=b$ | $[0,b+1]$ | $[b+d-1,W-1]$ | $[c+1,c+d]$ | $[W-1,W]$ | $c+d$ |
| $d\ge3,\ c=b+1$ | $[1,b+2]$ | $[b+d,W]$ | $[b+1,b+d]$ | $[0,1]$ | $b+2$ |
| $d\ge3,\ c=b+2$ | $[1,b+2]$ | $[b+d,W]$ | $[b+2,b+d+1]$ | $[0,1]$ | $b+d+1$ |
| $d=3,\ c\ge b+3$ | $[0,b+1]$ | $[b+2,W]$ | $[c+1,c+3]$ | $[b+1,b+2]$ | $c+2,c+3$ |

The original $K$ values are $0,\ldots,W$ with $\lfloor W/2\rfloor$ repeated. The displayed right endpoints, including $j-1$, are distinct except when $d=2$ and $c=b$ in the first row. Then $b+1=\lfloor W/2\rfloor$ occurs twice. In each row the four forward intervals cover $[0,W]$ once apart from an extra covering of the cell ending at each $j$. Including the reverse intervals therefore replaces one $W$ by one zero in the list of $K$ values to obtain the list of $L$ values. These are exactly the degrees of $H_{n-2}$ and two isolates.

Put a copy of $H_{n-2}$ on the positive $L$ labels according to these degrees. Its edge rule is $L_v+L_w\ge W$. To check containment in $H_n$, only the labels whose $L$ increased need checking. With a reverse interval at $j$, a violation at a non-reversed label would require

$$
L_v\ge W-j,\qquad K_v\le W-j.
$$

This requires an unchanged label of value $W-j$. The values in question are $b+1$ in row one, $b+d$ in row two, $b+2$ in row three and $b+2,b+1$ in row four. Each is already used as a right endpoint of a changed label. Only in the tie noted in row one is such a value repeated in the host, and then both copies are used. In row four the two reversed labels are themselves adjacent in $H_n$ since their $K$ values sum to $2c+3\ge W$.

The labels $u,Y,X$ form a triangle in the difference, by $K_v+K_w\ge W>L_v+L_w$. In row one $Z$ is joined to $Y$ and to an ordinary leaf. In rows two and three $Z$ is joined to $X$ and to an ordinary leaf. In row four $Z$ is joined to $X$ and $u$. All unchanged labels have degree one in the difference and no two of them are adjacent. Delete $XY$ and the edge from $Z$ to the ordinary leaf in the first three rows. In the last row delete $XY$ and $XZ$. The resulting tree has the desired hub loads and middle degree, by the lengths in the table.

## Necessity

Suppose $b\ge d+2$ and $d\ge4$. We show the two loads differ by at most two. Use the notation from [looking from the center](radial.md#looking-from-the-center). In particular $C$ is the difference graph. The center interval $I=[\ell,h]$ has length $a=d-1+e\ge3$, where $e$ counts the extra edges at $u$. Its reflection $J=[m,k]$ satisfies

$$
\ell=m+\delta,\qquad h=k+\delta,\qquad
k=m+a,\qquad W=m+h,\qquad \delta\ge0 .
$$

Recall the two possible orientations of the edge test. In orientation $+$ a hub interval $[p,r]$ has $r\ge m$ and $p<k$. In orientation $-$ it has $r>m$ and $p\le k$. There are at most two doubled cells and no tripled cells in the whole system.

### A hub crosses the center

One hub extends strictly beyond $h$. Indeed, if $\delta>0$ and neither does, the [count for the two ends](radial.md#paying-for-the-two-ends) applies verbatim. That count uses only $\delta>0$, $a\ge2$ and that no hub extends beyond $h$. It would give $b\le d+1$. If $\delta=0$, the argument for coincident intervals in the earlier proof shows one hub ends at $m$ and the other shares just the last cell of $I$. The latter extends beyond $h$ since its length is at least $d+2$.

For this proof rename the hubs by interval order, independently of their loads. Write

$$
Y=[P,Q],\qquad X=[R,S],\qquad P<R,\quad Q<S,\quad S>h.
$$

Neither interval can contain the other since both have length greater than two. Also $Q-R\le2$, whence

$$
P\le R-d\le m+e-1\le m+1 .
$$

In fact $P<\ell$. Otherwise $e\ge1$ and $Y$ starts at most one unit after $\ell$, with length at least $d+2>a$. Its overlap with $I$ would be at least $a-1\ge3$. Consequently $P+R<\ell+k=W$ and $Q+S>m+h=W$. Thus $XY$ is present in $C$ and must be one of the two extra edges.

Only one extra edge remains. Let $\eta_X,\eta_Y$ indicate whether it meets the respective hub. Write $b_X,b_Y$ for the two loads in this order. We have

$$
S-R=b_X+1+\eta_X,\qquad Q-P=b_Y+1+\eta_Y .
$$

### Ends and overlaps

Put $s=W-S$. The intervals at outer labels, those outside $u,X,Y$, have length at most one. Any positive ones are at ends of the remaining extra edge. Thus $P,s\le1$. Otherwise its two ends would have to cover the first two cells or the last two, impossible by the edge test since $W\ge17$.

Write $i=h-R$ and $j=Q-m$. The crossing of $X$ uses $i$ doubled cells. Indeed $R>\ell$ since $a\ge3$. Also $Q<h$ for the same reason. So $i$ is 1 or 2, and the unused allowance for overlap of $Y$ with $I$ gives $j\le\delta+2-i$. The hub endpoint rules give

* in orientation $+$, $\delta\le i-1$ and $j\ge0$,
* in orientation $-$, $\delta\le i$ and $j\ge1$.

The load difference is exactly

$$
b_X-b_Y=i-j+P-s+\eta_Y-\eta_X .
$$

The correction $P-s+\eta_Y-\eta_X$ lies between $-1$ and 1. Indeed $P=1$ requires the remaining extra edge to meet a label with interval $[0,1]$, which cannot be adjacent to $Y$ since $Q<h$ and $m\ge1$. Here $m=Q-j\ge d+3-2$. Likewise if $s=1$, the outer interval $[W-1,W]$ cannot be adjacent to $X$ since $R=h-i>1$.

The bounds on $i,j$ give $-1\le i-j\le2$. The only remaining threat is $i=2$, $j=0$ and a positive correction.

In this case $Q=m\ge d+3$. The two doubled cells are at the end of $I$, so both labels outside $B$ are isolated in $C$. Both ends of the remaining extra edge therefore belong to $B$.

* If $P=1$, the interval $[0,1]$ needs a neighbor with right endpoint at least $W-1$. If $s=0$, this must be $X$. Indeed an outer interval ending at $W-1$ or $W$ would overlap $X$ beyond $h$, impossible. Thus $P=1$ implies $\eta_X=1$ or $s=1$, ruling out a positive correction since $\eta_Y=0$.
* If $P=0$, a positive correction requires $\eta_Y=1$ and $s=0$. Its partner on the remaining extra edge must be an outer label, whose interval must end at least at $W-Q=h$ to meet $Y$. This would create a third covering of the last cell of $I$ or a new overlap beyond $h$, again impossible.

This proves $|b_X-b_Y|\le2$ and completes necessity.

## Check the constructions

Run the [checker](two.py) with Python 3.9 or later.

~~~sh
python3 -IB two.py
~~~

The checker builds the smaller host and the resulting trees on explicit labels for all positive cases through $n=40$. It also checks the first exclusion from the formula. These are tests of the constructions. Necessity at arbitrary order rests on the interval argument.
