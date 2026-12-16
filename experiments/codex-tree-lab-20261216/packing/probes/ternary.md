# A logarithmic number of leaves at a prescribed centroid

Use the [prescribed-root problem](CENTROID.md) with $t$ nonroot ranks and the root at $t+1$. The forbidden pairs form a forest $G$ on $t$ vertices. Call the components of $F$ minus its prescribed root the branches. We first seek a stronger placement in which the ranks of each whole branch form an independent set in $G$. Giving the largest ranks of each branch to its vertices nearest the root then produces the desired order.

Set
$$
 N_j=(3^{j+1}-1)/2,\qquad K(t)=\max\{j\ge0:N_j\le t\}.
$$

**Theorem.** For every $t\ge1$, a centroid with at least $K(t)$ adjacent leaves works for every forbidden list. This supplies a second even exception in the [packing construction](HOLES.md) at arbitrary order. The leaf bound is sharp at every threshold $t=N_j$ for the stronger whole-branch requirement. The original ordering problem may allow fewer leaves.

The first thresholds for one, two, three and four leaves are $4,13,40,121$. In particular one recovers the first obstruction to the whole-branch method at $t=13$. The [finite argument](CENTROID.md) gets past this obstruction by using orders inside a branch.

## Interpolating bipartitions

Start with any bipartition $X,Y$ of a forest on $t$ vertices. For every integer $a$ between $|X|$ and $|Y|$ one can set aside at most $K(t)$ vertices so that the remainder admits a bipartition $A,B$ with $|A|=a$.

It suffices to treat a tree. For a forest, interchange the two sides in one component after another. The desired count is attained or passed during one of these changes, where the tree assertion applies.

For a tree of order at most three the two sizes differ by at most one. For a larger tree choose a path $P$ such that each component off $P$ has at most $\lfloor(t-1)/3\rfloor$ vertices. To find it, start at a centroid. At most two directions have at least $t/3$ vertices. Follow both when present, always continuing along a direction of that size if one exists. There is at most one forward continuation in each case because the original side has at most $t/2$ vertices.

Sweep along $P$ to interchange the colors. At each step set aside the current path vertex and restore its predecessor in the reversed color. At the first step there is no predecessor. Then interchange the colors in the off-path components attached to the current vertex, one component at a time. Finally restore the last path vertex in reversed color. The set-aside vertex separates the two color conventions.

Each step on the path changes the first color count by at most one. For a change within an off-path component all intermediate counts are achievable by induction while the current path vertex stays aside. This costs at most $K(t)-1$ additional vertices, since $N_{j+1}=3N_j+1$. Thus every count between the two endpoints occurs. We need only a single placement at the desired count.

To apply this to $F$, write $g$ for its largest branch size. A centroid gives $g\le\lceil t/2\rceil$. If both sides of a bipartition of $G$ have size at least $g$, the prescribed-root case of the [forest lemma](HOLES.md) applies, since all branches are at most the smaller size. Otherwise $g$ lies between the two sizes. Interpolate with $a=g$. Put a largest branch on $A$, one singleton branch at each set-aside vertex, and all remaining branches on $B$. If $g=1$ the result is immediate. This proves the upper bound.

## Why the thresholds are sharp for whole branches

Fix $h\ge1$ and let $G$ be the full ternary tree of height $h$ on $t=N_h$ vertices. Number it increasingly toward its root. Each nonroot rank can forbid the next rank on its path toward that root, giving a valid list. Prescribe branches of sizes
$$
 a,\ a,\ \underbrace{1,\ldots,1}_{h-1},
 \qquad a=(t-h+1)/2 .
$$
Here $t\equiv h+1\pmod 2$ and the prescribed root is a centroid. We prove that deleting $h-1$ vertices of $G$ cannot leave two independent sets of size $a$.

Suppose such a deletion exists. Give the two sets opposite signs. Restore the deleted vertices from the top down, giving each the sign opposite to its parent. Use either sign if the root was deleted. Reverse all signs if needed so the root is positive.

Write $Q=-3$ and $w_r=1+Q+\cdots+Q^r=(1-Q^{r+1})/4$, with $w_{-1}=0$. An alternating signed ternary subtree of height $r$ and positive root has total $w_r$. Every equal-sign edge has a deleted parent. If a deleted vertex $v$ of sign $s_v$ and subtree height $r_v$ has $j_v$ equal-sign children, the sum over all vertices therefore equals
$$
 w_h+\sum_{v\text{ deleted}} 2s_v j_v w_{r_v-1}.
$$
Indeed the contribution of a child beyond the alternating rule is its sign plus its parent's sign, propagated with alternating signs to all descendants. The sum is also just $\sum_{v\text{ deleted}}s_v$ by balance. Thus $w_h$ is a sum of $h-1$ signed terms of the form $1-2j w_{r-1}$. For $j=0,1,2,3$ these are
$$
 1,\quad (1+Q^r)/2,\quad Q^r,\quad -(1+Q^{r+1})/2 .
$$

### A carry bound

In fact any representation of $w_h$ by signed terms $Q^i$ and $(1+Q^i)/2$ requires at least $h+1$ terms. Suppose there are $M$ terms. Group them by exponent and double to form the integer polynomial
$$
 C(x)=2b_0+\sum_{i\ge1}\big(2b_i x^i+a_i(1+x^i)\big),
 \qquad M\ge |b_0|+\sum_{i\ge1}(|a_i|+|b_i|).
$$
Since $C(-3)=2w_h$, there are integer carries $q_i$ defined by
$$
 2\sum_{i=0}^h x^i-C(x)=(x+3)\sum_{i\ge0}q_i x^i .
$$
Write $e(q)\in\{0,1\}$ for the parity of $q$. For $1\le i\le h$ put $p=q_{i-1},q=q_i,a=a_i,b=b_i$. The coefficient equation $c=2b+a=2-p-3q$ implies
$$
 2(|a|+|b|)\ \ge\
 2+|2q-1|-|2p-1|+|a+e(q)-e(p)|. \tag{1}
$$

To check this put $U=2p-1,V=2q-1$. Since $2c=-U-3V$,
$$
 L=|c|+|U|-|V|\ \ge\ (|U|+|V|)/2\ \ge\ 1 .
$$
If $L\ge2$, its parity gives $L\ge2+|e(q)-e(p)|$, so (1) follows from $2(|a|+|b|)\ge |c|+|a|$. If $L=1$, then $U=-V=\pm1$, so $c=e(p)-e(q)=\pm1$. The last term in (1) is $2|b|$ and $|a|\ge1$.

Sum (1). Include the constant term and any terms of exponent above $h$ using $2b_0+\sum_{i\ge1}a_i=2-3q_0$ and the triangle inequality. This gives
$$
 2M\ge 2h+|2q_h-1|-|2q_0-1|
          +|2-3q_0+e(q_h)-e(q_0)|.
$$
The last absolute value is at least $|2q_0-1|$ by considering $q_0\le0$ and $q_0\ge1$. Hence $2M\ge2h+1$, as required. This rules out the proposed deletion and proves sharpness for the whole-branch strategy.

## Independent finite check

Run `python3 -IBO ternary.py`. At each rooted subtree and for each root state (first color, second color or deleted) and deletion count, a bit set stores all possible first-color sizes. A child may be joined unless both endpoints have the same undeleted color. Adding the two counts in all such combinations exhausts the possibilities. This checks the interpolation interval for all 20,299 rooted shapes through order 13, generated as multisets of smaller branches, and the sharp examples through height seven (3,280 vertices). The script also checks (1) for $|p|,|q|\le25$ and $|b|\le20$. Neither bound depends on these finite tests.
