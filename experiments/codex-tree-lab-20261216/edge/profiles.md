# Smooth local limits at arbitrary bounded positive activities

**Proposed theorem.** Let $X$ be the size of an independent set in an $n$-vertex forest, chosen with probability proportional to $\lambda^X$. Set $\mu=EX$, $\sigma^2=\operatorname{Var}X$ and $Y=(X-\mu)/\sigma$. Fix a compact activity interval $[l,L]\subset(0,\infty)$. We may enlarge it so $L\ge1$. All assertions hold uniformly on this interval.

1. For every $u>0$ we have $E e^{u|Y|}\le C_u$ for $n\ge1$. For some $r>1$ and $c>0$,
$$
       |E e^{itY}|\le \exp[-c\min(t^2,|t|^r)]
                              \quad (|t|\le\pi\sigma).             \tag{1}
$$
2. Along **any** sequence of growing forests for which $Y$ converges weakly, the limit has mean zero, variance one and a density $f$ which is strictly positive on the whole real line and extends to an entire function. For every fixed integer $j\ge0$, writing $p_k=\Pr(X=k)$, extended by zero, and $\Delta p_k=p_{k+1}-p_k$,
$$
    \sup_{k\in\mathbb Z}
    \left|\sigma^{j+1}\Delta^j p_k-
                 f^{(j)}((k-\mu)/\sigma)\right|\longrightarrow0 .       \tag{2}
$$
Such a convergent subsequence always exists by tightness. In particular for each fixed $B>0$, $p_k\asymp_B 1/\sigma$ on $|k-\mu|\le B\sigma$ for all sufficiently large orders, whether or not a limiting law is specified.

This is a local limit statement without any assumption that the limit is Gaussian. The new part of the Fourier argument is a norm bound on a forest selected according to the variance scale. It builds on the [cut by subtree variance](beyond.md) and the [path-product estimate](../curvature/runs-upper.md).

## 1. Variance and exponential moments

Use the notation of [the forest upper bound, §3](../curvature/runs-upper.md). For a vertex $v$ let $t_v$ be its occupation probability in the descendant subtree, $D_v$ the difference of the two conditional means given it occupied and vacant, and $H_v=\sum_{w}-\log(1-t_w)$ over its children. Then
$$
 U_v=\sqrt{t_v}D_v,\qquad U=b-AU,\qquad
 b_v=\sqrt{t_v},\qquad A_{vw}=\sqrt{t_vt_w}
$$
on parent-child pairs, with $A$ otherwise zero. The row sums of squares are bounded by $L$, and with
$$
 \eta=L/(1+L),\qquad
 s=2+8(1+L)^{1/3}\log(1+L),\qquad r=\frac{s}{s-1},
$$
the entries are at most $\eta$ and each row has sum of $s$th powers at most one. In particular $1<r<2$.

By the variance identity, since the probability of a vacant parent and $1-t_v$ are bounded away from zero,
$$
        \sigma^2\asymp E_0=\sum_v U_v^2,\qquad \sigma^2\ge c n .
$$
The second inequality follows from [the bipartition lower bound](martingale.md). Both comparisons hold on every descendant subtree separately under its own law, with the same $U_v$ as in the original forest.

Set $E_v=\sum_w U_w^2$ over the children. Cauchy–Schwarz in $D_v=1-\sum_w\sqrt{t_w}U_w$ gives
$$
      D_v^2\le 2+2H_v E_v,\qquad \sum_v E_v\le E_0,\qquad
      t_v\le L e^{-H_v}.
$$
For every fixed $u>0$ this implies
$$
               \sum_v t_v D_v^2 e^{u|D_v|/\sigma}\le C_u \sigma^2.
$$
Indeed $|D_v|/\sigma\le C(1+\sqrt{H_v})$ and $(1+H)e^{-H+C u\sqrt H}$ is bounded on $H\ge0$.

Reveal vertices in parent-before-child order. Each martingale increment $Z_v$ in the conditional expectation of $X$ has modulus at most $|D_v|$, conditional mean zero and conditional second moment at most $t_v D_v^2$. The elementary bound $e^x\le1+x+x^2e^{|x|}/2$ gives
$$
 E(e^{\pm u Z_v/\sigma}\mid \text{past})
     \le \exp\left(\frac{u^2 t_v D_v^2}{2\sigma^2}
                                    e^{u|D_v|/\sigma}\right).
$$
Iterate the deterministic bounds to obtain the claimed two-sided exponential moments. This also gives $E(X-\mu)^4\le C\sigma^4$.

If $X'$ is an independent copy, then
$$
 |E e^{ivX}|^2=E\cos(v(X-X'))
                \le 1-v^2\sigma^2+C v^4\sigma^4
$$
by the cosine remainder bound and the fourth moment. Consequently for some $c_0>0$ we have
$$
                  |E e^{ivX}|\le e^{-c\sigma^2v^2}
                         \quad\text{if }|v|\sigma\le c_0 .        \tag{3}
$$
The empty forest satisfies (3) as well.

## 2. How much variance survives a cut?

Let $S_v$ be the sum of $U_w^2$ in the full subtree at $v$, including $v$. For $m>0$ define
$$
 T(m)=\sum_{v:S_v\le m} U_v^2,\qquad Q=T(m)+n.
$$
We claim
$$
               Q\ \ge\ c E_0\min\{1,(m/E_0)^{1-r/2}\}.           \tag{4}
$$

Call the forest induced by vertices with $S_v>m$ the upper forest $H$. It contains all ancestors of its vertices. If it is empty the assertion is immediate. Otherwise let $J$ be its number of leaves, meaning vertices with no children still in $H$. At each such leaf,
$$
          m<S_v\le C\left(1+\sum_{w\text{ child of }v} S_w\right)
$$
by the bounded row sum of squares and $U=b-AU$. The child subtrees here are disjoint and contained in the deleted portion, so $mJ\le C Q$.

On $H$ the equation for $U$ is $(I+A_H)U_H=e$, where $e$ is $b_H$ minus the contributions from children outside $H$. Thus $\|e\|_2^2\le C Q$ by the same row bound and disjoint row supports.

The [inverse norm proof](../curvature/runs-upper.md) gives
$$
                  \|(I+A_H)^{-1}\|_2\le C J^{1/2-1/s}.
$$
Indeed the only use of the number of vertices in each product group there is to bound the size of an antichain. Every vertex in an antichain has a distinct leaf below it, allowing the replacement by $J$ even if some paths in $H$ are very long. Therefore
$$
                   E_0\le T(m)+C J^{1-2/s}Q
                           \le C' (Q/m)^{1-2/s}Q ,
$$
using $J\ge1$. Solving this inequality gives (4) since $1/(2-2/s)=r/2$.

## 3. From (4) to Fourier decay

Fix $0<|v|\le\pi$. Use $m=c_1/v^2$ with $c_1>0$ small. Condition on all vertices of $H$. The remaining independent components are rooted descendant subtrees, either unrestricted or with their roots forced vacant. In the latter case use the forest of child subtrees instead. Every conditional variance is at most $Cm$, so (3) applies by choosing $c_1$ small enough.

The sum of the conditional variances is at least $c T(m)-C n$. Indeed, losing a forced root in a component of energy $S$ leaves energy at least $cS-1$, by $S_v\le C(1+\sum S_w)$ from §2. All remaining energies are comparable to the variances of the corresponding forests. Multiplication in (3) and averaging thus give
$$
           |E e^{ivX}|\le \exp(-c_2 v^2 T(m)+C_2 v^2 n).
$$
The [bipartition Fourier bound](martingale.md) also gives $\exp(-c_3 v^2 n)$ on the entire lattice frequency interval. This latter argument requires only a compact interval of positive activities. Take a sufficiently small positive power of the first bound times the complementary power of the second. The result is $\exp(-c_4 v^2 Q)$. With $t=\sigma v$ and (4) this proves (1).

## 4. Entire densities and all lattice differences

For a weakly convergent sequence, uniform exponential moments give convergence of all moments, so the limit has mean zero and variance one. Its characteristic function obeys (1) for every real $t$ since $\sigma\to\infty$. The Fourier inversion integral for $f$ converges locally uniformly for complex arguments, with any derivative, because $r>1$. Thus $f$ is entire.

Lattice inversion in the variable $t=\sigma v$ gives (2). After extending the prelimit integral by zero outside $[-\pi\sigma,\pi\sigma]$, the factor for the scaled differences is $\sigma^j(e^{-it/\sigma}-1)^j$, bounded by $|t|^j$ and tending to $(-it)^j$. Apply dominated convergence using (1), taking the absolute integral of the difference before the unit phase. This gives uniformity in $k$.

## 5. Why the limiting density is strictly positive

A nonnegative entire density could have isolated real zeros. We rule them out here by finding a convolution inside the limit.

For an oriented edge $vw$ in a tree let $V(w\to v)$ be the variance of the size on the component containing $w$ after deleting the edge, with the ordinary law on that component. If the tree has variance $V$ then for every vertex $v$,
$$
       c\sum_{w\sim v} V(w\to v)\le V
                       \le C\left(1+\sum_{w\sim v}V(w\to v)\right).
                                                               \tag{5}
$$
Root at $v$ and use the comparison with energy and $S_v\le C(1+\sum S_w)$ from §2. The same estimate applies to either side of a deleted edge, rooted at the cut endpoint.

For $V$ large enough there is a vertex $v$ such that its incident components split into two collections, each with total variance at least $\delta V$, for some absolute $\delta>0$ depending only on the activity interval. Indeed their total at any vertex is at least $c' V$ by (5). Choose $\delta$ so small that $3\delta<c'$ and $C\delta<c'/4$. If no split exists at that vertex, one component must have variance at least $(c'-\delta)V$, and all remaining components together have variance below $\delta V$. To see this, a single component of variance at least $\delta V$ suffices if the rest also reach $\delta V$. If none does, accumulating until the first crossing gives one part of variance below $2\delta V$ and enough left for another.

If every vertex lacks a split, point from each vertex toward its large component. A finite tree then contains two adjacent vertices pointing at each other. At either such vertex, removal of that edge leaves a side with variance at most $C(1+\delta V)$ by (5) on the smaller tree. The other endpoint's choice requires at least $(c'-\delta)V$ on that same side, a contradiction for large $V$.

In a forest, if no tree accounts for more than half the variance, partition the trees into two collections of variance at least a quarter of the total, by the same accumulation argument. Otherwise apply the vertex split to the largest tree and condition on this vertex being vacant, an event of probability at least $1/(1+L)$. Under that event all remaining components have their ordinary independent laws. Assign the other trees arbitrarily between the two collections. In both cases the size, conditional on an event of probability bounded below, is a sum of two independent forest sizes with variances comparable to $\sigma^2$.

Along a further subsequence take limits of the two standardized laws, their standard deviations divided by $\sigma$, the conditioning probabilities, and the shift in the conditional mean divided by $\sigma$. The shift is bounded by Cauchy–Schwarz because the event has probability bounded below. Both component orders tend to infinity since their variances do. By §4 both limiting summands have entire densities after scaling by their positive limiting factors. Their convolution is continuous and strictly positive everywhere, since each summand density is positive except on an isolated set. Indeed each density is bounded and continuous by Fourier inversion, and the convolution integrand at any point is positive almost everywhere.

The original limiting law dominates a positive multiple of this translated convolution as a measure, by testing against nonnegative continuous bounded functions before passage to the limit. Domination holds pointwise by continuity of both densities. This proves strict positivity of $f$. The two-sided estimate after (2) now follows by contradiction and subsequence extraction, also taking a convergent subsequence of $(k-\mu)/\sigma$ in the specified compact window.

## 6. An obstruction in terms of limiting laws

The uniform exponential moments make a further change of activity legitimate. Suppose the activities tend to $\lambda_0>0$ along a sequence with limiting standardized density $f$. Let $\theta$ be fixed and replace each activity by $\lambda\exp(\theta/\sigma)$. The size in the **old** standardized coordinates converges under the new law to the density
$$
               f_\theta(x)=e^{\theta x}f(x)\bigg/
                         \int_{\mathbb R} e^{\theta y}f(y)\,dy .
$$
This follows by uniform integrability, including the first two moments. Standardizing by the new mean and standard deviation thus gives the corresponding translate and rescaling of $f_\theta$ as another limiting density at the same limiting activity.

The mean of $f_\theta$ is continuous and strictly increasing in $\theta$, with derivative the positive variance. Its range is the whole real line. Indeed the logarithm of the normalizing integral has this mean as derivative, and cannot be bounded above by a line of any fixed slope at either end, since $f$ is strictly positive on the whole line. Exponential tilting preserves the second derivative of the log-density at each point, and positive scaling preserves its sign. A point of nonnegative log-curvature can therefore be moved to the mean of another limiting law.

In particular, if a sequence of growing forests has breaks at ranks equal to their means, with the corresponding activities tending to $\lambda_0>0$, some limiting density at that activity satisfies $(\log f)''(0)\ge0$. Conversely, a limiting density at that activity with **strictly** positive log-curvature anywhere gives a sequence of intervals of $\Omega(\sigma)$ consecutive breaks. For these claims apply (2) through order two to get, uniformly with $x_k=(k-\mu)/\sigma$,
$$
       \sigma^4(p_{k-1}p_{k+1}-p_k^2)
            = (ff''-(f')^2)(x_k)+o(1).
$$
The first claim uses subsequence extraction. The second uses a compact interval of strict positivity and the cancellation of the common activity weights. A point of zero curvature alone does not imply a break.

## Scope and checks

The restriction to compact positive activities is essential to the uniformity claimed here. In the [longest-run construction](../curvature/runs-lower.md) the activities diverge, and the limiting density can have compact support.

Run [profiles.py](profiles.py) with Python 3.9 or later.

~~~
python3 -IB profiles.py
~~~

This is a finite check of the conditional variance split and of the leaf count used in (4). The analytical assertions require mathematical review.
