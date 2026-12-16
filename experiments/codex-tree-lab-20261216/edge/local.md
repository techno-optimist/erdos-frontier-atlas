# A local normal limit at the critical activity

In a forest on $n$ vertices give each independent set $I$ probability proportional to $\lambda^{|I|}$. Write $X=|I|$, $\mu=E X$, $\sigma^2=\operatorname{Var}X$, and $p_k=\Pr(X=k)$, extended by zero outside the support. Let $\Delta p_k=p_{k+1}-p_k$ and let $\varphi$ be the standard normal density. Set
$$
 \lambda_5=\frac{1/\sqrt5}{(1-1/\sqrt5)^6}.
$$

**Proposed theorem.** Fix any compact interval in $(0,\lambda_5]$. Uniformly over forests and activities in this interval,
$$
 cn\le \sigma^2\le Cn\log(2n),\qquad
 \sup_{k\in\mathbb Z}
 \left|\sigma^{j+1}\Delta^j p_k-
  \varphi^{(j)}\left(\frac{k-\mu}{\sigma}\right)\right|\longrightarrow0
                                                        \tag{1}
$$
as $n\to\infty$, for each fixed integer $j\ge0$. In particular, for every fixed $B>0$ all sufficiently large forests have strict coefficient log-concavity throughout $|k-\mu|\le B\sigma$.

The upper variance bound has the [correct order even on trees of maximum degree six](sharp.md) at $\lambda=\lambda_5$.

The starting point is the [critical normality argument](critical.md). For a local limit one must control the rest of the Fourier integral as well. The bipartition estimate of [Fang, Lu, Nevo, Yao and Zheng, §6](https://arxiv.org/pdf/2609.20961#page=11), adapted in [the martingale argument](martingale.md), gives decay on the scale $1/\sqrt n$. At criticality the needed scale $1/\sigma$ might be smaller. We isolate independent subtrees after conditioning on their ancestors and show that these subtrees retain enough of the variance.

## 1. An estimate on a rooted subtree

Use the rooting, notation and estimates from [critical.md, §1](critical.md). In particular $t_v$ is the occupation probability at $v$ in its descendant subtree, $h_v=-\log(1-t_v)$ and $H_v$ is the sum of $h_w$ over the children of $v$. With the [two cubics](cutoff.md) $P(x)=xQ(x)$ and $f(x)=xg(x)$, put
$$
 L_v=P(h_v)/t_v^2,\qquad b_v=1/\sqrt{L_v},\qquad
 A_{vw}=t_w\sqrt{L_w/L_v}\quad(w\text{ a child of }v),
$$
and put $A_{vw}=0$ otherwise. If $D_v$ is the difference between the two conditional mean sizes in the subtree given $v$ occupied and vacant, then $U_v=D_v/\sqrt{L_v}$ satisfies $U=b-AU$. We have
$$
 \|A\|_2\le1,\qquad \sup_v b_v\le C,\qquad
 \mathcal E=\sum_v U_v^2\asymp\sigma^2,\qquad \sigma^2\ge cn. \tag{2}
$$
Every $U_v$ depends only on its descendant subtree. Thus the comparison in (2) applies to any union of complete descendant subtrees with their usual independent laws, using the original $U_v$.

There is a constant $\eta\in(0,1)$ with $A_{vw}\le\eta$ on every edge. Indeed $L_v\ge f(H_v)\ge f(h_w)$, so
$$
        A_{vw}^2\le P(h_w)/f(h_w)=Q(h_w)/g(h_w).
$$
The quadratic comparison for one child in [cutoff.md, §3](cutoff.md) gives $Q(x)<g(x)$ even at zero. Use continuity on $[0,\log(1+\lambda_5)]$ and $g>0$.

Let $n_v$ count the vertices in the subtree at $v$. We claim
$$
                   |U_v|\le C_0(\sqrt{n_v}-\eta/2).              \tag{3}
$$
Write $r,s$ for the Euclidean norm and sum of row $v$ of $A$. Then $r\le1$ and $s\ge r^2/\eta$. Assuming (3) at the children and using Cauchy–Schwarz gives
$$
 |U_v|\le b_v+C_0\big(r\sqrt{n_v-1}-(\eta/2)s\big).
$$
Since $\sqrt{n_v}-r\sqrt{n_v-1}\ge(1-r)\sqrt{n_v}\ge1-r$, the margin in the induction before accounting for $b_v$, in units of $C_0$, is at least
$$
 1-r+(\eta/2)(s-1)\ge ((1-r)^2+1-\eta)/2 .
$$
Choosing $C_0\ge 2\sup_v b_v/(1-\eta)$ proves (3), including at leaves.

## 2. The contribution of the ancestors of marked vertices

Mark any $M$ vertices. Let $T$ consist of these vertices and all their ancestors. Then
$$
                    \sum_{v\in T} U_v^2\le Cn\log(2+M).         \tag{4}
$$
To prove this, consider first a downward path starting at $u$. At each vertex $v$ of the path let $e_v$ be $b_v$ minus the contribution to $(AU)_v$ from children off the path. The row norm bound and (3) give
$$
 |e_v|^2\le C\left(1+\sum_{w\text{ child off the path}}n_w\right).
$$
All these off-path subtrees are disjoint, so $\sum_{\rm path}|e_v|^2\le C n_u$. On the path the remaining operator is a shift with entries at most $\eta$. Its norm is at most $\eta$, hence the recursion gives
$$
                     \sum_{\rm path} U_v^2\le C n_u .
$$

Partition $T$ into paths by continuing at each vertex with a child in $T$ to the child with the most marked descendants, counting the child itself if marked. Break ties arbitrarily. Moving to any other child in $T$ at least halves the number of marks in the current subtree. Consequently any vertex of the original forest belongs to at most $1+\lfloor\log_2 M\rfloor$ subtrees rooted at path starts when $M\ge1$. Summing the path bound proves (4). For $M=0$ the set $T$ is empty. Marking every vertex proves the upper variance bound in (1).

## 3. Many independent choices after conditioning

Set $R=\mathcal E/n$. We need the following construction when $R$ exceeds a sufficiently large fixed constant.

Starting at the leaves, mark a vertex whenever the part of its subtree still present has total weight greater than $n/R$, with weight $U_v^2$ at each vertex. At that step put the entire current subtree aside. Each mark accounts for more than $n/R$ distinct weight, so $M\le R^2$. After deleting just the marked vertices every remaining component has weight at most $n/R$. Indeed every child portion set aside with a marked parent had already passed this test, and so did each final unmarked root portion.

Use $T$ from (4). Its weight is at most $Cn\log(2+R^2)$. The components outside $T$ are complete descendant subtrees, each of weight at most $n/R$. Their roots together have weight at most $C_0^2 n$ by (3) and disjointness.

Condition on any feasible states on $T$. The outside subtrees are now independent. In each one we have its usual law if its root has no occupied parent. Otherwise its root is forced vacant, leaving the usual law on the forest of its child subtrees. Write $s_i^2$ for the conditional variance of the size in outside subtree $i$, including zero for an empty remainder. By (2),
$$
 \max_i s_i^2\le Cn/R,\qquad
 \sum_i s_i^2\ge c\big(\mathcal E-Cn\log(2+R^2)-C_0^2 n\big)
                 \ge c'\mathcal E .                            \tag{5}
$$
The last step holds for all sufficiently large $R$. These estimates hold for every choice of the conditioning states, because only the outside roots can be lost.

## 4. A uniform Fourier bound

For an independent-set size $Y$ on any forest with variance $s^2$, we first show that
$$
        |E e^{iuY}|\le e^{-c s^2u^2}
        \qquad (|u|\le1,\ |u|s\le1).                          \tag{6}
$$
Let $Y'$ be an independent copy. For all sufficiently large orders the probability that $1\le |Y-Y'|/s\le2$ is bounded below uniformly by a positive constant. This follows from the [uniform weak normal limit](critical.md), since the standardized difference converges to a centered normal of variance two. On this event use $1-\cos x\ge c_1x^2$ for $|x|\le2$ in
$$
           1-|E e^{iuY}|^2=E[1-\cos(u(Y-Y'))] .
$$
For bounded nonzero orders use the event $Y=0,\ Y'=1$ instead. Its probability is bounded away from zero by compactness and $s$ is bounded above. The zero-order case is immediate. This proves (6).

For $X$ on the original forest we always have the bipartition estimate of [martingale.md, §5](martingale.md),
$$
                  |E e^{iuX}|\le e^{-c n u^2}\qquad (|u|\le\pi).
$$
For bounded $R$ this already gives Gaussian decay in $t=\sigma u$. When $R$ is large use (5) and (6) for $|u|\le c_2\sqrt{R/n}$, with $c_2$ sufficiently small. Indeed $R\le C\log(2n)$, so $|u|\le1$ as well. Conditional independence gives an upper bound $e^{-c'\mathcal E u^2}$ in modulus for the conditional characteristic function. Averaging preserves the bound. For the remaining frequencies $|t|\ge c_3 R$ by (2), so $n u^2\ge c_4 t^2/R\ge c_5 |t|$. We have proved
$$
 \left|E e^{it(X-\mu)/\sigma}\right|
       \le \exp\big(-c\min(t^2,|t|)\big)\qquad(|t|\le\pi\sigma). \tag{7}
$$

## 5. Differences and strict log-concavity

Write $\chi(t)=E e^{it(X-\mu)/\sigma}$ and $x=(k-\mu)/\sigma$. Fourier inversion gives
$$
 \sigma^{j+1}\Delta^j p_k
 =\frac1{2\pi}\int_{-\pi\sigma}^{\pi\sigma}
       e^{-itx}\{\sigma(e^{-it/\sigma}-1)\}^j\chi(t)\,dt .
$$
The factor in braces tends to $-it$ and has modulus at most $|t|$. By (7) and the normal limit, the integrands without the phase $e^{-itx}$ converge in $L^1$ to $(-it)^j e^{-t^2/2}$, extending by zero outside the integration range. This works along every sequence under consideration. The error after inversion is uniform in $k$, proving (1).

Using the first differences at $k-1$ and $k$ and the second difference at $k-1$ gives
$$
 \sigma^4(p_k^2-p_{k-1}p_{k+1})
     =\varphi'(x)^2-\varphi(x)\varphi''(x)+o(1)
     =\varphi(x)^2+o(1).
$$
Indeed the unscaled determinant equals $\Delta p_{k-1}\Delta p_k-p_k\Delta^2p_{k-1}$, and a shift by $1/\sigma$ changes the Gaussian derivatives by $o(1)$ uniformly. For bounded $|x|$ the final main term is bounded away from zero. Since $p_k$ is proportional to $i_k\lambda^k$, the two products have the same positive tilt factor. This proves strict log-concavity of the coefficients $i_k$.

## 6. Consequence for the guaranteed ranks

Let $\mu_*,\sigma_*$ denote the mean and standard deviation at $\lambda_5$, and $\alpha$ the maximum independent-set size. For every fixed $B>0$, all sufficiently large forests have strict log-concavity at every integer rank
$$
                     1\le k\le\mu_*+B\sigma_* .                \tag{8}
$$
Indeed [the low-rank argument](small.md) covers the ranks through $(1677/2000)\alpha$. At each higher rank up to $\mu_*$, choose an activity in $[1/4,\lambda_5]$ giving that mean. This is possible by continuity and $\mu_{1/4}\le n/5\le2\alpha/5$. Use (1) there and at $\lambda_5$ for the remaining ranks.

For a numerical consequence put $q=\lambda/(1+\lambda)$. On exposing either side of a bipartition, the available vertices on the other side are independently occupied with probability $q$. Thus the expected conditional variance is $(1-q)$ times the expected count on that other side. Averaging the two variance lower bounds gives
$$
 \frac{d\mu_\lambda}{d\log\lambda}=\sigma_\lambda^2
                       \ge (1-q)\mu_\lambda/2 .
$$
Since $d\log q/d\log\lambda=1-q$, the ratio $\mu_\lambda/\sqrt q$ is nondecreasing. The [mean certificate at $9796/625$](period.md) gives
$$
 \frac{\mu_*}{\alpha}\ge
 \frac{841}{1000}\sqrt{\frac{\lambda_5}{1+\lambda_5}\frac{10421}{9796}}
 >
 \frac{841}{1000}\sqrt{\frac{1567367}{1667367}\frac{10421}{9796}}
 >0.8410001 .
$$
For the middle comparison take $p_0=0.44721359$ and check $5p_0^2<1$ and $p_0/(1-p_0)^6>15.67367$. The last comparison follows by squaring. In particular the right endpoint of guaranteed log-concavity in [Fang et al., §9](https://arxiv.org/pdf/2609.20961#page=17) is at least $0.8410001$. The local limit at equality is needed here for the window above the actual critical mean in (8). A fixed activity just below $\lambda_5$ would suffice for the displayed rounded constant.

The [chord estimate](annuli.md) checks the same table with a larger target. Substitution in this calculation gives the stronger bound $0.8410141$.

## 7. A finite check of the conditioning step

Run `python3 -IB local_check.py` from this directory. [The checker](local_check.py) verifies the rational comparisons above. It also enumerates independent sets on 153 parent arrays covering every rooted forest through five vertices. For every subset closed under taking ancestors, each feasible assignment on it and each of three rational activities, it compares the conditional mean and variance by direct counting and by the recursion on the remaining subtrees. All 36,456 comparisons pass. Omitting the parent vacancy factor gives 14,307 discrepancies. This checks the conditioning identities on small examples. The asymptotic conclusions rely on the mathematical argument.
