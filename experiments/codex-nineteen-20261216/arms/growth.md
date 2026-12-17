# Growing more branches

**Conditional results for review.** Suppose we already have a packing of one tree of each order up to $n$ into $K_n$, with a star at order $n-2$. Keep every other tree up to isomorphism. How much can we change that star?

Write $n=2m+1$. Here $m$ can be a half-integer. A branch of size $d$ means we take a leaf of the star as a new hub and move $d$ other leaves from the original center to this hub. All hubs and moved leaves are distinct. The star starts with $2m-2$ leaves.

* **Two branches.** For $m\ge12$ we can make sizes $a,2$ for any positive even $a\le m-6$.
* **Many branches.** For $m\ge10$ we can make any list of positive even sizes of total $D\le (m+2)/6$. For instance, at $n=69$ we can make three branches of size two.

With either [star restoration](../../codex-tree-lab-20261216/packing/leaves19.md) at odd order the first result extends to $m\ge10$, sizes $a,1$ or $a,2$ and positive even $a\le m-5$. In the second result one size may be odd. We use the same two restorations as at order 19, with $2m$ in place of 18 and each smaller parity family packed in the corresponding sum host. We assume those placements exist.

These are conversions. Establishing a starting packing for arbitrary trees at these orders remains a separate problem.

## Two branches

Use the notation and [two-branch exchange](README.md). The center $x$ has $2m-2$ neighbors $A$ and misses two labels $w,y$. All other trees with an edge are donors. For this argument call every donor avoiding $x$ ordinary. There are at most two donors containing $x$. The number $p(v)$ of donors containing a label $v$ satisfies

$$
\sum_v p(v)=2m^2+m+1,\qquad
\sum_{v\in A} p(v)\ge 2m^2+m+1-2-2(2m-1)=(2m-1)(m-1).
$$

As in the [double-star exchange](../double.md), for $v\in A$ join the colors of $xz,vz$ for each $z=w,y$. Count one unit per $vs$ for $s\in A$ other than $v$. The number of positive groups is at least $p(v)-2$.

We can start at a $v$ with at least $m-2$ positive groups. A label with $p(v)\ge m$ suffices. If there is none, the average bound $m-1/2$ forces $m$ half-integral, every $p(v)$ on $A$ equal to $m-1/2$, $p(x)=2$, and $w,y$ present in every donor. The order-two donor then uses $wy$. In the donor containing $xw$, the path from $x$ to $y$ starts $x,w,v$ for some $v\in A$, since $x$ is a leaf there and $wy$ is taken. The vertex $v$ is internal on this path. Processing $w$ first for this $v$ loses no positive group, as $vw,xw$ have the same color and $v$ has degree at least two there. This gives the extra group.

We need two edges at a second hub $u$, supplied by a single degree-two occurrence or two leaf occurrences in ordinary donors, all endpoints outside $B=\{v,w,y\}$. Recall the [count for this choice](README.md#finding-the-two-edges). If it fails, the sum of $3-\deg$ over all occurrences in ordinary donors is at most

$$
P+2Q+2+2(2m-3),
$$

where $P$ counts the occurrences of $B$ and $Q$ sums their degrees. Indeed the occurrences in $B$ and those adjacent to them cost at most $P+2Q+2$ together. The rest have no degree-two occurrence and at most one leaf per label. Here $P\le Q\le 6m$. The sum of $3-\deg$ is at least $\sum_{k=2}^{2m-2}(k+2)=2m^2+m-6$, since at worst the two largest donors contain $x$. But $2m^2+m-6>22m-4$ for $m\ge12$. This supplies the two edges.

Apply the subtractions, joins and forbidden group in the exchange. The remaining $R$ positive weights satisfy $R\ge m-5$ and their total $S$ is at most $2m-6\le3R-3$ for $m\ge12$. The next observation gives all the requested sizes.

**Even sums.** If $S\le3R-3$, every even number through $R-1$ is a subset sum. Sort the weights. If the first is 1, any first gap at term $i$ requires

$$
S\ge R+i(R+1-i).
$$

This is the [interval argument](../double.md#a-short-subset-sum-test). For $2\le i\le R-1$ the right side is at least $3R-2$. A gap at the last term still leaves the interval through $R-1$.

If there is no 1, let $j,k,h$ count the 2s, the 3s and the larger weights respectively. Then $3R-3\ge S\ge 3R-j+h$, so $j\ge h+3$. The 2s followed by pairs of 3s give all even sums through $2j+6\lfloor k/2\rfloor\ge R$. Each pair adds 6 to an interval of even sums already reaching at least 6.

### A consequence for double stars

At odd order, even without a restoration, any starting star at order $n-2$ gives every split of its $2m-3$ free leaves with the possible exceptions of the splits with smaller side 1 or $m-2$. This works already for $m\ge6$.

Indeed we have at least $m-2$ groups before borrowing. More groups give all sums. With exactly $L=m-2$ groups their sum is $2L+1$. Without a 1 there is one 3 and all other weights are 2, so only 1 and its complement are missing. With a 1 there is no interior gap since $3L-2>2L+1$. A gap at the last term requires the preceding sum to equal $L-1$, leaving only $L,L+1$ missing. The two failures cannot occur together at a given choice of hub.

## Two branches from a restoration

In this case use just the donors of orders 2 through $2m-2$ as ordinary. By the [restoration count](../double.md#why-a-good-second-center-exists) we may start at $v$ with at least $m-1$ positive groups. Also $\sum_A p\ge m(2m-2)-1$.

For two edges the same bounds as at order 19 give $P\le5m-7$, $Q\le6m-9$. Only even ordinary donors can contain $y$, and all three labels in $B$ use at least three edges each outside the ordinary donors. The contradiction is $2m^2+m-6>21m-29$ for $m\ge10$.

For one edge, if the required ordinary leaf edge avoids $B$, keep $v$. Otherwise at least two odd ordinary donors have a leaf edge avoiding $w$. Each donor without such an edge would be a star at $w$, and $m-3$ such stars cost at least $(m-3)(m-2)>2m$ edges there. Both available edges meet $v$ since they avoid $y$. Their other endpoints differ. Thus any $z\in A$ other than $v$ can replace $v$ and will have an available edge. Choose one with $p(z)\ge m$, possible since the alternatives have total at least $2m^2-4m>(m-1)(2m-3)$. Start there with at least $m-2$ groups.

In either case, after borrowing and forbidding we have $R\ge m-4$ and $S\le2m-5\le3R-3$. The even-sum argument gives the claimed range.

## Repeating the switch

If one size is odd, do it first by the [restoration result for double stars](../double.md). Otherwise start with the given star. Suppose we have already moved $e$ leaves onto $c$ hubs. Set $r=e+c$, and let $U$ be the $2m-2-r$ remaining simple leaves at $x$.

To add a hub $v\in U$, make fresh groups of donor colors.

1. For each of $w,y$ and each of the $e$ moved leaves $z$, join the colors of $xz,vz$. Both are donor edges.
2. For each earlier hub $h$ forbid the group containing $vh$, keeping $xh$ in our tree.
3. Count one unit per $vs$ with $s\in U$ other than $v$, ignoring forbidden groups.

Transposing $x,v$ in all donors of any chosen allowed groups takes the corresponding leaves from $x$ to $v$. The joins keep both donor edges to each $z$ covered, while the forbidden groups leave every earlier branch in place. No other edges change outside these pairs and the moved spokes.

Write $L$ for the number of positive allowed groups and $S$ for their total. Each join plus removal of the unit for $vz$ costs at most one positive group. Each forbidden group costs at most one more. Therefore

$$
L\ge p(v)-2-r,\qquad S\le2m-3-r.
$$

The initial counts $p$ on $U$ survive unchanged since the only labels transposed so far were $x$ and previous hubs. Removing $r$ labels from the initial sum loses at most $r(2m-1)$. Thus we can choose $v$ with

$$
p(v)\ge \frac{(2m-1)(m-1-r)}{2m-2-r}
= m-\tfrac12-\frac{(m-1/2)r}{2m-2-r}.
$$

The next size $d$ is even and at least 2. Earlier sizes include at most one 1 and all others are at least 2, so

$$
r\le\tfrac32(D-d)+\tfrac12\le m/4+1-3d/2\le m/4-2.
$$

This bounds $(m-1/2)/(2m-2-r)$ by $2/3$. Consequently $L\ge m-5/2-5r/3$, giving

$$
3L-S\ge m-9/2-4r\ge 6d-17/2.
$$

For $d\ge2$ the last quantity is greater than $2d-1$. The integer $3L-S$ is therefore at least $2d$. Only weights 1 and 2 contribute positively to it, each by at most 2. We have at least $d$ such weights. Take $d/2$ twos if available, or all twos and enough ones. This makes the next branch, completing the induction.

**A larger last branch.** The stepwise estimates can beat the total bound. If $U$ is nonempty, put

$$
J=\left\lceil\frac{(2m-1)(m-1-r)}{2m-2-r}\right\rceil-2-r.
$$

Whenever $3J\ge2m-r$, we have $S\le 3L-3$, so we can add any positive even size through $J-1$. For example, at $n=69$ first move two leaves to each of two hubs. The estimates with $r=6$ then give $J=23$, so we can add a third branch of size 22.

## Replay

Run [growth.py](growth.py) in this directory with Python 3.9 or later.

~~~sh
python3 -IB growth.py
~~~

It checks the even-sum lemma on 7,749 lists of lengths 2 to 12 and a gap just outside the bound. Another 1,228 lists test the double-star observation. It starts from nested stars in a complete graph or from either restoration with stars packed in each smaller host. It checks 252 two-branch conversions and 46 repeated conversions with 118 steps, plus the final example of sizes 2, 2 and 22. Each step checks the edge partition, tree connectivity, donor shapes and branch sizes. Each repeated run also rejects one false size. The proofs above cover the general claims.
