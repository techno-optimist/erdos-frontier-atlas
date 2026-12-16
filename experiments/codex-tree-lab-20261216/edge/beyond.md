# Log-concavity survives past the Gaussian threshold

**Proposed separation theorem.** Let $\lambda_5=(1/\sqrt5)/(1-1/\sqrt5)^6$. In each finite forest $F$, give an independent set $I$ probability proportional to $\lambda^{|I|}$. Write $X=|I|$, $\mu_\lambda=E X$, $\sigma_\lambda^2=\operatorname{Var}X$ and $\alpha=\alpha(F)$. Define

$$
        A(\lambda)=\inf_{F\ne\varnothing}
                          \frac{\mu_\lambda(F)}{\alpha(F)} .
$$

The same infimum results from using only finite nonempty trees, by additivity over components. We propose the strict inequality

$$
                          b_{\rm lc}>A(\lambda_5)
$$

for the endpoint of guaranteed coefficient log-concavity from [Fang, Lu, Nevo, Yao and Zheng, §9](https://arxiv.org/pdf/2609.20961#page=17), for forests and therefore also for trees. More precisely, for every fixed $B>0$ there are $\epsilon>0$ and $n_0$ such that every forest on at least $n_0$ vertices has strictly log-concave independent-set counts at every integer rank in

$$
                1\le k\le \mu_{\lambda_5+\epsilon}
                                + B\sigma_{\lambda_5+\epsilon}.
$$

This is a genuine distinction from the [universal Gaussian threshold](critical.md). There are [non-Gaussian examples](window.md) for **each fixed** activity above $\lambda_5$, even arbitrarily close to it. Yet choosing activities tending down to $\lambda_5$ while increasing the order cannot give breaks near their respective means. The separation here is qualitative. It gives no numerical size of the gap.

## 1. A two-sided local limit

We prove that whenever $n\to\infty$ and $\lambda_n\to\lambda_5$, including from above, one has for every fixed integer $j\ge0$

$$
 \sup_{k\in\mathbb Z}\left|
  \sigma^{j+1}\Delta^j p_k-\varphi^{(j)}((k-\mu)/\sigma)\right|\longrightarrow0.
 \tag{1}
$$

Here $p_k=\Pr(X=k)$, extended by zero, $\Delta p_k=p_{k+1}-p_k$, $\varphi$ is the standard normal density and $\mu,\sigma$ refer to the current forest and activity. We make no monotonicity assumption on the orders or on the activities. They can be indexed by any common sequence.

The difficulty is the change in variance. The bound $O(n\log n)$ in [the critical local limit](local.md) need no longer hold in the varying-activity setting. Our replacement uses paths selected by **subtree variance**, with a separate selection at each Fourier frequency.

## 2. The estimates that persist

Recall the notation of [the critical proof](critical.md). Root each component and let $t_v$ be the occupation probability at the root of the descendant subtree at $v$. Set

$$
 h_v=-\log(1-t_v),\qquad
 H_v=\log\frac{\lambda_n(1-t_v)}{t_v}=\sum_{w\text{ child of }v}h_w,\qquad
 L_v=P(h_v)/t_v^2,
$$

using [the cubics $P$ and $f$](cutoff.md). With $D_v$ the conditional mean size difference between root occupied and vacant in the descendant subtree, put

$$
 U_v=D_v/\sqrt{L_v},\qquad
 b_v=1/\sqrt{L_v},\qquad
 U=b-AU,\qquad
 A_{vw}=t_w\sqrt{L_w/L_v}
$$

on parent-child pairs, zero elsewhere. Use $\mathcal E=\sum_v U_v^2$ and let $S_v$ be the sum of $U_w^2$ over the entire subtree rooted at $v$, including $v$.

The following estimates hold after ignoring finitely many terms of the sequence.

1. We still have $t_v L_v\asymp1$ and the row norm bound
$$
         \sum_w A_{vw}^2\le f(H_v)/L_v\le 1+o(1).
$$
Indeed $P(-\log(1-t))/t$ extends continuously and positively to the whole closed interval $0\le t\le\lambda_5/(1+\lambda_5)$, including the right endpoint by the strict outer check. This persists on a slightly longer interval. The first inequality uses the integer-degree comparison of the cubics, which imposes no activity constraint. The last follows by continuity and compactness from the scalar comparison at $\lambda_5$. The ratio tends uniformly to zero as $t\downarrow0$ since $f$ is cubic. Disjoint row supports give $\|A\|_2\le1+o(1)$.

2. There is a constant $\eta<1$ with $A_{vw}\le\eta$ on each edge. In fact
$$
 A_{vw}^2=P(h_w)/L_v\le(1+o(1))P(h_w)/f(h_w),
$$
since $H_v\ge h_w$ and $f$ is increasing. The strict quadratic comparison for one child in [the cubic proof](cutoff.md) bounds the last ratio strictly below one even at zero by continuity.

3. The variance remains comparable to $\mathcal E$, with $\mathcal E\ge cn$. The same comparison applies to each descendant subtree and every disjoint union of such subtrees under their own laws, since each $U_v$ uses only descendants. These assertions use the martingale identities, the two-sided bound on $t_vL_v$, and parent vacancy bounded below uniformly.

4. The standardized sizes still converge weakly to a standard normal. Here are the changes to [the critical argument](critical.md). In §2 of that argument the bound for each fixed power $A^j b$ is unchanged. The remainder at any of the first $k$ levels now costs an additional factor at most $(1+o(1))^k$ in norm. Taking $n\to\infty$ with $k$ fixed, then $k\to\infty$, still gives $\max_v U_v^2=o(\mathcal E)$. The fourth-moment bound in §3 uses only the first row inequality above and $t_vL_v\asymp1$. For the separation argument in §4 replace the upper activity bound $\lambda_5$ by a fixed larger bound, for example $16$. Neither the covariance estimates nor the characteristic-function telescope require an operator norm strictly below or equal to one. This proves the asserted weak limit along **every** such sequence.

In particular, for each $\delta>0$ there is $C_\delta$ such that for all sufficiently late activities in the sequence and for every descendant subtree, however small,

$$
                     U_v^2\le\delta S_v+C_\delta .               \tag{2}
$$

Indeed the $o(\mathcal E)$ estimate applies with the subtree itself as the input forest whenever its order tends to infinity. If (2) failed one could take offending subtrees with unbounded excess and indices tending to infinity. Their orders would tend to infinity after passage to a subsequence, a contradiction. All estimates above apply when subtree order and activity index vary at unrelated rates.

## 3. Retaining variance at a chosen scale

For $m>0$ put
$$
               T(m)=\sum_{v:S_v\le m} U_v^2 .
$$

For every fixed $\gamma>0$ we claim

$$
 T(m)+n\ \ge\ c_\gamma \mathcal E
              \min\left(1,(m/\mathcal E)^\gamma\right)
                 \qquad\text{for every }m>0.                     \tag{3}
$$

Consider the vertices with $m<S_v\le2m$. They form disjoint downward paths, allowing paths of one vertex, because two children of weight greater than $m$ would force the parent above $2m$. Along any such path define $e_v$ to be $b_v$ minus the contributions $A_{vw}U_w$ from all children $w$ outside this range. Cauchy–Schwarz and the bounded row norm give
$$
 |e_v|^2\le C\left(1+\sum_{w\text{ child outside the range}}U_w^2\right).
$$
On each path the remaining part of $A$ is a shift of norm at most $\eta$. Thus the sum of the $U_v^2$ on that path is bounded by $(1-\eta)^{-2}$ times the sum of its $|e_v|^2$.

Every child outside the range occurring here satisfies $S_w\le m$. All its descendants satisfy this as well. Consequently these outside-child subtrees, across **all** the paths, are disjoint and $\sum_w S_w\le T(m)$ over their roots. Substitution of (2) in the path estimate gives

$$
               T(2m)-T(m)\le C\delta T(m)+C'_\delta n .
$$

Choose $\delta$ so $1+C\delta\le2^\gamma$. When $m<\mathcal E$, iterate through $\lceil\log_2(\mathcal E/m)\rceil$ steps, at which point the left cumulative sum equals $\mathcal E$. The geometric sum gives (3). For $m\ge\mathcal E$ it is immediate.

In particular $\mathcal E\le n^{1+o(1)}$ along such sequences, by taking $m=1$ and using $T(1)\le n$. The dependence on $m$ in (3) will be more useful than this global estimate.

## 4. Fourier decay from conditional independence

Let $u$ be a frequency with $0<|u|\le\pi$. The bipartition argument of [the martingale proof, §5](martingale.md) gives

$$
                     |E e^{iuX}|\le e^{-c n u^2}.                 \tag{4}
$$

We also have the following small-frequency bound for a size $Y$ on any forest of variance $s^2$ at a sufficiently late activity from the sequence, with no order restriction:

$$
       |E e^{iuY}|\le e^{-c s^2u^2}\qquad
                 (|u|\le\pi,\quad |u|s\le1).                     \tag{5}
$$

For unbounded orders the proof of [the critical local estimate (6)](local.md) applies with the sequential weak limit above. In detail, for an independent copy $Y'$ the event $1\le |Y-Y'|/s\le2$ has probability bounded away from zero uniformly for all sufficiently late activities and all sufficiently large orders. Otherwise there would be a sequence contradicting weak convergence of the difference to a centered normal of variance two after scaling by $s$. Use $1-\cos x\ge c x^2$ on $|x|\le2$ in $1-|E e^{iuY}|^2=E(1-\cos(u(Y-Y')))$. For bounded nonzero orders use $Y=0,Y'=1$ and the cosine inequality up to $\pi$ instead, since those event probabilities are bounded below and $s$ is bounded. The empty forest is immediate.

Choose $m=c_0/u^2$ with $c_0>0$ small enough below. Condition on all vertices with $S_v>m$. This set is closed under taking ancestors. The remaining components are complete descendant subtrees and are independent under the conditioning. In each one either the root is unrestricted, or it is forced vacant, leaving the ordinary forest of the root's child subtrees.

The individual conditional variances $s_i^2$ are bounded by $Cm$, so we take $c_0\le1/C$. Their sum is at least a constant times $T(m)$ minus the possible loss at the remaining roots. Those roots head disjoint subtrees, so by (2) with $\delta=1/2$ the lost **sum of squared $U$ values** is at most $T(m)/2+C'n$. We obtain

$$
                   \sum_i s_i^2\ge c' T(m)-C''n
$$

for every feasible conditioning. Apply (5) to each component, multiply, and then average the conditional bounds. This gives $|E e^{iuX}|\le\exp(-c_1 T(m)u^2+C_2 n u^2)$. Taking a sufficiently small positive power of this bound times the complementary power of (4) gives

$$
               |E e^{iuX}|\le\exp(-c_3 (T(m)+n)u^2).
$$

By (3), in the normalized frequency $t=\sigma u$, for every fixed $0<\gamma<1$ this yields

$$
 \left|E e^{it(X-\mu)/\sigma}\right|
 \le \exp\big(-c_\gamma\min(t^2,|t|^{2-2\gamma})\big)
                       \qquad (|t|\le\pi\sigma).
$$

The constants here hold for all sufficiently late terms of the sequence. This bound is integrable with every polynomial weight. Weak convergence and [lattice inversion with differences](local.md) now give (1).

## 5. From the sequential limit to strict separation

The determinant calculation of [the critical local limit, §5](local.md) gives
$$
 \sigma^4(p_k^2-p_{k-1}p_{k+1})
       =\varphi((k-\mu)/\sigma)^2+o(1).
$$

Fix $B>0$. There must be some $\epsilon>0$ and $n_0$ such that all forests of order at least $n_0$ at every activity in $[\lambda_5,\lambda_5+\epsilon]$ have strict log-concavity at every rank within $B$ standard deviations of the mean. Otherwise choose a violation with order at least $j$ and activity in $[\lambda_5,\lambda_5+1/j]$ for each $j$. This contradicts the determinant estimate, whose main term has a positive minimum on this window. The weight factors cancel in the coefficient inequality.

Use [the guaranteed interval at the critical activity](local.md) below $\mu_{\lambda_5}$. Between the two means choose the activity having the desired integer mean, by continuity and monotonicity. Above the upper mean use the same bounded window at $\lambda_5+\epsilon$. This proves the stated rank guarantee.

Finally write $q_\lambda=\lambda/(1+\lambda)$. The bipartition variance lower bound in [the same argument, §6](local.md) makes $\mu_\lambda/\sqrt{q_\lambda}$ nondecreasing. Since $A(\lambda_5)>0$, we obtain

$$
 b_{\rm lc}\ \ge\ A(\lambda_5+\epsilon)
 \ \ge\ \sqrt{q_{\lambda_5+\epsilon}/q_{\lambda_5}}\,A(\lambda_5)
 \ >\ A(\lambda_5).
$$

The existence of $\epsilon$ follows by contradiction, without an effective value. In particular this argument does not improve the known numerical upper example. Its obstruction allows varying arities, boundary gadgets and root biases induced by attaching ordinary subtrees at the common activity.

## Finite checks

[The small-forest replay](beyond.py) checks the path decomposition and the conditioning step on exact weighted distributions. Run `python3 -IB beyond.py`. The test uses the rational variance weights $d_v=t_v(1-t_v)D_v^2$ from [the critical argument](critical.md), comparable to $U_v^2$. The path and disjointness identities hold for any nonnegative weights. The replay covers 153 parent arrays representing every rooted forest through five vertices, activities 15, 16 and 19, 2,889 threshold cases and 23,199 conditional assignments. Ignoring the lost variance weights of forced roots spoils the variance identity in 1,752 cases and even its lower bound in 171. The sequential and infinitary claims require mathematical review.
