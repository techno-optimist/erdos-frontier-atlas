# Moving the edge at 17 still leaves a barrier

**Necessary condition for review.** Write $H_n$ for the graph joining distinct labels from 0 through $n-1$ with sum below $n$. Set $y=n-1$ and $z=n-2$. In $H_n$ replace $0z$ by $2z$, calling the result $F_n$. At order 19 this is the complement of the [changed even graph $E_1$](../../escape3/README.md) after reversing the labels.

Let $B$ have order $n-2$, a center of degree $d$ and $q\ge4$ hubs with leaf counts $2\le b_1\le\cdots\le b_q$. The center also has $d-q$ direct leaves. If $F_n$ contains edge-disjoint copies of $B$ and $H_{n-2}$, then

$$
P=\sum_{i=1}^{q-1}b_i\le d+1 .
$$

This is the same necessary bound as [before the change](radial.md). In particular **neither host at 19 can keep an intact $H_{17}$ alongside four branches of three leaves**. This only rules out that choice of intermediate host.

## A short argument for four equal branches

Away from $y,z$, the three labels $0,1,2$ are interchangeable. The three exceptional edges are $0y,1z,2z$. If at most two are used, permute $0,1,2$ so that the used edges are present in $H_n$. For two edges at $z$ use neighbors 0 and 1. For one at each of $y,z$ use 0 and 1 respectively. Then the unchanged-host bound already applies.

Suppose all three are used. The smaller host contains $z$, since $B$ has no degree-two vertex and could take at most one of the two edges at $z$. Thus the universal vertex $v$ of the smaller host is 1 or 2. The label $y$ cannot also belong to that copy since its only neighbor is 0. So $y$ is a leaf of $B$ attached to 0.

Delete $y$ and $v$. What remains of $F_n$ is exactly $H_{n-2}$ after relabelling. Indeed, away from $y,z$ interchange $v$ and 0 before removing $y$ and the new 0. This leaves the correct single edge to $z$, after naming its remaining neighbor 1. The original smaller host now contains a copy of $H_{n-4}$, since we deleted its universal vertex. Also $v$ was at most a leaf of $B$, having degree $n-2$ in $F_n$ and using $n-3$ edges in the smaller host.

For four loads of three at order 19, we have therefore kept a subtree of order at least 15. If necessary delete one more leaf to get order 15. The center still has four hubs. Their three smallest loads sum to at least $9-2=7$. The required upper bound inside $H_{17}$ beside $H_{15}$ is $4+1=5$, a contradiction.

## The full bound

Continue with all three edges used. This time remove only $y$ from $B$. Map $v$ to 0, the other member of $\{1,2\}$ to 1, and the original 0 to 2. This places $B'=B-y$ and the intact smaller copy in ordinary $H_n$, leaving three extra edges. One of these is $0y$.

If the removed leaf was at the center, the [three-extra-edge bound](surplus.md) gives $P\le(d-1)+2$ immediately. Otherwise its former hub $Y$, now at 2, has one fewer leaf. All $q$ hubs survive. Let $P'$ be the sum of all but the largest load in $B'$. It suffices to show $P'\le d$ because $P\le P'+1$.

We use the [interval and counting proof](surplus.md#start-with-intervals) for $s=3$. Recall $W=n-2$, center interval $[\ell,h]$, reflection $[m,k]$, $e$ extra edges at the center and $k=m+a$ with $a=d-1+e$. We know $\ell>m$, $h=W-m$, and no hub interval reaches beyond $h$.

**The orientation must be reflected.** Otherwise $Y$ ends at $W-2$, the original host degree at label 2 minus one. Hence $m\le2$. Write $b'_Y$ for its new load and $\eta$ for the number of extra edges there. The interval starts at $W-2-b'_Y-\eta<k$. The sum of the other loads is therefore
$$
W-2-d-b'_Y\le m+e+\eta-2\le3.
$$
Indeed $e+\eta\le3$ because the center and $Y$ are already adjacent in $B'$. Yet there are at least three other hubs with at least two leaves each.

**One extra edge can be left out of the count.** At the new label 0 the smaller copy has its universal vertex. Its interval before reflection is $[W-1,W]$. This is an outer label, since it was at most a leaf in $B$. After reflection it occupies $[0,1]$. Label $y$ has degree one in the difference. Thus neither endpoint of the extra edge $0y$ can contribute a unit beyond $h$, in a gap after $k$, or at a hub or the center.

Consequently the [count for the remaining cells](surplus.md#counting-the-remaining-cells) has $m+e\le2$. If there is a gap, the inequality there for its outer coverage $f$ and the hub incidences $r$ becomes
$$
f+r\le2(2-e-T)+\beta,
$$
since $0y$ avoids $D$ and the center, and contributes to neither count. The exceptional start at $k$ and the argument for $\rho$ are unchanged. In particular they still use the inequalities for three extra edges when bounding the sum of incident degrees. The final bound on the largest load is now $g+2m+2e-4=W-2d-2$. The same bound holds if there is no gap, since then $W\le2m+2a\le2d+2$.

As $B'$ has $n-3$ vertices, this gives $P'\le W-2-d-(W-2d-2)=d$, as needed.

## Direct finite comparison

Run the [checker](changed.js) with Node.js.

~~~sh
node changed.js
~~~

It chooses the two labels omitted from the smaller copy and recursively removes a universal vertex and a pendant neighbor. At the last edge or three-vertex path it keeps just one ordering of the interchangeable pair. Every resulting difference graph is tested for the desired shape family by deleting the extra edges. A proposed center needs enough high-degree neighbors even before deletion. No interval inequality is used in the search.

At order 19 the changed host has **2,395,740** images of $H_{17}$. Among the 14 choices of $B$ with at least four hubs each carrying at least two leaves, exactly five fit.

| Center degree | Loads |
|---:|---|
| 5 | 2, 2, 2, 5 |
| 6 | 2, 2, 2, 4 |
| 6 | 2, 2, 3, 3 |
| 7 | 2, 2, 2, 3 |
| 8 | 2, 2, 2, 2 |

The same test at orders 15 through 18 finds 0 of 1, 1 of 2, 2 of 4 and 3 of 8 respectively. In this finite range the necessary condition is sufficient as well. The checker also exercises the three-extra-edge criterion in the ordinary host, with all positive loads at orders 12 through 15 and loads of at least two at 18 and 19. These checks are independent of the all-order proofs.
