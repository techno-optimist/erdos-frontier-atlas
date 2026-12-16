# How close to the minimum mean can a long run lie?

We close the logarithmic gap in the [fixed-fraction theorem](fraction.md) for unrestricted trees and forests. The main point is a variance estimate that sees the **absolute difference** from the smallest possible mean at the same activity and independence number.

Use the independent-set law giving a set of size $j$ weight $\lambda^j$. Write $X$ for the size, $\mu=EX$, $\sigma^2=\operatorname{Var} X$, and $\alpha$ for the independence number. Over finite nonempty forests define
$$
          A(\lambda)=\inf_F \frac{\mu_\lambda(F)}{\alpha(F)},
           \qquad z(F)=\mu_\lambda(F)-A(\lambda)\alpha(F).
$$
The empty forest has $z=0$. Let $A_m$ be the analogous minimum over trees of order at most $m$. As in [fraction.md](fraction.md), $R_c(n)$ is the longest interval of consecutive strict log-concavity failures $i_j^2<i_{j-1}i_{j+1}$ at ranks $j\le c\alpha$ of an $n$-vertex forest. Use $R_c^{\rm tree}(n)$ for the connected version.

**Proposed theorem.** Throughout
$$
                         0.882748\le c\le 0.882760 ,
$$
let $L$ solve $A(L)=c$, let $0<p<1$ solve $L=p/(1-p)^4$, and put $\beta=\log_3(3p)$. Then
$$
         R_c^{\rm tree}(n)\asymp_c R_c(n)
                      \asymp_c (n/\log n)^\beta.                 \tag{1}
$$
The upper bound allows weak log-convexity, while the lower bound uses strict inequalities for every sufficiently large order.

Here are two further conclusions for **every** compact interval of positive activities.

* No finite tree attains the infimum. Uniformly on the interval, $A_m-A\asymp 1/m$, and $A$ is Lipschitz in log-activity.
* For some $b\in(1/2,1)$, every $n$-vertex forest satisfies
$$
                        \sigma^2\le C\big(n+z(F)^{2b}\big).      \tag{2}
$$
On the [ternary calibration interval](fraction.md) we can take $b=\log_3(3p(\lambda))$ with the current activity $\lambda=p(\lambda)/(1-p(\lambda))^4$.

Constants in the proof may depend on a compact activity interval $[l,M]\subset(0,\infty)$, enlarged so $M\ge1$. Set $\eta_0=M/(1+M)<1$.

## 1. Every nonempty tree has a uniform positive gap

We show that for fixed $\epsilon>0$ and a fixed integer $k$ depending only on the activity interval,
$$
              z(T)\ge\epsilon,\qquad
              \mu_\lambda(T)-A_m(\lambda)\alpha(T)\ge\epsilon
                    \quad\text{if }k|T|+1\le m.                 \tag{3}
$$
The first assertion holds with no size restriction.

Indeed, by the [bipartition variance bound](martingale.md), $\sigma^2(T)\ge a|T|$ for some uniform $a>0$. Since $X$ is the sum of occupation indicators $\xi_v$, at least one vertex has $\operatorname{Cov}(X,\xi_v)\ge a$. With $t=\Pr(\xi_v=1)$ this gives
$$
                x=\mu-E[X\mid\xi_v=0]
                  =\frac{\operatorname{Cov}(X,\xi_v)}{1-t}
                  \ge a .
$$
Choose $k$ so $ka\ge2$. Form $U$ by joining a new vertex to the chosen vertex of each of $k$ disjoint copies of $T$. Its occupation odds are $\lambda(1-t)^k\ge l(1-\eta_0)^k$, so its probability $\rho$ is bounded below by a fixed positive constant. Conditioning on this vertex gives
$$
        \mu(U)=k\mu(T)+\rho(1-kx)\le k\mu(T)-\rho,\qquad
        \alpha(U)\ge k\alpha(T).
$$
Use $\mu(U)\ge A\alpha(U)$, or $\mu(U)\ge A_m\alpha(U)$ when $|U|\le m$. This proves (3) with any fixed positive lower bound for $\rho/k$. It also gives $A_m-A\ge\epsilon/m$.

## 2. Approximation at rate $1/m$

Delete a set $S$ of at most $n/(m+1)$ vertices in an arbitrary forest $F$ so that each remaining component has order at most $m$, using the [bottom-up deletion](fraction.md). Condition on all states on $S$. Let $B$ consist of all vertices outside $S$ adjacent to an occupied vertex of $S$. These are forced vacant. The ordinary independent-set law on
$$
                            E=F-(S\cup B)
$$
governs all other vertices.

Let $D=S\cup B$. The number of components of $E$ is at least
$$
                         \sum_{u\in B}\deg_F(u)-2|D|.
$$
Indeed the exact number is the component count of $F$ plus $\sum_{v\in D}\deg_F(v)-|D|-e(F[D])$ by subtracting edge count from vertex count. At most $C n/m$ components have order $s$ with $ks+1>m$. Thus (3) and $\alpha(E)\ge\alpha(F)-|D|$ give the conditional bound
$$
 E[X\mid(\xi_v)_{v\in S}]
    \ \ge\ A_m\alpha(F)+\epsilon\sum_{u\in B}\deg_F(u)
                       -(1+2\epsilon)(|S|+|B|)-C n/m .          \tag{4}
$$
Here we ignored the nonnegative count from $S$ itself.

Choose an integer $r$ with $\epsilon r>1+2\epsilon$. Only vertices of $B$ of degree less than $r$ can cost anything in (4). For $v\in S$ let $d_v$ count all its neighbors of degree less than $r$. Each such neighbor has occupation probability at least $\delta>0$ in its component of $F-v$, since the odds are at least $l/(1+M)^r$. Hence
$$
   \Pr(\xi_v=1)\le M(1-\delta)^{d_v},\qquad
   E|\{u\in B:\deg_F(u)<r\}|\le
       \sum_{v\in S}M d_v(1-\delta)^{d_v}=O(|S|).
$$
Taking expectations proves $\mu_\lambda(F)\ge A_m\alpha(F)-C'n/m$. Since $\alpha(F)\ge n/2$, taking the infimum gives
$$
                            A_m-A\le C''/m.                    \tag{5}
$$

## 3. Charging large conditional means

Root each tree. For a vertex $v$ write $T_v$ for its full descendant subtree, $t_v$ for its occupation probability in that subtree, and $D_v$ for the difference of mean subtree sizes given it occupied and vacant. Put
$$
 x_v=t_vD_v,\qquad z_v=z(T_v),\qquad
 H_v=\sum_{w}-\log(1-t_w),
$$
where $w$ ranges over its children. Thus $t_v\le M e^{-H_v}$ and
$$
 D_v=1-\sum_w x_w,\qquad
 z_v=\sum_w z_w+x_v-A g_v,\qquad
 g_v=\alpha(T_v)-\sum_w\alpha(T_w)\in\{0,1\}.                    \tag{6}
$$
These follow by conditioning on the root, or by leaving it vacant for the independence number.

If the probability that the parent is occupied in the **whole** forest is $q_v$, set $q_v=0$ at roots. The contribution of $T_v$ to the whole mean minus $A\alpha(T_v)$ is
$$
              \Phi_v=z_v-q_v x_v
                    =\sum_w z_w+(1-q_v)x_v-A g_v.               \tag{7}
$$
The same expression below is valid for any $0\le q_v\le1$.

We claim
$$
              \Phi_v\ge (1-\eta_0)\sum_w z_w-C_0,\qquad
              |D_v|\le C_1(1+\sum_w z_w).                        \tag{8}
$$
To prove the first inequality, write $x^+=\max(x,0)$. By (3) and (6), $x_w^+\le z_w$ whenever $w$ has at least $1/\epsilon$ children. For any other $w$, $x_w^+\le z_w+1$, and $t_w$ is bounded below by a fixed $\delta'>0$ by the odds recursion. The number of these other children of $v$ is at most $H_v/\delta'$. Therefore
$$
             t_v\sum_w x_w^+\le\eta_0\sum_w z_w+
                                     M e^{-H_v}H_v/\delta'.
$$
Use (6) and (7) to obtain the first inequality of (8). In particular with $q_v=0$ this bounds $\sum_w z_w$ by $C(z_v+1)$. Equation (6) now gives $|x_v|\le C'(z_v+1)\le C'' z_v$ by (3). Substitution in $D_v=1-\sum_w x_w$ proves the second inequality.

Choose a fixed $K$ so large that $|D_v|>K$ implies $\Phi_v\ge2$. For **any antichain** of $J$ such vertices, their disjoint subtrees together contribute at least $2J$ above $A$ times their respective independence numbers. The remainder contributes at worst $-J$ relative to $A$ times its own independence number. Indeed, condition on all of these subtrees. This forces at most $J$ vertices vacant in the remainder, namely parents of occupied subtree roots. The ordinary law on the remaining vertices has mean at least $A$ times the independence number there, and the loss in independence number is at most $J$. The sum of the independence numbers before forcing is at least $\alpha(F)$. Consequently
$$
             \boxed{\quad J\le z(F)\quad}                       \tag{9}
$$
for every such antichain, including ones containing component roots.

## 4. Variance with few large subtrees

We give the argument for any transfer estimate as follows. Suppose that for some $s>2$ there are weights $w_v\asymp\sqrt{t_v}$ and a matrix $P$ with
$$
   P_{vu}=w_vt_u/w_u \quad\text{on edges to children, zero elsewhere},
      \qquad \max P_{vu}\le\eta<1,\qquad \sum_u P_{vu}^s\le1 .
$$
The constants are uniform, and $s$ can vary over a compact subinterval of $(2,\infty)$. Put $b=1-1/s$. By the [martingale identity](../curvature/runs-upper.md),
$$
   U_v=w_vD_v,\qquad U=w-PU,\qquad \sigma^2\le C\sum_v U_v^2 .
$$
Also $\sum_u P_{vu}^2\le C t_v H_v\le C'$.

Let $H$ consist of all vertices with $|D_v|>K$ and all their ancestors. The leaves of this rooted subforest form an antichain as in (9). Let their number be $J$. Outside $H$ the sum of squared $U_v$ is $O(n)$. If $H$ is empty we are done. On $H$ write $U_H=e-P_H U_H$. The forcing satisfies
$$
         |e_v|=\left|w_v\big(1-\sum_{u\text{ child outside }H}
                                               t_uD_u\big)\right|
                    \le C \sqrt{t_v}(1+K H_v)\le C'.
$$

Here a long chain of vertices with just one child in $H$ must be handled without charging for its full length at the large-variance scale. Mark the leaves and vertices with at least two children in $H$. There are at most $2J$ marks. From an unmarked vertex $u$ follow the unique child to the first mark $a(u)$, at distance $d(u)$. At a mark take $a(u)=u$, $d(u)=0$. Iteration gives
$$
              U_u=f_u+\gamma_u U_{a(u)},\qquad
           |f_u|\le C'/(1-\eta),\qquad |\gamma_u|\le\eta^{d(u)} .
$$
For each fixed mark there is at most one such $u$ per distance, by uniqueness of the parent. Therefore
$$
                \sum_{u\in H} U_u^2\le C n+C\sum_{v\text{ marked}} U_v^2.
                                                                    \tag{10}
$$

On marked vertices substitute these formulas into $U_H=e-P_H U_H$. The resulting equation is $U_{\rm marks}=g+Q U_{\rm marks}$ where the edges run from a mark $v$ through each child $u$ in $H$ to $a(u)$. This is a forest. The coefficients have modulus $P_{vu}|\gamma_u|\le P_{vu}$, preserving both transfer bounds. Moreover if $r_v$ is the number of children in $H$, Cauchy–Schwarz and the bounded row sum of squares give
$$
              |g_v|^2\le C(1+r_v),\qquad \sum_v |g_v|^2=O(J).
$$
Here the sum runs over marks and $\sum_v r_v$ counts edges of the forest on marks.

The [inverse norm bound](../curvature/runs-upper.md) gives
$$
                     \|(I-Q)^{-1}\|_2\le C J^{1/2-1/s}.
$$
For clarity, the same argument holds with signs and any $s>2$ in the stated compact range. Group absolute path products in $(\eta^{j+1},\eta^j]$. Each column has at most one entry per group, and the row antichain receives total $s$th power at most one. The group norm is therefore at most $\eta^j\sqrt{\min(2J,\eta^{-s(j+1)})}$. Sum the two geometric ranges separated at $\eta^{j+1}=(2J)^{-1/s}$, with $\eta$ fixed in $(0,1)$. The initial range summed backwards has ratio $\eta^{s/2-1}$ bounded below one.

Thus the marked sum in (10) is $O(J^{2-2/s})$, proving (2) by (9). For arbitrary compact activities use the [general transfer](../curvature/runs-upper.md) with $w_v=\sqrt{t_v}$. On the ternary activity interval use the [clipped cubic weights](powers.md) verified in [fraction.md](fraction.md). They satisfy both sides of $w_v\asymp\sqrt{t_v}$ since $P(-\log(1-t))\asymp t$ in the polynomial notation there, so $\min(P(-\log(1-t)),K' t^{s/2})\asymp t^{s/2}$.

## 5. Lipschitz continuity of the minimum ratio

For an activity $\lambda$ in the compact interval and a small increment $h>0$ in log-activity, let $m=\lceil1/h\rceil$. Choose a tree $T$ of order $u\le m$ attaining $A_m(\lambda)$. By (5), $z(T)\le C u/m=O(1)$. Hence $\sigma_\lambda^2(T)=O(u)$ by (2). Under the change to $\lambda e^t$, $0\le t\le h$, the density relative to the original measure is bounded by $e^{hu}\le e^2$. Bounding the new variance by the second moment about the old mean gives $\sigma_{\lambda e^t}^2(T)=O(u)$ as well.

The log-activity derivative of the mean is the variance. Since $\alpha(T)\ge u/2$,
$$
 0\le A(\lambda e^h)-A(\lambda)
      \le \frac{\mu_{\lambda e^h}(T)}{\alpha(T)}-A(\lambda)
      \le C'(h+1/m)=O(h).
$$
This proves the claimed Lipschitz bound. The positive lower slope follows as in [fraction.md](fraction.md).

## 6. Optimizing the activity for a run

Fix $c$ in the displayed interval. The [fraction calculation](fraction.md) gives $\lambda_0<L\le56.5$, where $\lambda_0$ is the shifted ternary activity. Write $b(\lambda)=\log_3(3p(\lambda))$ and $\beta=b(L)$. The lower bound of (1) is proved there.

For the upper bound, drop the final rank if needed to give the run odd length and tilt so its middle rank is exactly $\mu_\lambda$. Then $\lambda\le L$, and the [mean-centered argument](../curvature/runs-upper.md) bounds the length by $O(1+\sigma_\lambda)$ using **this** activity. For $\lambda\le\lambda_0$, the [ordinary power bound](powers.md) gives $\sigma_\lambda=O(n^{b(\lambda_0)})$ with $b(\lambda_0)<\beta$.

Otherwise put $h=\log(L/\lambda)$. By the rank cutoff and §5,
$$
                  z(F)\le [A(L)-A(\lambda)]\alpha\le C n h .
$$
Equation (2) yields
$$
                \sigma_\lambda\le C'\big(\sqrt n+(nh)^{b(\lambda)}\big).
$$
The derivative of $b$ in log-activity is positive and bounded below on the compact interval, by the formula for $p(\lambda)$. Thus $b(\lambda)\le\beta-a h$ for some $a>0$. When $nh\le\sqrt n$ the second term is at most $\sqrt n$. Otherwise it is bounded by
$$
       (nh)^\beta e^{-a h\log n/2}
       =(n/\log n)^\beta\, (h\log n)^\beta e^{-a h\log n/2}
       =O\big((n/\log n)^\beta\big).
$$
Since $\beta>1/2$, this proves (1).

The only finite comparisons needed for (1) are those already listed in [fraction.md](fraction.md). The uniform gap (3), the approximation rate and the variance argument are analytic and do not depend on any numerical optimization.
