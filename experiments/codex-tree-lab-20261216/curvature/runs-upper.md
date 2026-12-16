# An upper bound for every forest

For a nonempty forest $F$ let $i_j$ count its independent sets of size $j$, let $\alpha$ be its independence number, and call $1\le j<\alpha$ a break when $i_j^2<i_{j-1}i_{j+1}$. Let $R(n)$ be the maximum number of consecutive breaks in any forest of order $n$, with zero allowed. All logarithms here are natural.

**Proposed theorem.**
$$
        \limsup_{n\to\infty}\frac{R(n)\log\log n}{n}\le \frac{\log 2}{6}.
$$

The upper bound holds also for runs of weak inequalities $i_j^2\le i_{j-1}i_{j+1}$. The [lower construction](runs-lower.md) attains the order of growth with strict inequalities. There is no claim that this upper constant is best.

The proof below is self-contained. The idea is to choose a cutoff activity $L$ tending slowly to infinity. Below its mean, log-convexity forces a run to be short by a variance estimate. Above the mean there are few ranks by an entropy estimate. The cube in the useful choice $L=(\log n)^{3-o(1)}$ comes from the fact that two highly occupied child roots sharply suppress the occupation of their common parent.

## 1. A run whose middle is a mean

At activity $\lambda>0$ choose an independent set $I$ with probability proportional to $\lambda^{|I|}$. Denote its size by $X$, mean by $\mu_\lambda$ and standard deviation by $\sigma_\lambda$. The probabilities $p_j=\Pr(X=j)$ have the same break inequalities as $i_j$, since the activity and partition function factors cancel. The mean increases continuously from 0 to $\alpha$, with derivative $\sigma_\lambda^2>0$ in $\log\lambda$.

Any interval of consecutive breaks contained in $[1,\mu_L]$ has length at most
$$
                   20\left(1+\sup_{0<\lambda\le L}\sigma_\lambda\right).
                   \tag{1}
$$

If necessary drop its last rank to leave an odd number $2m+1$ of ranks centered at an integer $j$. Tilt to $\mu_\lambda=j$, so $\lambda\le L$. With $B=\lceil 2\sigma_\lambda\rceil$, Chebyshev's inequality gives some $k$ within distance $B$ of $j$ having $p_k\ge 3/[4(2B+1)]$. If $m>B$, at least one neighbor of $k$ has mass at least $p_k$. Continue in that direction. The successive ratios cannot decrease in that direction by log-convexity, so at least $m-B+1$ ranks have probability at least $p_k$. Their total is at most one. This gives (1), and the case $m\le B$ satisfies it immediately.

## 2. A matrix estimate from paths

Consider a rooted forest with a nonnegative matrix $A$ supported on edges directed from parents to children. Suppose that every entry is at most $\eta<1$ and each row satisfies $\sum_w A_{vw}^s\le1$. For $s\ge4$, $1/2\le\eta<1$, and $n$ vertices, the Euclidean operator norm satisfies
$$
              \|(I+A)^{-1}\|_2
                \le \frac{4}{1-\eta}\, n^{1/2-1/s}.                \tag{2}
$$

Indeed $A$ is nilpotent, and the absolute values of entries of the inverse are the products of edge weights on the unique downward paths, with the empty product equal to one and unrelated pairs contributing zero. In the matrix of those products group the positive entries by
$$
                \eta^{j+1}<\text{product}\le\eta^j,
                     \qquad j=0,1,\ldots
$$

In a group each column contains at most one entry, because extending a path by even one edge decreases the product by a factor of at most $\eta$. In a fixed row the descendants contributing to one group form an antichain, meaning none is an ancestor of another. On **any** such antichain the sum of the $s$th powers of path products is at most one. Send a unit of mass from the row vertex down the tree, passing a fraction $A_{vw}^s$ along edge $vw$. Stop at antichain vertices. No vertex sends more mass than it receives.

Thus each row has at most $\min(n,\eta^{-s(j+1)})$ entries in the group. Disjoint row supports bound its norm by
$$
                    \eta^j \sqrt{\min(n,\eta^{-s(j+1)})}.
$$

Sum these bounds. For the initial range $\eta^{j+1}\ge n^{-1/s}$ use the second term of the minimum. Reading backwards, the bounds form a geometric sequence with ratio $\eta^{s/2-1}\le\eta$ and first term at most $\eta^{-1}n^{1/2-1/s}$. In the remaining range use the first term, giving a decreasing geometric sequence with ratio $\eta$ and the same upper bound on its first term. Since $\eta^{-1}\le2$, this proves (2). The argument also bounds the norm of the entrywise absolute value, which suffices for either sign of $A$ in the inverse.

## 3. A variance estimate with explicit activity dependence

For all $L\ge1$ set
$$
 \eta=\frac{L}{1+L},\qquad
 s=2+8(1+L)^{1/3}\log(1+L).
$$
Then $s\ge4$. We claim that uniformly over all $n$-vertex forests and all $0<\lambda\le L$,
$$
                   \sigma_\lambda\le 4(1+L)n^{1-1/s}.              \tag{3}
$$

Root each tree arbitrarily. Let $t_v$ be the occupation probability of vertex $v$ in the subtree rooted there under its own law. Given its parent vacant, $v$ is occupied with probability $t_v$. Given its parent occupied, it is vacant. Write $D_v$ for the difference of mean subtree sizes given $v$ occupied and vacant, respectively. Conditioning at a root gives, with $w$ running over its children,
$$
 \frac{t_v}{1-t_v}=\lambda\prod_w(1-t_w),\qquad
 D_v=1-\sum_w t_wD_w,\qquad
 H_v=\sum_w-\log(1-t_w).
$$

Reveal the occupation indicators $\xi_v$ in parent-before-child order and let $J_v$ indicate that the parent is vacant, with $J_v=1$ at roots. The increment of the conditional expectation of $X$ is $(\xi_v-J_vt_v)D_v$, since the remaining subtrees are conditionally independent. The increments are orthogonal. In particular, with $U_v=\sqrt{t_v}D_v$,
$$
 \sigma_\lambda^2
   =\sum_v E[J_v]t_v(1-t_v)D_v^2
   \le\sum_v U_v^2.
$$
We have $U=b-AU$ where $b_v=\sqrt{t_v}$ and $A_{vw}=\sqrt{t_v t_w}$ on the directed edges. These entries are at most $\eta$, and
$$
          \sum_w A_{vw}^2\le t_v H_v\le L e^{-H_v}H_v\le L .
$$

Call a vertex high if $t_v>\beta=1-1/(2(1+L)^{1/3})$. A high vertex has at most one high child. Indeed its odds exceed $(1+L)^{1/3}$, while each high child adds a factor greater than $2(1+L)^{1/3}$ to the product of inverse vacancy probabilities. Two of these would force $\lambda>L$ in the first recursion.

Every row therefore has at most one edge between high vertices. On every other edge $A_{vw}\le\sqrt{\beta}$. Consequently
$$
       \sum_w A_{vw}^s
        \le\eta^s + L\beta^{(s-2)/2}
        \le\eta+\frac{L}{(1+L)^2}<1 ,
$$
using $\log\beta\le\beta-1$. Now (2) and $\|b\|_2\le\sqrt n$ prove (3).

## 4. How many ranks can lie beyond the mean?

Let $\mathcal H$ denote the entropy of the weighted random independent set at $L>1$. Its partition function $Z$ is at least $L^\alpha$. Thus
$$
    (\alpha-\mu_L)\log L\le\log Z-\mu_L\log L=\mathcal H
                       \le n\log 2.                               \tag{4}
$$
We can halve the leading constant in this last bound as $L\to\infty$.

There is a matching of $\nu=n-\alpha$ edges in a forest. For a quick induction, an isolated vertex increases $\alpha$ by one. Otherwise take a leaf and its neighbor. A maximum independent set can be chosen to contain the leaf, by replacing its neighbor if necessary. Removing the pair therefore reduces $\alpha$ by one, and their edge can be added to the matching found by induction.

Group the vertices into these edges and all unmatched singletons, giving $\alpha$ groups. An independent set takes at most one vertex per group. Encode it by the list of occupied groups and at most one additional binary digit per matched edge. With $H_2(u)=-u\log u-(1-u)\log(1-u)$ and the usual endpoint convention, entropy subadditivity and concavity give
$$
              \mathcal H
                 \le \nu\log 2
                 +\alpha H_2\left(\frac{\alpha-\mu_L}{\alpha}\right)
                 \le n\left(\tfrac12\log 2+o(1)\right).
$$
Indeed $\alpha\ge n/2$, so by (4) the argument of $H_2$ tends uniformly to zero as $L\to\infty$.

## 5. Optimizing the cutoff

Fix $0<\epsilon<3$ and take $L=(\log n)^{3-\epsilon}$. Then
$$
        s=O((\log n)^{1-\epsilon/3}\log\log n),\qquad
        (1+L)n^{-1/s}=o(1/\log\log n).
$$

By (1) and (3) the part of any run at or below $\mu_L$ has length $o(n/\log\log n)$. The part above it has at most $\alpha-\mu_L$ ranks, since $\alpha$ itself is excluded. By (4) and the refined entropy bound this is at most
$$
           \left(\frac{\log 2}{2(3-\epsilon)}+o(1)\right)
                 \frac n{\log\log n}.
$$
Send $\epsilon$ down to zero to finish.

## Finite checks

Run [runs-upper.py](runs-upper.py) with Python 3.9 or later.

~~~
python3 -IB runs-upper.py
~~~

The replay covers 873 increasing parent arrays of orders one through six, representing all rooted forests of these orders, with repeats. It checks 23,425 independent-set encodings, 2,619 weighted laws at activities $1/3,5,40$, the full variance identity and antichain costs at $s=128$. A seven-vertex example shows that the same matrix with exponent two can fail the row test. The proof of the asymptotic bound is independent of these finite checks.
