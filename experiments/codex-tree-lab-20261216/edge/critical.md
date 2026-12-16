# Including equality at the Gaussian threshold

The [cubic inequalities](cutoff.md) prove uniform normality below $\lambda_5$. They also allow us to treat equality, with different variance estimates. Together with [the counterexamples](window.md) this gives the following proposed characterization.

**Theorem.** For a fixed positive activity $\lambda$, the standardized size of an independent set converges to a standard normal along every sequence of forests of orders tending to infinity **if and only if**
$$
                   \lambda\le\lambda_5
       =\frac{1/\sqrt5}{(1-1/\sqrt5)^6}.
$$

The probability of a set is proportional to $\lambda$ to the power of its size. We prove the affirmative direction uniformly on every compact subinterval of $(0,\lambda_5]$. At equality we make no linear upper-variance claim and draw no new conclusion about lattice log-concavity.

## 1. A contraction with norm at most one

Keep $t_v,h_v,H_v$ as in [the martingale argument](martingale.md) and $P,f$ from the [cubic certificate](cutoff.md). Use the new weights
$$
 L_v=\frac{P(h_v)}{t_v^2}.
$$

Throughout we consider forests of order $n$, with activities in a fixed compact subinterval of $(0,\lambda_5]$. The product $t_v L_v=P(h_v)/t_v$ is bounded above and bounded away from zero uniformly. At zero its continuous extension is $Q(0)>0$. Elsewhere this follows from positivity of $P$ on the relevant range, including the endpoint where the strict outer-interval check applies.

Use the matrix $A_{vw}=t_w\sqrt{L_w/L_v}$ on parent-child pairs, zero elsewhere. By the two cubic inequalities and monotonicity of $f$,
$$
 \sum_w A_{vw}^2
 =\frac{\sum_{w\text{ child of }v}P(h_w)}{L_v}
 \le\frac{f(H_v)}{L_v}\le1 .
$$

The rows have disjoint supports, so $\|A\|_2\le1$ for the Euclidean operator norm. We cannot sum a geometric series of these norm bounds.

Let $\xi_v$ be the occupation indicator, $J_v$ the indicator that the parent is vacant, equal to one at roots, and $D_v$ the difference of conditional mean sizes given root occupied and vacant in the descendant subtree. The [martingale recursion](martingale.md) gives
$$
 U_v=D_v/\sqrt{L_v},\qquad b_v=1/\sqrt{L_v},\qquad U=b-AU .
$$
Here $b$ denotes a vector used only in this argument. Write
$$
 E=\sum_v U_v^2,\qquad d_v=t_v(1-t_v)D_v^2.
$$
We have $d_v\asymp U_v^2$ uniformly. The conditional-mean martingale for the total size has increments $Z_v=(\xi_v-J_vt_v)D_v$ in parent-before-child order. As $\Pr(J_v=1)\ge1/(1+\lambda)$, its variance $\sigma^2$ and sum $V$ of conditional variances satisfy
$$
 V=\sum_v d_v J_v\le C E,\qquad \sigma^2=\mathbb E V\asymp E,\qquad E\ge c n .
$$
The last inequality follows from the bipartition lower bound in §2 of the martingale argument.

## 2. No vertex carries a fixed fraction of the total

We first show
$$
                  \max_v |U_v|=o(\sqrt E). \tag{1}
$$

For every fixed integer $j\ge0$,
$$
             |(A^j b)_v|\le C_j
           \frac{1+H_v}{\sqrt{L_v}}\log^j(2n).
$$
The case $j=0$ is immediate. For the induction step we need
$$
 \sum_{w\text{ child of }v} t_w(1+H_w)
       \le C(1+H_v)\log(2n).
$$
Indeed $H_w\le\log(\lambda/t_w)$ and $\sum t_w\le\sum h_w=H_v$ over the children. Writing $S=\sum t_w>0$, concavity of $t\log(1/t)$ gives $\sum t_w\log(1/t_w)\le S\log(n/S)\le H_v\log n+1/e$. The empty sum is zero. This proves the induction. Since $t_v\le\lambda e^{-H_v}$ and $L_v\asymp 1/t_v$, the factor $(1+H_v)/\sqrt{L_v}$ is uniformly bounded.

Now for each fixed $k$ unroll $U=b-AU$ through $j$ steps for every $j=1,\dots,k$. The partial sums of the inhomogeneous terms are bounded in each coordinate by $O_k(\log^k(2n))=o(\sqrt E)$. The remainder $((-A)^j U)_v$ has modulus at most the Euclidean norm of $U$ restricted to the descendants at distance $j$ from $v$, since $\|A^j\|_2\le1$. These $k$ levels are disjoint, so at least one of their norms is at most $\sqrt{E/k}$. Thus $\max_v|U_v|/\sqrt E\le k^{-1/2}+o(1)$. Let $k$ tend to infinity after $n$. This proves (1).

## 3. Vertices of small occupation probability

The row bound and $U=b-AU$ give
$$
          U_v^2\le\frac{2}{L_v}(1+f(H_v)E_v),
 \qquad E_v=\sum_{w\text{ child of }v}U_w^2,\qquad
 \sum_v E_v\le E .
$$

For fixed $\delta>0$ let $B_\delta=\{v:t_v<\delta\}$. On these vertices $t_v f(H_v)$ and $t_v f(H_v)^2$ are uniformly small as $\delta\downarrow0$, since $f$ is a polynomial and $H_v\le\log(\lambda/t_v)$. Therefore
$$
 \sum_{v\in B_\delta}d_v\le \epsilon(\delta) E,\qquad
 \epsilon(\delta)\longrightarrow0 .
$$
Indeed the $1/L_v$ part sums to $O(\delta n)$, and the other part to at most a constant times $\sup_{B_\delta}t_v f(H_v)$ times $E$.

We claim $\sum_v t_v D_v^4=o(E^2)$. For $v$ outside $B_\delta$, the sum is at most $C_\delta\sum_v U_v^4=o(E^2)$ by (1). For the other vertices the displayed row bound gives
$$
 \sum_{v\in B_\delta}t_vD_v^4
 \le 8n+8\left(\sup_{v\in B_\delta}t_v f(H_v)^2\right) E^2 ,
$$
using $\sum E_v^2\le E^2$ and taking the supremum of an empty collection here as zero. Letting $\delta$ decrease proves the claim. In particular $\sum_v\mathbb E Z_v^4=o(\sigma^4)$.

## 4. Concentration of the conditional variance by separation

It remains to show $\operatorname{Var}(V)=o(E^2)$. We do this directly from covariances. Write $q_*=\lambda_5/(1+\lambda_5)<1$.

For vertices $i,j$ in one tree, $|\operatorname{Cov}(\xi_i,\xi_j)|\le q_*^{\operatorname{dist}(i,j)}$. To see this, root temporarily at $i$ and propagate along the path. Each conditional occupation probability changes by at most $q_*$ between the two parent states, so the initial difference is multiplied by a factor of at most $q_*$ in modulus at every step. A second bound is useful when the path, including its endpoints, contains any $z\in B_\delta$ for the **original rooting**. Its two sides are independent conditional on $\xi_z$, and the same covariance formula applies if $z$ is an endpoint since that variable is then fixed. The absolute covariance is bounded by $\operatorname{Var}(\xi_z)\le\Pr(\xi_z=1)\le t_z<\delta$. Distinct components have zero covariance.

Expand $\operatorname{Var}(V)$ as the sum over ordered pairs $v,w$ of $d_v d_w\operatorname{Cov}(J_v,J_w)$. Terms involving roots vanish. Terms with $v$ or $w$ in $B_\delta$ cost at most $C\epsilon(\delta)E^2$ in absolute sum. Among the remaining pairs, if the path between their parents meets $B_\delta$ or has length at least $k$, the absolute sum is at most $C(\delta+q_*^k)E^2$.

For all other pairs $v,w$ lie within distance $k+2$ in the forest obtained by deleting $B_\delta$. This forest has bounded degree depending only on $\delta$, since each retained vertex has $H_v\le\log(\lambda_5/\delta)$ and every retained child contributes $h_w\ge\delta$ to that sum. There are at most $C_{\delta,k}$ possible $w$ for each $v$. Their total contribution is bounded by
$$
            C_{\delta,k}\,\max_w d_w\sum_v d_v=o(E^2)
$$
for fixed $\delta,k$ by (1). First let $n$ tend to infinity, then send $\delta$ down to zero and $k$ to infinity. This proves the required concentration.

## 5. Conclusion

We have $V/\sigma^2\to1$ in $L^2$, a deterministic uniform bound on this ratio and $\sum\mathbb E Z_v^4/\sigma^4\to0$. The characteristic-function telescope in [§4 of the martingale proof](martingale.md) now gives convergence of the standardized count to the standard normal law. No new interval computation is needed beyond [the cubic inequalities](cutoff.md). The counterexample direction is given by [the calibrated five-branch construction](window.md).

This is a proposed proof. The endpoint argument concerns weak convergence after standardization. In particular it does not use a linear upper bound on $\sigma^2$ at equality or claim the lattice estimate there.
