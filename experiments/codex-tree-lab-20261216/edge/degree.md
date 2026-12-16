# The Gaussian threshold at each maximum degree

**Proposed theorem.** Let $X$ be the size of a random independent set, with sets weighted by $\lambda^X$ at a fixed $\lambda>0$. For an integer maximum degree bound $\Delta\ge3$ put
$$
 d=\min(\Delta-1,5),\qquad
 \lambda_d=\frac{1/\sqrt d}{(1-1/\sqrt d)^{d+1}}.
$$
The standardized size converges to a standard normal along **every** sequence of forests of maximum degree at most $\Delta$ and order tending to infinity if and only if $\lambda\le\lambda_d$. For every $\lambda>\lambda_d$, trees of maximum degree at most $d+1$ already give a non-Gaussian limit.

| Degree bound | $d$ | Threshold, approximately |
|---|---|---|
| 3 | 2 | 28.14214 |
| 4 | 3 | 18.09327 |
| 5 | 4 | 16 |
| 6 or more | 5 | 15.67368 |

For maximum degree at most two, every fixed positive activity gives a Gaussian limit for growing forests. All the Gaussian conclusions also hold for the corresponding lattice probabilities and fixed finite differences by [the profile theorem](profiles.md).

The [power estimates](powers.md) give the variance crossover on both sides of each threshold. The key to respecting the degree limit in the counterexamples is to start the shrinking-odds construction from two ordinary even paths in almost all cases.

## 1. The positive side

For $\Delta\ge6$ this is the [critical theorem](critical.md). For $d=2,3,4$, root each nontrivial tree at a leaf, so there are at most $d$ children everywhere. Use the weights from [the bounded-degree power comparison](powers.md) at $p=1/\sqrt d$ and $s=2$. In the notation there, $U=b-AU$ with $\|A\|_2\le1$, disjoint row supports, $b_v$ bounded above and away from zero, and $U_v$ comparable in modulus to the difference $D_v$ of the two conditional means in the subtree. This holds uniformly on compact subintervals of $(0,\lambda_d]$. Indeed the subtree occupation probabilities are bounded away from zero when the degree is bounded. For rows with at most one child the same properties hold at arbitrary fixed positive activity by taking $U=D$, $b_v=1$ and $A_{vw}=t_w$, the child's occupation probability in its subtree.

For clarity, here is how to apply [the critical argument](critical.md). We have $E_0=\sum U_v^2\asymp\sigma^2$ and $E_0\ge c n$ for $n$ vertices and standard deviation $\sigma$. Unroll the equation at one vertex to depth $j=1,\ldots,k$. For fixed $k$ each sum involving $b$ is bounded by a constant depending on $k$, by bounded branching. The remainder involves only descendants at distance $j$, with row norm at most one. At one of the $k$ disjoint levels the squared norm of $U$ there is at most $E_0/k$. Letting $n$ grow and then $k$ grow yields $\max_v D_v^2=o(E_0)$.

Thus the sum of fourth moments of the size martingale increments is $o(E_0^2)$. The sum of conditional variances divided by its expectation converges to one in $L^2$ by the same covariance estimate as in [§4 of the critical argument](critical.md). In detail, the covariance of two parent vacancy indicators is bounded by $(\lambda/(1+\lambda))^j$ at distance $j$ in the same tree, by propagating along their path. Different components are independent. Terms at parent distance at least $k$ therefore contribute at most $C(\lambda/(1+\lambda))^k E_0^2$ to the variance of the sum. The others contribute at most $C_k E_0\max_v D_v^2$ by bounded degree. The [characteristic-function telescope](martingale.md) proves the claimed normal limit.

## 2. A pair of finite starting trees

Now fix $d\in\{2,3,4,5\}$. For $\lambda\ge\lambda_d$ write
$$
        \lambda=r(1+r)^d,\qquad p=\frac{r}{1+r},\qquad
        a=dp,\qquad c=\frac1{1+a}.
$$

For an even path on $2j$ vertices rooted at an endpoint let $R_j$ be its root occupation odds and $D_j$ the difference of the mean sizes given root occupied and vacant, in that order. Start with $R_0=D_0=0$ for the recursions. Adding two path vertices gives
$$
 R_j=\frac{\lambda(1+R_{j-1})}{\lambda+1+R_{j-1}},\qquad
 D_j=\frac{R_j}{\lambda}+
     \left(1-\frac{R_j}{\lambda}\right)
     \frac{R_{j-1}}{1+R_{j-1}}D_{j-1}.
$$
The second identity follows by taking the logarithmic derivative of the odds with respect to the activity, since those odds are the ratio of the two conditional partition functions. Inductively
$$
       j-\frac{\sum_{i=1}^j i^2}{\lambda}\le R_j\le j,\qquad
       0\le D_j\le\frac{(j+1)(2j+1)}{6\lambda}.                  \tag{1}
$$
Indeed each odds step loses at most $j^2/\lambda$ compared with adding one, and in the difference recurrence use $R_{j-1}/(1+R_{j-1})\le(j-1)/j$.

The odds increase to the positive solution of $R(1+R)=\lambda$, which exceeds $r$. Let $m$ be the first index with $R_m\ge r$. Take as $T_0^-,T_0^+$ the paths of orders $2(m-1),2m$ if $m\ge2$.

If $m=1$ then $r<1$, so $d=5$. Keep the two-vertex path as $T_0^+$. For $T_0^-$ give its root one additional child, the root of a tree $W$ with five two-vertex paths attached to it. Write $s_0=1+R_1$. Then $W$ has root odds $w=\lambda/s_0^5$ and difference $1-5\lambda/((1+\lambda)(1+2\lambda))>0$. Thus the new root odds are $R_1/(1+w)$ and its difference is at most $D_1$. We have $15/32<w<1$, using $\lambda>15$, $s_0<2$, and $\lambda=r(1+r)^5\le R_1 s_0^5$. The new odds are less than $32/47<0.8<r$.

For either initial pair let $u_0^\pm$ be their root odds and put $\delta_0=u_0^+/u_0^- -1$. Then
$$
              0\le \delta_0\le1,\qquad p\delta_0\le2/3 .         \tag{2}
$$
For adjacent even paths, $R_2/R_1<2$ and the ratios decrease, since the map giving the next odds divided by its input is decreasing for positive input. Also $\delta_0\le1/R_{m-1}\le1/(r-1)$ when $r>1$, since $R_m\le 1+R_{m-1}$. This gives the second bound for $r\ge2$ by monotonicity of $r/(r^2-1)$. For $r\le2$ it follows from $p\le2/3$. In the exceptional case $\delta_0=w<1$.

## 3. Bracketing all the way up

As in [the critical construction](sharp.md), at each level join a new root to $d$ children, taking $i$ copies of $T_j^+$ and $d-i$ copies of $T_j^-$. Their new root odds are
$$
           \lambda(1+u_j^+)^{-i}(1+u_j^-)^{-(d-i)}
                    \quad (0\le i\le d).
$$
These nonincreasing values bracket $r$. Choose two consecutive values bracketing $r$ for the next pair, ordered by increasing odds. If equality occurs we may use identical copies for both. Then
$$
      \delta_{j+1}=\frac{u_{j+1}^+}{u_{j+1}^-}-1
           \le \frac{1+u_j^+}{1+u_j^-}-1
           =\delta_j\frac{u_j^-}{1+u_j^-}\le p\delta_j.
$$
For each child occupation probability $t$ at height $j$, using $r/(1+\delta_j)\le u_j^\pm\le r(1+\delta_j)$ gives
$$
       \frac1{1+\epsilon_j}\le\frac tp\le 1+\epsilon_j,\qquad
                       \epsilon_j=(1-p)\delta_0 p^j.              \tag{3}
$$

We must ensure the mean differences grow, since matching the odds alone may not give an observable fluctuation. Use $D_j^\pm$ for the differences on the two trees and define
$$
                  Y_j^\pm=\frac{c-D_j^\pm}{c(-a)^j}.
$$
With $t_i,Y_{j,i}$ the child data of either new tree, the recurrence $D'=1-\sum_i t_iD_i$ gives
$$
 Y_{j+1}=\sum_i\frac{t_i}{a}Y_{j,i}-
                   \frac{\sum_i t_i/a-1}{(-a)^j}.                \tag{4}
$$
The sum of the weights lies in the interval from (3). At height one we have the sharper lower bound
$$
      Y_1^\pm\ge 1-\frac{(m+1)(2m+1)}{6\lambda c}
                              \frac{m}{(m+1)p}=:z .
$$
Indeed (4) at $j=0$ is one minus the weighted sum of the initial differences divided by $c$. Use (1) and $t_i\le m/(1+m)$.

We verify below that
$$
                      \frac z2-\frac{(1-p)\delta_0}{d-1}
                                           >\frac1{100}.         \tag{5}
$$
It follows by induction that $\min_\pm Y_j^\pm>1/100$ for $j\ge1$. As long as the lower bound is positive, its next update in (4) is at least the previous bound divided by $1+\epsilon_j$, minus $\epsilon_j/a^j$. All the divisions starting at $j=1$ retain a factor at least $\exp(-\sum_{j\ge1}\epsilon_j)=\exp(-p\delta_0)>1/2$, by (2) and $\log 2>2/3$. The sum of the subtracted errors is at most $(1-p)\delta_0/(d-1)$. This proves the induction.

Both $Y_j$ sequences are bounded since $1+\max_\pm |Y_j^\pm|$ increases by a factor of at most $1+\epsilon_j$ each time and $\sum_j\epsilon_j\le1$. For fixed activity they converge to a common $Y_\infty>0$. Indeed the two new child lists differ in at most one entry. Subtracting (4) gives
$$
          |Y_{j+1}^+-Y_{j+1}^-|
            \le \frac1a |Y_j^+-Y_j^-|+O(\epsilon_j).
$$
Here we used $t_i\le1$, $|t_i-p|\le p\epsilon_j$, and boundedness. As $a>1$, the differences are summable. Each next value differs from the interval spanned by the current pair by at most $O(\epsilon_j)$, proving convergence.

## 4. The numerical margin

For $r\ge4$ we have $m\le\lceil r\rceil+1\le r+2$ by (1). Indeed the total error bound at that index is at most
$$
       \frac{(r+2)(r+3)(2r+5)}{6r(1+r)^2}\le\frac{546}{600}<1.
$$
Each ratio $(r+2)/r$, $(r+3)/(1+r)$, $(2r+5)/(1+r)$ is decreasing. The first index giving this bound exceeds $r$ by at least one. Also
$$
       \frac{(m+1)(2m+1)}{6\lambda c}
       \le\frac{(r+3)(2r+5)}{2r(1+r)^2}\le\frac{91}{200}
$$
since $(1+dp)/(1+r)^{d-2}\le3$. Now $1/p\le5/4$ and $(1-p)\delta_0\le1/15$, proving (5).

For smaller $r$, [degree.py](degree.py) checks (5) with rational arithmetic. The ranges start at these lower bounds on $r,\lambda$, verified in the script by rational bounds on $1/\sqrt d$.

| $d$ | Start of $r$ range | Minimum activity used | Intervals | Lower bound on the left side of (5) |
|---|---|---|---|---|
| 2 | 2.41 | 28 | 16 | 0.027 |
| 3 | 1.36 | 18 | 27 | 0.064 |
| 4 | 1 | 16 | 30 | 0.010 |
| 5 | 0.80 | 15 | 32 | 0.092 |

For each interval $[l,u]$ of width at most $0.1$ ending at or below four, use $L=\max(\lambda_{\min},l(1+l)^d)$. Iterate the even-path odds at activity $L$ to the first index with odds at least $u$. This index bounds $m$ above, since the recurrence is increasing in both inputs. Use that upper bound in both occurrences of $m$ in the formula for $z$, $L$ for the denominator activity, and the extrema of $p=r/(1+r)$ for $1/p$ and $1/c$. Bound $\delta_0$ by one or, if $l>2$, by $1/(l-1)$. Each of the 105 intervals passes the strict test (5).

The starting indices $m$ at $\lambda_d$ are $3,2,2,1$ for $d=2,3,4,5$, respectively, with strict inequalities on both sides of the bracket. Thus each initial pair also works throughout some open interval around the threshold by continuity. The positive margin in (5) persists there, as does $p\delta_0<2/3$ at those starting pairs. All the resulting upper and lower bounds for the $Y_j^\pm$ are uniform on a sufficiently small such interval.

## 5. Variance lower bounds at every order

Uniformly near $\lambda_d$ and also for each fixed $\lambda\ge\lambda_d$, the orders of $T_j^\pm$ lie between $d^j$ and $K d^j$ for a fixed $K$, by the bounded sizes of the two starting trees. The maximum degree is at most $d+1$, even when a parent is added above the root. By the previous estimates, for all sufficiently large $j$,
$$
                            |D_j^\pm|\ge c_1 a^j.
$$
In a tree of height $h$ produced by the construction, $d^{h-j}$ vertices are roots of copies at height $j$. These roots are distinct across heights. The [martingale variance identity](../curvature/runs-upper.md) gives a contribution at least $c_2 a^{2j}$ for each such vertex, since the root probabilities and the parent vacancy probabilities are bounded away from zero and the former also from one.

Choose the largest integer $h$ with $K d^h\le n$. Pad the tree to order $n$ by attaching a path at its root and rooting at the far end of the path, leaving all descendant data inside the original tree unchanged. For large $n$ the variance is at least a constant times
$$
         d^h\sum_{j=j_0}^h (d p^2)^j
                \ \asymp\ n\sum_{j=0}^{\lfloor\log_d n\rfloor}
                                          (d p^2)^j .            \tag{6}
$$
Only boundedly many terms were added or removed at each end, and the ratio $dp^2$ ranges over a compact positive interval. The constant can be chosen uniformly near the threshold. This supplies the lower bound in [the variance crossover](powers.md).

## 6. A non-Gaussian limit above the threshold

For fixed $\lambda>\lambda_d$ use the unpadded trees $T_h^-$ and the signed scale $-cY_\infty(-a)^h$. The result for their centered sizes follows by considering one fixed depth at a time.

Let $\xi_v$ be the occupation indicator, $J_v$ the indicator of a vacant parent, with $J_v=1$ at the root. By the [conditional expectation decomposition](martingale.md),
$$
          X-E X = \sum_v (\xi_v-J_v t_v)D_v .
$$
At level $\ell$ for fixed $\ell$ the coefficients $D_v$ divided by the signed scale converge to $(-a)^{-\ell}$, by convergence of $Y_j^\pm$. The probabilities $t_v$ tend to $p$. Thus the joint law on any fixed initial levels converges to the process with Bernoulli root of parameter $p$ and each child independently occupied with probability $p$ after a vacant parent, forced vacant otherwise. One can couple on those levels by common uniform random numbers.

In this infinite process let $N_\ell$ count occupied vertices at depth $\ell$, $q=p/(1+p)$, and let
$$
                 W_\ell=\frac{N_\ell-q d^\ell}{(-a)^\ell}.
$$
These form a martingale. Summing the limiting increments through depth $k$ gives $W_k-EW_k$ by the binomial conditional mean. Orthogonality and $D_j^\pm=O(a^j)$ bound the squared $L^2$ norm of the scaled finite-tree remainder beyond depth $k$ by
$$
            C\sum_{\ell>k}(dp^2)^{-\ell}+C(dp^2)^{-h},
$$
where the last term covers the interiors of the fixed starting trees. This tends to zero uniformly for $h>k$ as $k$ grows. The same tail estimate holds for the infinite process. Thus the signed, centered counts converge in law with convergence of variances to $W-EW$, where $W$ is the $L^2$ martingale limit. The initial Bernoulli root ensures positive variance.

For completeness, conditional on either initial state the limit has finite exponential moments of all orders by the conditional binomial Hoeffding bound, since $\sum_{\ell\ge1}(dp^2)^{-\ell}<\infty$. Let $M(t)$ be the largest conditional expectation of $e^{\pm tW}$ over both signs and states. Splitting into the $d$ independent branches conditional on the initial state gives $M(t)\le M(t/a)^d$. Iteration from the bounded values on $|t|\le1$ gives $\log M(t)=O(|t|^{\log_a d})$ at infinity. Since $a^2>d$, this growth is strictly smaller than quadratic, ruling out a nondegenerate Gaussian law. Taking even heights fixes the sign of the scale, so the standardized sizes have a non-Gaussian limit, as claimed.

## Replay

~~~
python3 -IB degree.py
~~~

The [companion proof](powers.md) uses a separate checker for the upper comparisons. The numerical tests do not certify the limiting arguments, which are proposed for review.
