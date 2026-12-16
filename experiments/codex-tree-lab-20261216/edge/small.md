# Strict log-concavity down to rank one

Write $i_k$ for the number of independent sets of size $k$ in a forest $F$ on $n$ vertices, and $\alpha$ for their maximum size.

**Proposed theorem.** There is an absolute $N$ such that every forest of order $n\ge N$ satisfies
$$
 i_k^2>i_{k-1}i_{k+1}\qquad
 \left(1\le k\le\left\lfloor\frac{1677}{2000}\alpha\right\rfloor\right).
$$

The [martingale argument](martingale.md) gives this for $k\ge\eta\alpha$ for each fixed $\eta>0$. Its order threshold can depend on $\eta$, so an extra argument is needed for ranks growing more slowly than $n$.

The low ranks are already covered in the literature. Ethan X. Fang, Junwei Lu, Eran Nevo, Yuan Yao and Hailun Zheng proved the fixed-density interval through $17\alpha/25$ in [Theorem 1.2](https://arxiv.org/pdf/2609.20961#page=2) and [§9](https://arxiv.org/pdf/2609.20961#page=17). Vadim E. Levit extended this to **every** integer rank from one through $\lfloor17\alpha/25\rfloor$ in [Theorem 1.3](https://arxiv.org/pdf/2610.22098#page=3), with an explicit small-activity curvature estimate in [Theorem 3.1](https://arxiv.org/pdf/2610.22098#page=8). Combining that prefix with our fixed-density result already gives the stated theorem.

We give an alternative asymptotic proof of the small-activity step here. It uses the same conditional means as the rest of these notes and the Fourier second-difference test of [Fang et al., §6](https://arxiv.org/pdf/2609.20961#page=11). The improvement to $1677/2000=0.8385$ comes from the high-activity estimate in [§6 of the martingale argument](martingale.md).

## 1. A variance estimate when activity tends to zero

Give each independent set probability proportional to $\lambda$ to the power of its size $X$. Put $\mu=E X$, $\sigma^2=\operatorname{Var}X$ and $p_j=\Pr(X=j)$. Along any sequence with $\lambda\to0$ and $\nu=n\lambda\to\infty$ we will show that $\sigma^2\sim\nu$, that $(X-\mu)/\sigma$ tends in law to a standard normal, and, whenever $\mu=k$ is integral, that
$$
            \sigma^3(2p_k-p_{k-1}-p_{k+1})\longrightarrow 1/\sqrt{2\pi}. \tag{1}
$$
No bound on the maximum degree is needed.

Root each component. Write $t_v$ for the occupation probability at $v$ in its descendant subtree and $D_v$ for the difference of the mean sizes in that subtree given $v$ occupied and vacant, in that order. Throughout, sums indexed by $w$ run over the children of $v$. Conditioning gives
$$
 \frac{t_v}{1-t_v}=\lambda\prod_w(1-t_w),\qquad
 D_v=1-\sum_w t_wD_w .
$$
Thus $t_v\le q=\lambda/(1+\lambda)$. If $v$ has $m_v$ children, then $t_v\ge q(1+\lambda)^{-m_v}$. Since $\sum_v m_v\le n$, Jensen's inequality gives
$$
        \frac{n\lambda}{(1+\lambda)^2}\le\sum_v t_v\le\nu .
$$

Set $K_v=\sum_w t_w$, $S_v=\sum_w t_w D_w^2$ and $S=\sum_v t_v D_v^2$. The odds recursion gives $t_v\le\lambda e^{-K_v}$, and each child contributes to just one $S_v$. Weighted Cauchy–Schwarz gives
$$
 \sum_v t_v(D_v-1)^2
 \le\sum_v t_v K_v S_v
 \le(\lambda/e) S .
$$
By the reverse triangle inequality,
$|\sqrt S-\sqrt{\sum_v t_v}|\le\sqrt{\lambda/e}\sqrt S$, so $S\sim\nu$.
The same calculation with fourth powers gives
$$
 \sum_v t_vD_v^4
 \le 8\nu+8\sum_v t_v K_v^2 S_v^2
 \le 8\nu+32e^{-2}\lambda S^2=o(\nu^2).
$$
Here $x^2e^{-x}\le4e^{-2}$ for $x\ge0$ and $\sum_v S_v^2\le S^2$.

## 2. Normality and the second difference

Reveal occupation indicators $\xi_v$ in parent-before-child order. Let $J_v$ indicate that the parent is vacant, with $J_v=1$ at a root. The conditional probability of occupation is $J_vt_v$. The two possible future means of the total differ by $D_v$ when the choice is free, since other branches are conditionally independent of this choice. Thus the increments of the conditional expectation of $X$ are $Z_v=(\xi_v-J_vt_v)D_v$, and their conditional variances sum to
$$
      V=\sum_v J_vt_v(1-t_v)D_v^2\le S .
$$
Every parent has occupation probability at most $q$. Martingale orthogonality gives
$$
         (1-q)^2 S\le E V=\sigma^2\le S .
$$
In particular $\sigma^2\sim\nu$. Also $0\le V/S\le1$ and its expectation tends to one, so $V/\sigma^2\to1$ in $L^2$. A centered Bernoulli variable has fourth moment at most its variance, giving $\sum_v E Z_v^4\le\sum_v t_v D_v^4=o(\sigma^4)$. The characteristic-function argument in [§4](martingale.md) now gives the normal limit. Its uniform bound on partial products follows here from $V/\sigma^2\le(1-q)^{-2}$.

For lattice inversion the decay estimate must also retain the factor $\lambda$. Take a larger side of a bipartition, expose the other side and let $A$ count available vertices on the larger side. These vertices are conditionally independent with occupation probability $q$. Thus
$$
 |E e^{iuX}|\le E e^{-2q(1-q)\sin^2(u/2) A}.
$$
As in [§5](martingale.md), tilting by $e^{-zA}$ gives the exposed side weights proportional to $\lambda^{|I|}((1+\lambda)e^{-z})^A$. For $0\le z\le\log(1+\lambda)$, removing an occupied vertex can only increase $A$, so each occupation probability remains at most $q$ even after forcing other vacancies. Exposing the neighbors of a vertex of degree $d$ one at a time gives availability probability at least $(1+\lambda)^{-d}$. The average degree on the larger side is at most two, so the tilted mean of $A$ is at least $n/(2(1+\lambda)^2)$ by Jensen's inequality.

The logarithmic derivative of $E e^{-zA}$ is minus that tilted mean. Integrate up to the smaller of $\log(1+\lambda)$ and $2q(1-q)\sin^2(u/2)$. For $0<\lambda\le1$ and $|u|\le\pi$, both are at least $\lambda u^2/(2\pi^2)$. It follows that
$$
                  |E e^{iuX}|\le e^{-c\nu u^2}
$$
for an absolute $c>0$. When $\mu=k$, Fourier inversion expresses the left side of (1) as
$$
 \frac1{2\pi}\int_{-\pi\sigma}^{\pi\sigma}
   2\sigma^2(1-\cos(s/\sigma))\, E e^{is(X-\mu)/\sigma}\,ds .
$$
The integrand is dominated by $s^2e^{-c' s^2}$ for some absolute $c'>0$, since $\sigma^2\sim\nu$. Its pointwise limit is $s^2e^{-s^2/2}$, proving (1). The arithmetic-geometric mean inequality yields strict log-concavity at $k$, and the activity factors cancel.

## 3. A single order threshold

Suppose there were failures at ranks $k$ in the stated range along forests with $n\to\infty$. Pass to a subsequence with $k$ fixed or $k\to\infty$. For fixed $j\ge2$, at most $(n-1)\binom{n-2}{j-2}$ sets of size $j$ contain an edge, so $i_j\sim n^j/j!$, also true for $j=0,1$. For fixed $k\ge1$ this gives $i_k^2/(i_{k-1}i_{k+1})\to(k+1)/k>1$.

If $k\to\infty$, choose $\lambda\in(0,125/8]$ with $\mu=k$. This is possible by continuity, the zero limit at zero activity and the mean bound at $125/8$ in [§6](martingale.md). We have $n\lambda\ge\mu=k$. Pass to a further subsequence on which $\lambda$ converges. A positive limit puts the activities in a compact subinterval of the range of [§§1–5](martingale.md), which gives strict log-concavity at the integral mean. A zero limit gives the same conclusion by (1). This rules out every such sequence of failures.

**Corollary for varying activities.** For any sequence of growing forests with $0<\lambda\le\lambda_5$, standardized normality holds exactly when $n\lambda\to\infty$. Sufficiency follows by the same subsequence argument, using the [critical-case proof](critical.md) for a positive limit. For necessity, on any subsequence with $n\lambda\le C$ the empty set has probability at least $(1+\lambda)^{-n}\ge e^{-C}$, by bounding the partition function by that of the edgeless graph. Such an atom precludes convergence to a continuous distribution. Indeed tightness would keep the standardized location of this atom bounded and a convergent subsequence of locations would force an atom in the limit. The second-difference assertion above concerns vanishing activity and makes no claim at $\lambda_5$.
