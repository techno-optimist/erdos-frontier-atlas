# The variance crossover and sharp powers for earlier runs

For each $d=2,3,4,5$ put
$$
 p_d=\frac1{\sqrt d},\qquad \lambda_d=\frac{p_d}{(1-p_d)^{d+1}}.
$$
Write $p=p(\lambda,d)$ for the unique solution of $\lambda=p/(1-p)^{d+1}$ in $(0,1)$, and put
$$
        s=\frac{\log d}{-\log p},\qquad
        \beta=1-\frac1s=\log_d(dp).
$$

**Proposed crossover.** For each $d$ in this list, throughout a fixed two-sided neighborhood of $\lambda_d$, the largest possible variance of the size of an independent set in an $n$-vertex forest of maximum degree at most $d+1$, when sets of size $j$ have weight $\lambda^j$, satisfies
$$
   \max\operatorname{Var} X\ \asymp\
                  n\sum_{j=0}^{\lfloor\log_d n\rfloor}(dp^2)^j .    \tag{1}
$$
The constants are uniform in $n$ and $\lambda$ there. Trees suffice for the lower bound. For $d=5$ the upper bound holds without any degree restriction.

In particular the order is $n\log n$ if $|\lambda-\lambda_d|=O(1/\log n)$, with constants allowed to depend on the constant in this window. At each fixed nearby $\lambda<\lambda_d$ it is $n$, and at each fixed nearby $\lambda>\lambda_d$ it is $n^{2\beta}$. The [degree theorem](degree.md) gives the corresponding Gaussian cutoffs and the lower constructions for (1).

**Proposed sharp exponents for runs.** Let $\mu_L$ denote the mean at activity $L$ in the forest under consideration. Call rank $j$ a strict break if $i_{j-1}i_{j+1}>i_j^2$ for the independent-set counts. For the two [off-center calibrations](../curvature/shift.md), the maximum length of an interval of consecutive strict breaks entirely at ranks $j\le\mu_L$ has order $n^{\beta}$ at every sufficiently large order $n$. Here $\beta$ uses $p(L,d)$.

| $d$ | $L$ from the calibration | $\beta$, approximately | Upper bound applies to | Trees attaining the order |
|---|---:|---:|---|---|
| 2 | $72.94010526\ldots$ | 0.641015 | Subcubic forests | Subcubic, all those ranks below $0.91195\alpha$ |
| 3 | $55.50118236\ldots$ | 0.633692 | All forests | Maximum degree seven, all those ranks below $0.88275\alpha$ |

These powers are sharp with the **mean cutoff** $j\le\mu_L$. For a different forest a numerical cutoff such as $0.88275\alpha$ need not lie below that forest's $\mu_L$. We do not assert an upper power at a fixed fraction of $\alpha$ here. For unrestricted ranks the [longest-run theorem](../curvature/runs.md) has a different scale.

## 1. A transfer estimate for all powers near two

Use the root recursion of [the martingale proof](martingale.md), with occupation probabilities $t_v$, log-vacancy costs $h_v=-\log(1-t_v)$, $H_v=\sum_w h_w=\log(\lambda(1-t_v)/t_v)$ over children, and differences $D_v$ of the two conditional means. Thus $D_v=1-\sum_w t_w D_w$.

Suppose there are weights $w_v$ satisfying $c\sqrt{t_v}\le w_v\le C$ such that
$$
          A_{vu}=\frac{w_v t_u}{w_u}
$$
on edges to children, zero elsewhere, has every entry at most $\eta<1$ and every row sum of $s$th powers at most one. We allow $s$ to vary in a fixed compact interval inside $(1,\infty)$ with uniform constants. Then $U_v=w_vD_v$ satisfies $U=w-AU$ and the martingale variance identity gives $\sigma^2\le C'\sum_v U_v^2$.

We refine the [inverse norm argument](../curvature/runs-upper.md) to handle $s=2$ and nearby powers uniformly. Group the absolute inverse entries, which are downward path products, into $(\eta^{j+1},\eta^j]$ for $j\ge0$. If $N_j(v)$ counts such entries in row $v$, the antichain and column bounds there say
$$
       N_j(v)\le\min(n,\eta^{-s(j+1)}),\qquad
       \sum_v N_j(v)\le n .
$$
Since the input vector $w$ is bounded, we obtain
$$
\begin{aligned}
  \sum_v U_v^2
    &\le 2 C^2 \sum_{j\le k}\eta^{j+k}\sum_v N_j(v)N_k(v)\\
    &\le C' n\sum_{j\ge0}\eta^{2j}\min(n,\eta^{-s(j+1)})\\
    &\le C'' n\sum_{i=0}^{\lfloor\log_d n\rfloor}
                                        (d^{1-2/s})^i .           \tag{2}
\end{aligned}
$$
For the last line take $x_j=-sj\log_d\eta$. Up to $x_j\le\log_d n$ each summand after $n$ is removed is at most a constant times $d^{(1-2/s)x_j}$, and each unit interval contains boundedly many $x_j$. Past that point sum the tail $n\eta^{2j}$ to get $O(n^{1-2/s})$, comparable to the final summand. All constants are uniform even as $s$ passes through two. Here $d^{1-2/s}=dp^2$. Bounding the cross terms before summation avoids an extra logarithm at equality.

## 2. Bounded degree via a concave power

Fix a reference activity $L$ for $d=2,3,4$, and let $p=p(L,d)$, $s=\log d/(-\log p)$. Root at a leaf in each nontrivial component so every vertex has at most $d$ children. Write $h_*=-\log(1-p)$ and define
$$
                 \gamma=\frac{s d (1-p)h_*}{1+dp}.
$$
Whenever $s>1$ and $\gamma<1$, take
$$
            P(h)=h^\gamma,\qquad f(H)=d^{1-\gamma}H^\gamma.
$$
Concavity gives $\sum_i P(h_i)\le f(\sum_i h_i)$ for at most $d$ parts. For $0<t\le L/(1+L)$ set $h=-\log(1-t)$ and $H=\log(L(1-t)/t)$. Then
$$
                         t^s f(H)\le P(h).                         \tag{3}
$$
Indeed differentiate the logarithm of the ratio on the interior in the variable $\log(t/(1-t))$. After dividing the derivative by $1-t>0$, the result is
$$
        s-\gamma\left(\frac1{(1-t)H}+
                                      \frac{t}{(1-t)h}\right).
$$
Both terms in parentheses increase strictly, the second because $(e^h-1)/h$ increases. The derivative vanishes at $p$, where $H=d h_*$, and the ratio there is $dp^s=1$. This proves (3). It remains valid upon replacing $L$ by any smaller activity in $H$ on the corresponding domain, since $f$ is increasing.

Use $w_v=t_v/P(h_v)^{1/s}$. The row bound now follows from (3), and a single entry has $s$th power at most $d^{\gamma-1}<1$, since $h_u\le H_v$. The weights are bounded above and below by positive constants on compact positive activity ranges by the degree bound.

At $p=p_d$ the three $\gamma$ values are strictly below one, by [powers.py](powers.py). Thus these choices work uniformly throughout a sufficiently small two-sided neighborhood for each $d=2,3,4$, giving the upper bound in (1) by (2). For the binary run in the table, $p<4/5$ since $L<100$. In this range
$$
       \gamma\le\frac{2\log 2\cdot h_*}{1+2p}
             \le\frac{2\log 2\cdot\log 5}{1+8/5}<1.
$$
Here $1-p\le-\log p$ and $h_* /(1+2p)$ increases since $(1-p)h_*\le p$. This comparison also works at the [earlier binary calibration](../curvature/trees.md).

## 3. Weights for unrestricted arity

For unrestricted numbers of children we use the [two cubic polynomials](cutoff.md) with parameters adjusted to $p,s,d$. Write $H_*=d h_*$ and
$$
 c=\frac{s(1-p)/p-1/(pH_*)-1/h_*}{d+1/p},\qquad
 g(y)=1+c(y-H_*)+D(y-H_*)^2,\qquad
 Q(x)=1+dc(x-h_*)-E(x-h_*)^2,
$$
$$
                        f(y)=y g(y),\qquad P(x)=x Q(x).
$$
Here $D,E>0$ are constants in the polynomials. The required properties are

* $f$ is strictly increasing and (3) holds at the reference activity $L=p/(1-p)^{d+1}$, with $P(h)>0$ up to the right endpoint and $Q(0)>0$.
* $\sum_i P(x_i)\le f(\sum_i x_i)$ for any finite list of nonnegative real numbers, and $Q(x)<g(x)$ for $x\ge0$.

To obtain the weight bound in §1, put
$$
         \psi(t)=\min(P(-\log(1-t)), K t^{s/2}),
                   \qquad w_v=t_v/\psi(t_v)^{1/s}.
$$
Since $P(-\log(1-t))\asymp t$ as $t\downarrow0$, these weights are bounded above and at least $c'\sqrt{t_v}$. If the minimum at the parent is $P(h_v)$, the row condition follows exactly as before. A single edge has $s$th power at most $Q(h_u)/g(h_u)$ by $f(H_v)\ge f(h_u)$, uniformly below one by compactness. If the second term is smaller, the row sum of $s$th powers is at most
$$
                      t_v^{s/2} f(H_v)/K .
$$
Choose $K$ large enough to bound this by $1/2$. This is possible uniformly since $H_v\le\log(L/t_v)$ and $f$ is cubic. Again one can use any smaller activity with the weights for $L$.

### Near the degree-five branching threshold

For $d=5$, use $D=1/25$, $E=1/5$. At $p=1/\sqrt5$ we have $s=2$ and exactly the [critical cubic bounds](cutoff.md). Their margins away from the contact point persist in an open parameter interval. Here are the details.

The slope $c$ stays positive, the derivative of $f$ stays positive by its strict discriminant test, and the four strict degree comparisons for one to four children persist by continuity. The cases of five or more children remain true term by term in the quadratic comparison from that proof. The dependence on $p$ is continuous. At the contact point $t=p$ the difference $R(t)=P(h)-t^s f(H)$ vanishes and has zero derivative for every nearby parameter, since $dp^s=1$ and $c$ enforces tangency by the derivative computation in [§4 of the cubic argument](cutoff.md) with $s$ in place of two. Its second derivative is strictly positive on a neighborhood of the original contact point and remains so for nearby parameters. This proves (3) there. At $t$ near zero the ratio in (3) is $O(t^{s-1}(1+|\log t|)^3)$ uniformly for $s$ near two. On the remaining compact part the original inequality was strict, including at the right endpoint, hence persists also on the moving domain, by continuity. The same argument retains positivity of $Q$ on the whole relevant interval.

This proves the upper half of (1) for $d=5$ without a degree restriction. The [bracketing construction](degree.md) supplies the lower half for all four values of $d$. Finally $dp^2=1+O(|\lambda-\lambda_d|)$ near the threshold, giving the stated window from the geometric sum.

### The ternary calibrations

For $d=3$, use $D=1/100$, $E=3/100$ with
$$
          p\in[0.66869,0.66870]\quad\text{or}\quad
          p\in[0.67033,0.67034].
$$
These include the [shifted](../curvature/shift.md) and [original](../curvature/trees.md) ternary examples. The [rational script](powers.py) checks $2<s<3$, $55<L<60$, $|c|<0.002$, $3<H_*<4$, and the positivity of $f'$ by a negative discriminant.

For the comparison on lists of parts, the [pair identity for cubics](cutoff.md) reduces it to $Q(x)\le g(mx)$ for each integer $m\ge1$. The difference equals
$$
            c(m-3)x+D(mx-H_*)^2+E(x-h_*)^2.
$$
At $m=3$ this is immediate. The script tests strict negativity of the discriminant at $m=1,2,4$ and positive coefficients of the negative discriminant as a polynomial in $m-4$ for $m\ge4$. This includes the strict single-child condition.

For the scalar inequality use a rational polynomial in place of the noninteger power. Concavity of $t^{s-2}$ bounds it by its tangent at $p$. Since $p^s=1/3$, this yields
$$
  t^s\le W(t)=U t^2+V t^3,\qquad
            U=\frac{3-s}{3p^2},\qquad V=\frac{s-2}{3p^3}.
$$
Then $R(t)=P(h)-W(t)f(H)$ still vanishes to first order at $p$.

For $0<t\le0.01$ use $Y=\log(60/t)>8$. We have $W(t)\le t^2$, $P(h)>0.9t$ and $f(H)\le f(Y)\le Y^3/20$, since $1+0.002Y+0.01Y^2\le Y^2/20$. The increasing function $tY^3$ has value below $0.01\cdot9^3$ at the right endpoint, so $R(t)>0$.

On $0.6\le t\le0.8$ use
$$
\begin{aligned}
 (1-t)^2R''(t)
  ={}&P'(h)+P''(h)-(2U+6Vt)(1-t)^2 f(H)\\
     &+[U(3-2t)+Vt(5-4t)]f'(H)-(U+Vt)f''(H).
\end{aligned}
$$
The verifier gives a positive lower bound, proving the comparison there by tangency. On $[0.01,0.6]$ and $[0.8,0.985]$ it checks the strict difference by monotonicity bounds on subintervals. Namely on $[l,u]$ evaluate $P(h)$ by intervals and subtract $W(u)$ times $f$ at the largest possible nonnegative $H$ using $l$ and the upper bound on $L$. If that log argument would be below one, use one since no admissible point remains. We have $L/(1+L)<0.985$. These checks give $P(h)>0$ up to the endpoint since $W f\ge0$ and equality in the comparison occurs only at $p$, where $P(h_*)=h_*$.

## 4. From powers to runs

For either row of the opening table use the weights for its reference activity $L$. At all lower positive activities the same row and single-edge estimates apply. For bounded degree and arbitrarily small activities use the same clipping $\psi(t)=\min(P(-\log(1-t)),K t^{s/2})$ as in §3. The argument applies since $f(H)=O(1+H)$ there and the single-edge bound $d^{\gamma-1}<1$ holds when the first term gives the minimum. This gives both bounds on the weights uniformly down to zero. In the unrestricted case §3 already provides both bounds. Formula (2) thus gives
$$
                    \sup_{0<\lambda\le L}\sigma_\lambda
                               = O(n^\beta).
$$
The [mean-centered run estimate](../curvature/runs-upper.md) gives the claimed upper bound for every interval of breaks below the cutoff $\mu_L$.

For the lower bound use the corresponding [off-center tree and attached path](../curvature/shift.md). Here are the changes needed to reach the exact exponent and every order. Let $T_h$ be the main tree before the path is added, $R$ the fixed attached tree, and $w=1+|R|$. Write $\overline M=M+1-x$ for the bound on expected size per path vertex with its copy of $R$ before joining. In that construction $\overline M/\alpha_R$ is strictly below the claimed rank fraction.

Choose a sufficiently large **fixed** integer $K$. For the required order $n$ take the largest odd $h$ with
$$
                     |T_h|+w K d^h\le n .
$$
Take $m=\lfloor(n-|T_h|)/w\rfloor$ decorated path vertices, and append the remaining fewer than $w$ vertices as a plain path suffix. This gives $K d^h\le m=O_K(d^h)$ and $n=\Theta_K(d^h)$ by the maximal choice of $h$. Join the path at its first vertex as before. Degrees satisfy the claimed bounds. Conditional on the path states, the contribution per decorated vertex still has mean at most $\overline M$. The bounded suffix adds $O(1)$, and the total path contribution $Y$ before joining has variance $O(m)$ by the same path covariance estimate, using the maximum of the two activities on this path.

Put $a=dp$ and use the signed scale $L_h=C(-a)^h$ and center $c_h$ equal to $D m_h+E Y$ from [the lattice limit argument](../curvature/limit.md), where $D=d+1$ is the central degree. The proof there and in [the shift calculation](../curvature/shift.md) still applies since $m/a^{2h}\to0$. The limiting variable has mean zero, since $s=q$ in the notation of the lattice proof. The normalized count after joining also has a bounded second moment. Indeed its unconditioned second moment around the same center is bounded by the branching calculation and the variance estimate for $Y$. Conditioning multiplies this bound by at most $1+L$. Thus convergence of the first moment gives
$$
                         \mu_L=c_h+o(|L_h|).
$$
In both examples $C<0$ and $h$ is odd, so $L_h>0$. Choose a closed interval of positive length of strict positive log-curvature **entirely below zero**, which is possible at the negative test point of [shift.md](../curvature/shift.md). All the corresponding consecutive ranks are therefore below $\mu_L$ for large $h$.

They have rank at most $m\overline M+O(d^h)$, with the implicit constant independent of $K$, by the center formula and $a<d$. Since $\alpha\ge m\alpha_R$, taking $K$ large enough once gives the desired strict rank fractions. The block length is $\Omega(a^h)=\Omega_K(n^\beta)$, proving sharpness.

## Replay

~~~
python3 -IB powers.py
python3 -IB degree.py
~~~

The [power checker](powers.py) reuses the rational interval and logarithm functions in [cubic.py](cubic.py). Its three scalar ranges use 24, 2 and 5 intervals for the shifted example and 24, 3 and 5 for the original example. The [degree checker](degree.py) handles the lower construction. The exponent result also uses the [separate off-center certificate](../curvature/shift.py). The arguments extending the comparisons to the limits and the exponent conclusions require mathematical review.
