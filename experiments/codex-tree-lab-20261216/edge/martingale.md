# Extending strict log-concavity to 83.85% of the independence number

**Proposed theorem.** For every fixed $\eta>0$, all sufficiently large forests have

$$
             i_k^2>i_{k-1}i_{k+1}
 \quad\text{whenever}\quad \eta\alpha\le k\le0.8385\,\alpha .
$$

Here $i_k$ counts independent sets of size $k$ and $\alpha$ is the maximum size. In particular this would give $b_{\rm lc}\ge0.8385$ in the sense of [Fang, Lu, Nevo, Yao and Zheng, §9](https://arxiv.org/pdf/2609.20961#page=17). The [first edge estimate](README.md) already gives $0.824$ by their Proposition 6.2. The argument below increases the activity and gives its own proof of the required limit theorem.

The tree recursion, the scalar contraction criterion, the use of a bipartition for Fourier decay and the second-difference test are inspired by [Fang et al., §§4–6](https://arxiv.org/pdf/2609.20961#page=5). Here a single parent-before-child martingale controls weighted variances and the random sum of conditional variances. The proof works for every compact activity interval inside $(0,\Lambda)$, where

$$
 \Lambda=\min_{0<t<1}\frac{t}{1-t}\exp\left(\frac{-\log(1-t)}{t^2}\right)>\frac{125}8.
$$

This is a sufficient condition, with no assertion that $\Lambda$ is the sharp cutoff for normality or for log-concavity.

## 1. Contraction

Fix any such compact interval. All constants below may depend on it. For a forest of order $n$ weight each independent set by $\lambda$ to the power of its size, with $\lambda$ in the interval. Root each component. Write $t_v$ for the occupation probability of the root of the descendant subtree at $v$, and set

$$
 h_v=-\log(1-t_v),\qquad H_v=\log\frac{\lambda(1-t_v)}{t_v}
 =\sum_{w\text{ child of }v} h_w .
$$

The last identity follows from the occupation odds recursion in the [edge note](README.md). In particular $0<t_v\le\lambda/(1+\lambda)$ and $t_v\le\lambda e^{-H_v}$. The definition of $\Lambda$ gives

$$
              t_v^2 H_v\le \rho h_v
$$

for some $\rho<1$ uniformly. Indeed the ratio is strictly less than one at every positive admissible $t$ and tends uniformly to zero as $t\downarrow0$, since $h\ge t$.

Choose $\kappa>0$ with $\kappa+\rho<1$ and put $L_v=\kappa+H_v$. Define an $n$ by $n$ matrix $A$ by

$$
 A_{vw}=t_w\sqrt{L_w/L_v}
$$

on parent-child pairs, zero elsewhere. Every row has squared norm at most $\kappa+\rho$, because $t_w^2 L_w\le(\kappa+\rho)h_w$. Distinct rows have disjoint supports. Thus $A$ has Euclidean operator norm at most $r=\sqrt{\kappa+\rho}<1$.

## 2. A variance bound for arbitrary weights

Write $\xi_v$ for the indicator of occupation and let $Y=\sum_v c_v\xi_v$ for arbitrary deterministic real coefficients. In the descendant subtree let $D_v$ be the difference of its conditional weighted means given that $v$ is occupied and vacant respectively. Then

$$
 D_v=c_v-\sum_{w\text{ child of }v}t_w D_w,\qquad
 U_v=\frac{D_v}{\sqrt{L_v}},\qquad
 U=(c_v/\sqrt{L_v})_v-AU .
$$

The identity follows by comparing a forced vacant state at each child to the ordinary subtree law. Therefore

$$
             \sum_v U_v^2\le (1-r)^{-2}\sum_v c_v^2/L_v .
$$

Reveal the states in parent-before-child order. Write $J_v=1-\xi_{\mathrm{parent}(v)}$ for nonroots and $J_v=1$ for roots. Given the preceding states the occupation probability is $J_v t_v$. If $J_v=1$, the difference between the two possible conditional means of $Y$ is $D_v$, by independence of the descendant subtrees. If $J_v=0$, there is no change. Hence the increments of the conditional-mean martingale are

$$
             Z_v=(\xi_v-J_vt_v)D_v .
$$

Their conditional variances are $J_v t_v(1-t_v)D_v^2$. Since $\sup_v t_v L_v$ is bounded, summing gives the weighted bound

$$
       \operatorname{Var}(Y)\le C\sum_v c_v^2/L_v . \tag{2}
$$

For $c_v=1$ let $X$ be the total size, $\mu=E X$ and $\sigma^2=\operatorname{Var} X$. We have $\sigma^2=O(n)$. The matching lower bound follows by conditioning on one side of a bipartition. On the other side the vertices with no occupied neighbor are conditionally independent with occupation probability $q=\lambda/(1+\lambda)$. The probability that all neighbors of a vertex of degree $d$ are vacant is at least $(1+\lambda)^{-d}$, by exposing them one at a time and using the occupation bound after deletions. Average the two resulting lower bounds on variance over the two sides. Since the average degree is at most two, Jensen's inequality gives

$$
 \sigma^2\ge \frac{q(1-q)}2\sum_v(1+\lambda)^{-\deg(v)}\ge c n .
$$

## 3. Large influences have negligible fourth moments

Continue with all $c_v=1$. The norm bound gives $\sum U_v^2\le Cn$. We claim

$$
             \sum_v t_v D_v^4=o(n^2) . \tag{3}
$$

An unbounded-degree vertex can have a large $D_v$. We only need to bound the largest normalized $U_v$ where $H_v$ stays bounded.

For fixed $B>0$ define $m_B$ as the upper limit, as $n\to\infty$, of the supremum of $|U_v|/\sqrt n$ over the forests with every choice of roots, activities and vertices with $H_v\le B$. Set $m=\sup_B m_B<\infty$. For $H_v\le B$, split its row of $A$ at a second threshold $K$.

- The children with $H_w\le K$ have $h_w$ bounded below by a positive constant depending on $K$ and the activity interval. Their number is bounded since $\sum h_w\le B$. For these children, the upper limit of the Euclidean norm of their vector of $U_w/\sqrt n$ is **at most $m_K$**. This last bound needs a size argument. The quantities for a child are computed in its own subtree, so for every $\delta>0$ each sufficiently large such subtree of order $n_w$ satisfies $|U_w|\le(m_K+\delta)\sqrt{n_w}$. The boundedly many smaller subtrees contribute $o(1)$ after normalization. Now $\sum_w n_w\le n$ because the subtrees are disjoint. Send $\delta$ to zero. The resulting dot product with the row is bounded in upper limit by $r m_K$.
- On the remaining children the squared row norm is at most $\sup_{H_w>K} t_w^2 L_w/h_w\le\sup_{H_w>K}t_w L_w$, which tends to zero as $K\to\infty$. The total norm of $U/\sqrt n$ is bounded.

In $U_v=1/\sqrt{L_v}-(AU)_v$ the constant term vanishes after division by $\sqrt n$. First taking the upper limit and then sending $K$ to infinity proves $m_B\le rm$. Taking the supremum yields $m=0$.

Now $t_v L_v^2$ is bounded and tends uniformly to zero as $H_v\to\infty$. Splitting at $B$, using $m_B=0$ below it and $U_v^2\le C n$ above it, shows $\max_v t_v L_v^2 U_v^2=o(n)$. Multiplication by $\sum U_v^2=O(n)$ gives (3).

## 4. Normality without a separate tree decomposition

Let $V$ be the sum of conditional variances of the martingale increments for $X$. Put $d_v=t_v(1-t_v)D_v^2$ and $w_v=\sum_{u\text{ child of }v}d_u$. Then

$$
 V=\sum_v d_v-\sum_v w_v\xi_v,\qquad E V=\sigma^2 .
$$

Moreover $V\le\sum d_v=O(n)$ deterministically. Apply (2) to $w_v$. Cauchy–Schwarz and $L_v\ge\sum_{u\text{ child of }v}h_u$ imply

$$
 \operatorname{Var}(V)\le C\sum_v w_v^2/L_v
 \le C\sum_u d_u^2/h_u\le C\sum_u t_u D_u^4=o(n^2).
$$

Also $\sum_v E Z_v^4\le\sum_v t_vD_v^4=o(n^2)$, because a centered Bernoulli variable has fourth moment at most its variance.

For clarity, write the normalized increments in reveal order as $Y_j=Z_{u_j}/\sigma$ for the ordered vertices $u_j$, with conditional variances $v_j$. Then $\sum v_j=V/\sigma^2$ is uniformly bounded and tends to one in $L^2$, and $\sum E Y_j^4=o(1)$. Fix real $s$. Taylor expansion conditioned on the past gives

$$
 E\left[\exp(isY_j+s^2v_j/2)\mid\text{past}\right]
 =1+O_s\left(v_j^2+E[|Y_j|^3\mid\text{past}]\right).
$$

The expected errors sum to $o(1)$ by conditional Jensen and Cauchy–Schwarz, using $\sum E Y_j^2=1$. Every initial product of the exponential factors is bounded in modulus by a constant depending only on $s$ and the activity interval. Telescoping the expectations of successive products thus gives

$$
 E\exp\left(is(X-\mu)/\sigma+s^2V/(2\sigma^2)\right)=1+o(1).
$$

Replacing $V/\sigma^2$ by one costs $o(1)$ by boundedness and $L^2$ convergence. Hence the characteristic function of $(X-\mu)/\sigma$ tends to $e^{-s^2/2}$ for each fixed $s$, along every sequence of forests and activities under consideration.

## 5. Consecutive lattice differences

Take the larger side $L$ of a bipartition and write $A$ for its number of available vertices after the other side is exposed. Conditional independence gives

$$
 |E e^{iuX}|\le E\exp(-2q(1-q)\sin^2(u/2) A).
$$

In the expectation on the right, tilting by $e^{-zA}$ changes the other side's weights to ones proportional to $\lambda^{|I|}((1+\lambda)e^{-z})^A$. While $0\le z\le\log(1+\lambda)$, deleting an occupied vertex can only increase $A$, so under this tilt each occupation probability on that side is still at most $q$, also after forcing other vacancies. Consequently the tilted expectation of $A$ is at least $\sum_{v\in L}(1+\lambda)^{-\deg(v)}\ge c n$ by Jensen, since the average degree in $L$ is at most two. Integrate the derivative of $\log E e^{-zA}$, which is minus this tilted expectation, up to the smaller of $2q(1-q)\sin^2(u/2)$ and $\log(1+\lambda)$. This yields

$$
             |E e^{iuX}|\le e^{-c' n u^2},\qquad |u|\le\pi .
$$

If $\mu=k$ is an integer, put $p_j=\Pr(X=j)$. By lattice inversion,

$$
 \sigma^3(2p_k-p_{k-1}-p_{k+1})
 =\frac1{2\pi}\int_{-\pi\sigma}^{\pi\sigma}
 2\sigma^2(1-\cos(s/\sigma))\,E e^{is(X-\mu)/\sigma}\,ds .
$$

The integrand is bounded in modulus by $s^2e^{-c''s^2}$. By the preceding normal limit and dominated convergence, the right side tends to $1/\sqrt{2\pi}>0$. Thus $p_k^2>p_{k-1}p_{k+1}$ for all sufficiently large forests uniformly in the given interval. The weights cancel, giving the same strict inequality for $i_k$.

## 6. Exact constants and replay

To verify $\Lambda>125/8$, the derivative of the logarithm of the objective defining $\Lambda$ has the sign of

$$
 g(t)=\frac{t^2+t}{1-t}+2\log(1-t),\qquad
 g'(t)=\frac{-t^2+4t-1}{(1-t)^2}.
$$

Starting at zero, $g$ first decreases and then increases, with a single interior zero. [threshold.py](threshold.py) brackets it by $l=0.4546$ and $r=0.4547$ using the forty-term series for $-\log(1-t)$ with error at most $t^{41}/(1-t)$. The objective at that zero is at least

$$
       \frac{l}{1-l}\exp\left(\frac{-\log(1-l)}{r^2}\right)>\frac{125}{8},
$$

where retaining the terms through degree twenty of the exponential already suffices.

At $\lambda=125/8$ the same script verifies an additional table of the [edge inequality](README.md), using both interval proofs. This gives $\mu_{125/8}\ge(1677/2000)\alpha$. At any sufficiently small fixed positive activity the mean is less than $\eta\alpha$, since $\mu_\lambda\le n\lambda$ and $\alpha\ge n/2$. The mean is continuous and strictly increasing in activity for nonempty forests, since its derivative with respect to log activity is the positive variance. Each claimed integer rank is therefore a mean in one fixed compact interval inside $(0,\Lambda)$, as required.

Run from this directory with Python 3.9 or later.

~~~
python3 -IB threshold.py
~~~

The two table checks cover 26,395 and 7,019 terminal intervals. The exact arithmetic certifies the constants. The uniform limiting argument is a proposed mathematical proof and requires independent review.
