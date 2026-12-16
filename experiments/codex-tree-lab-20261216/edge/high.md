# Subcubic trees up to every fixed fraction below one

This extends the [binary result](binary.md) across the remaining activity range. Two tools make the extension possible. A bounded increasing function of the occupation probability gives the sharp variance power even at high activity. A polynomial test on twelve moments detects failure of unimodality in the **limiting density of the tilted size**. This last distinction matters because the tilt preserves coefficient log-concavity and can change unimodality.

Use the law on independent sets with weight $\lambda^j$ for a set of size $j$, and write $X$ for the size, $\mu_\lambda=EX$, $\alpha$ for the independence number and $i_j$ for the counts. A break means $i_j^2<i_{j-1}i_{j+1}$. All graphs in this note are forests or trees of maximum degree at most three.

## Proposed results

Let
$$
     \lambda_2=\frac{1/\sqrt2}{(1-1/\sqrt2)^3},\qquad
     \lambda=\frac{p}{(1-p)^3},\quad
     b(\lambda)=\log_2(2p),\qquad 0<p<1 .
$$
Write $\lambda_*=72.9401052\ldots$ for the [shifted binary calibration](../curvature/shift.md).

1. At **every fixed positive activity**, the maximum variance of $X$ at order $n$ has order $n$ for $\lambda<\lambda_2$, $n\log n$ for $\lambda=\lambda_2$ and $n^{2b(\lambda)}$ for $\lambda>\lambda_2$.
2. At **every fixed $\lambda\ge\lambda_*$**, the longest possible run of consecutive breaks below $\mu_\lambda$ has order $n^{b(\lambda)}$.
3. Fix **any $0.911942\le c<1$**. For forests let $A(\lambda)$ be the infimum of $\mu_\lambda/\alpha$ over nonempty finite members of the class. For connected trees let $A(\lambda)$ be the lower limit of the minimum ratio at each order as the order grows. Let $A(L)=c$ and $\beta=b(L)$. Then the longest run below or at $c\alpha$ has order
$$
                             (n/\log n)^\beta.                    \tag{1}
$$
4. The [central-window threshold](near.md) holds with $b=b(\lambda)$ at every fixed $\lambda\ge\lambda_*$. In particular, among breaks within one standard deviation of the mean, the least relative rank is $A(\lambda)+\Theta(n^{1/(2b)-1})$.

All results apply to both classes at every sufficiently large order. The constants may depend on the fixed activity or fraction. The run upper bounds allow weak log-convexity. For fractions tending to one with $n$ there is no uniformity assertion. With unrestricted ranks the [global order](../curvature/runs.md) is $n/\log\log n$.

## 1. A change of variables for the transfer inequality

Fix a reference activity $L=p/(1-p)^3$ with $1/\sqrt2\le p<1$. Set
$$
 s=\frac{\log2}{-\log p},\quad k=-\log p,\quad
 \kappa=\frac{1-p}{p},\quad a=\frac{5\log2}{2(3+\kappa)}.
$$
Thus $s\ge2$, $0<\kappa<0.42$ and $0.5<a<0.58$. The symbol $a$ here is used only for the change of variables.

Root each nontrivial tree at a leaf. Write $t$ for a vertex's occupancy probability in its descendant subtree at any activity $\lambda\le L$, and $t_i$ for the corresponding child probabilities. Put
$$
    h=-\log(1-t),\qquad z=\log\frac{k}{-\log t},\qquad
    P(z)=(1+\tanh(az))(1-\tanh(az)/5).
$$
At $t=p$ we have $h=h_*=-\log(1-p)$ and $z=0$. The function $P$ is strictly increasing from zero to $8/5$, and $t^{-s}=2^{e^{-z}}$. We will prove
$$
                            t^s\sum_i P(z_i)\le P(z).            \tag{2}
$$

First suppose there are two children. As a function of $h$, $z$ is concave since its derivative is $(e^u-1)/u$ with $u=-\log t$ decreasing in $h$. Hence
$$
          z_1+z_2\le \frac{\kappa}{k}(h_1+h_2-2h_*).
$$
In the new variable the log-odds are $r(z)=-\log(e^{k e^{-z}}-1)$. By the odds recursion,
$$
                    h_1+h_2-2h_*\le r(0)-r(z).
$$
Indeed $t/(1-t)=\lambda\exp(-h_1-h_2)$ and $L=\exp(r(0)+2h_*)$.

Now $r'(z)=u/(1-e^{-u})$ where $u=k e^{-z}$. The derivative of $u/(1-e^{-u})$ in $u$ is at most one by $1-u\le e^{-u}$. Thus $r(z)+k e^{-z}$ is convex. Use its tangent at zero with $r'(0)=k/(1-p)$ to obtain
$$
       z_1+z_2\le y(z)=-z+\kappa(e^{-z}-1).                      \tag{3}
$$
It suffices to bound the sum of the two $P$ values with equality in (3), by increasing one argument.

## 2. The scalar comparison

For a fixed sum $y=z_1+z_2$ put $u=\tanh(ay/2)$, $T=\tanh(ay)$, $v_i=\tanh(az_i)$ and $W=1+v_1v_2$. Then
$$
     0<W\le1+u^2,\qquad
     P(z_1)+P(z_2)=\frac85+\frac{(2+4T)W-T^2 W^2}{5}.            \tag{4}
$$
The first bound follows from $W=\cosh(ay)/(\cosh(az_1)\cosh(az_2))$, maximized at equal arguments. The identity uses $v_1+v_2=TW$.

### The range with equal maximizers

When $u\ge-1/5$, the quadratic in (4) is increasing through the upper endpoint. Its derivative there, multiplied by five, is $(2+8u-6u^2)/(1+u^2)>0$. Thus the sum is at most $2P(y/2)$. For $y=y(z)$ we need
$$
    G(z)=\log P(z)-\log P(y/2)+(\log2)(e^{-z}-1)\ge0 .
$$
The chosen $a$ gives $G(0)=G'(0)=0$. We verify strict convexity throughout this range of $z$, an interval containing zero since $y(z)$ decreases strictly.

With $v=\tanh(az)$ write
$$
   (\log P)'(z)=a D(v),\qquad (\log P)''(z)=-a^2 B(v),
$$
$$
     D(v)=-2v-4+\frac{24}{5-v},\qquad
     B(v)=(1-v^2)\left(2-\frac{24}{(5-v)^2}\right).
$$
Since $D$ decreases, $D(u)\le D(-1/5)<1.02$. Also $0\le B(v)\le4/3$. Differentiating gives
$$
 G''(z)=e^{-z}\left(\log2-\tfrac12 a\kappa D(u)\right)
               -a^2 B(v)+\tfrac14 a^2 B(u)y'(z)^2 .
$$
The first parentheses exceed $0.565$. This proves $G''>0$ when $z\le0$ since $(4/3)\cdot0.58^2<0.565$.

When $z\ge0$, the condition $u\ge-1/5$ implies $az\le-ay\le\log(3/2)$, so $z<0.82$. Here $-1/5\le u\le0$, giving $B(u)\ge0.96\cdot1.04$, and $|y'|\ge1$. For $0\le z\le0.6$ use $B(v)\le1.04$ and $e^{-z}>0.54$. For $0.6\le z<0.82$ use $v\ge\tanh(0.3)>0.29$, so $B(v)<0.85$, and $e^{-z}>0.43$. Both substitutions give $G''>0$. This proves the comparison in the equal case.

### The remaining range

Now $u<-1/5$, so $z>0$. Increasing the sum to the boundary $u=-1/5$ in (4) gives the bound $2(1-1/5)(1+1/25)=208/125$. If $z\ge1.1$ then $ay\le-az<-0.55$, hence $T<-1/2$ and (4) gives the sharper upper bound $8/5$.

For $z\ge0$ put $x=e^{-z}$. Using $a>1/2$ gives
$$
         2^{e^{-z}}P(z)\ge\frac85\,R(x),\qquad
         R(x)=2^x\frac{2+3x}{2(1+x)^2}.
$$
We have $R(0)=1$ and
$$
 \frac{R'(x)}{R(x)}
        =\log2-\frac{1+3x}{(1+x)(2+3x)}>0.14 .
$$
The subtracted fraction is less than $0.55$ by the positive quadratic $0.1-0.25x+1.65x^2$. This proves $R(x)>1+0.14x$ for $x>0$. When $z\le1.1$ we have $x>0.32$, so $(8/5)R(x)>208/125$. The bound is always above $8/5$.

This finishes (2) for two children. It also shows that $t^{-s}P(z)>8/5$ for all finite $z$, since for $z<0$ the equal case gives at least $2P(y/2)>2$. The single-child comparison is therefore strict. Zero children are immediate.

## 3. Sharp powers at every activity

Clip the weight as in [powers.md](powers.md),
$$
       \psi(t)=\min(P(z),8t^{s/2}),\qquad w(t)=t/\psi(t)^{1/s}.
$$
These weights are comparable to $\sqrt t$ uniformly for all positive activities up to $L$. Indeed $P(z)\asymp(-\log t)^{-2a}$ as $t\to0$, so the second term realizes the minimum near zero. All constants are uniform when $L$ ranges over a compact interval in $[\lambda_2,\infty)$.

On edges from a vertex to its child use weights $w(t)t_i/w(t_i)$. If the first term realizes the parent minimum, the sum of $s$th powers is at most one by (2). Any one entry to the power $s$ is at most
$$
             \frac{P(z_i)}{t^{-s}P(z)}
                \le\frac{P(z(L/(1+L)))}{8/5}<1,
$$
where $z(t)$ denotes the transform of the probability $t$. If the second term realizes the parent minimum, the row sum is at most $t^{s/2}\cdot 2(8/5)/8\le 2/5$. Thus both row and individual edge bounds hold. The [inverse norm estimate](powers.md) proves the upper variance power $2-2/s=2b(L)$ when $s>2$, and $O(n\log n)$ at equality.

The [binary construction](degree.md) gives the matching variance lower bounds at all orders. Below $\lambda_2$ use the [two-sided estimate](powers.md) at a reference activity just below $\lambda_2$ but at least the given activity. Its concave-power comparison holds at every smaller activity, with probabilities bounded below on the fixed compact interval between them. The lower bound there is the [linear variance inequality](martingale.md). This proves the first result.

## 4. Testing a density by twelve moments

The [binary curvature calculation](binary.md) covers $p_*\le p\le0.8145$, where $\lambda_*=p_* /(1-p_*)^3$. For $0.8145\le p<1$ consider the same limiting sum $S$ from the three branches at the center. It has mean zero, a strictly positive smooth density $f$ on the real line, and moments of every order by [the branching construction](degree.md) and [the profile theorem](profiles.md). For each fixed activity, the convergence of the core and the resulting law of $S$ follow as in [binary.md, §3](binary.md) from the bounded initial path lengths, $2p^2>1$, and the geometric estimates in [degree.md](degree.md). These ingredients hold for arbitrary $p\in(1/\sqrt2,1)$, uniformly on its compact subintervals.

We prove that $f$ cannot increase to a mode $m$ and decrease thereafter, allowing weak monotonicity on both sides. Suppose it could. Then
$$
                        -(x-m)f'(x)\,dx
$$
is a probability measure. Indeed integration by parts gives its integral against any polynomial $P$ as
$$
                   E[P(S)+(S-m)P'(S)].                          \tag{5}
$$
All boundary terms vanish by monotonicity in the tails and the finite absolute moments of every order. For instance on the right, bound $x^j f(x)$ by twice the integral of $x^{j-1}f(t)$ for $x/2\le t\le x$, which tends to zero for positive integers $j$. Taking $P=1,x,x^2$ gives total mass one, mean $-m$ and second moment $3 E S^2$. Thus $|m|\le\sqrt{3 E S^2}$.

For
$$
                  P(x)=(20000-7000x^2+740x^4-23x^6)^2
$$
the [integer checker](high.py) proves throughout $0.8145\le p<1$ that
$$
          E S^2<3,\qquad
             E[P(S)+S P'(S)]\ \pm\ 3 E[P'(S)]<0               \tag{6}
$$
for **both** signs. Since $|m|<3$, the integral (5) of this nonnegative square would be negative. This contradiction proves the claim.

In particular $f$ is not log-concave, since a positive log-concave probability density is unimodal. Its smoothness and strict positivity therefore give an open interval of strictly positive log-curvature. This argument does not need its exact location.

### Verifying (6)

Take $q=p/(1+p)$. Write $W_0,W_1$ for the conditional martingale limits on an individual branch, and $V$ for the mixture with weights $1-p,p$. Each $W_i$ has mean $i-q$. The law of $W_0$ is the sum of two independent copies of $V$ divided by $-2p$, and $W_1$ uses two independent copies of $W_0$ with that divisor. The center is occupied with probability $q$, giving $S$ the law of the sum of three independent $W_0$ in this case and three independent $V$ otherwise.

Scale all three branch variables by $1+p$ and denote their respective order-$j$ moments by $X_j,Y_j,V_j$. Their zeroth moments are one and the first moments are $-p,1,p^2$. For $j\ge2$ write
$$
 z_j=(-2p)^j,\quad D_j=(z_j-2)(z_j+2p),\qquad
 B_j(U)=\sum_{i=1}^{j-1}\binom ji U_i U_{j-i}.
$$
The two conditional recursions give
$$
 \begin{aligned}
 D_j X_j&=z_j B_j(V)+2p B_j(X),\\
 D_j Y_j&=2 B_j(V)+(z_j-2+2p)B_j(X),\\
 V_j&=(1-p)X_j+pY_j .
 \end{aligned}
$$
Here $D_j>0$ since $2p^2>1$. Use the common polynomial denominator
$$
                  R_j=\prod_{k=2}^j D_k^{\lfloor j/k\rfloor}.
$$
When multiplying two earlier moments with indices summing to $j$ the exponents in their denominators add to at most those for $R_j$. For interior indices the factor $D_j$ is still available. Thus the recursions for numerators use integer polynomial operations only.

For $E S^j$, two binomial convolutions give the moments of the three-fold sums. The common denominator is now $(1+p)^{j+1}R_j$, including the mixture probabilities and undoing the scale. Use the common denominator at degree two for the first comparison in (6) and at degree twelve for the other two. For each difference to be proved positive let $B(p)$ denote the numerator of degree at most $m$. The checker expands
$$
             (2000+2000x)^m
                  B\left(\frac{1629+2000x}{2000+2000x}\right).
$$
All coefficients are strictly positive for each of the three polynomials. Since $x\ge0$ parametrizes the desired interval, (6) follows.

## 5. Runs below the mean and below fixed fractions

For the **mean cutoff**, the variance upper bound throughout $0<\lambda\le L$ from §3 and the [mean-centered run estimate](../curvature/runs-upper.md) give $O(n^{b(L)})$ at every $L\ge\lambda_*$. For the lower bound take the three-branch core at $L$ as in [binary.md, §3](binary.md). A branch of height $h$ has order comparable to $2^h$ and the signed scale for the sum is $-Y_\infty(-2p)^h/(1+2p)$. Choose the height parity so an interval of positive log-curvature lies strictly below zero in positive-scale coordinates. This uses the density of $S$ or its reflection, by §4 or the earlier binary certificate.

Take the largest height of that parity with $C 2^h\le n/2$ where $C$ is an upper bound for the core order divided by $2^h$. Fill the remaining vertices with a path joined at a leaf at the bottom of the core. The path variance is $O(n)$ by geometric covariance decay and its centered contribution is negligible on the core scale. The [joining argument](bounded.md) preserves the limit and first two moments. The [profile theorem](profiles.md) converts the interval below zero into $\Omega(n^{b(L)})$ consecutive breaks below the actual mean.

For a **fixed fraction** from (1), the [threshold properties](glue.md) and the [decoration bound](binary.md) give a unique finite $L>\lambda_*$. The [optimization in log-activity](defect.md) and its [bounded-degree extension](glue.md) apply with the transfer of §3 and $b(\lambda)$ on $[\lambda_*,L]$. The derivative of $b$ in log-activity has a positive lower bound there. This proves the upper bound of (1).

The lower construction from [binary.md, §3](binary.md) works at this $L$ with two changes. First, use the strict curvature interval from §4 if the original binary interval does not reach $L$. Its location is fixed and finite, so it contributes only $O((n/\log n)^\beta)$ to the rank estimate. Second, for the auxiliary pieces choose $m=\lceil(\log n)^k\rceil$ for any fixed integer $k$ with $k(1-\beta)>1$. Then the mean error $O(nm^{\beta-1}+m)$ is $o(n/\log n)$ and the variance $O(nm)$ is negligible compared with $(n/\log n)^{2\beta}$. All bracketing estimates apply uniformly on a compact neighborhood of the fixed $L$. This proves (1).

## 6. Moving the interval into the central window

The upper arguments of [near.md](near.md) apply unchanged using §3. For the lower construction there the positive log-curvature supplied by §4 may be far from the center. Here is how to fit it within one standard deviation at a prescribed activity $\lambda$.

Take a negative point $y$ of strict positive log-curvature for the law of $S$ or its reflection, choosing the height parity accordingly. Denote this oriented variable by $W$. As in [profiles.md, §6](profiles.md), the mean of the law tilted by $e^{\theta W}$ increases continuously from $-\infty$ to $\infty$ with positive continuous standard deviation. It preserves the sign of log-curvature at $y$. Choose $\theta<0$ so that $y$ lies strictly below the tilted mean and strictly within one tilted standard deviation, by first centering there and then increasing $\theta$ slightly.

In the [degree construction](degree.md) at activity $v$ near $\lambda$, put
$$
                     C(v)=Y_\infty(v)/(1+2p(v)).
$$
Choose the first bracketing index at every step, using identical copies at exact equality. This gives a positive right limit $C_+$ at $\lambda$. Indeed the starting path lengths are uniformly bounded, and every fixed finite number of steps involves only finitely many comparisons of rational functions of $p(v)$, since $v=p(v)/(1-p(v))^3$. Each comparison stabilizes as $v$ tends down to $\lambda$. Thus every fixed-height normalized mean difference has a right limit. The convergence to $Y_\infty$ is uniform here by [the bracketing estimates](fraction.md) and the binary version of that argument, with a uniform positive lower bound. This proves the right-limit claim even when a comparison at $\lambda$ itself is an equality.

Use the lower construction of [near.md, §3](near.md) for sequences $u/n^{1/(2b)}\to\infty$. At the chosen height $h$ use
$$
        B_h=C_+(2p(\lambda))^h,\qquad
        v_h=\lambda e^{-\theta/B_h}>\lambda
$$
to design the core and choose the auxiliary trees at activity $v_h$. Use a uniform upper bound for the core order on the compact interval when choosing $h$. The actual scale $C(v_h)(2p(v_h))^h$ divided by $B_h$ tends to one, since $h/B_h\to0$. The estimates in that construction are uniform here and give
$$
       (X-\mu_{v_h})/B_h\Longrightarrow W,\qquad
       \mu_{v_h}-A(v_h)\alpha\le u/2+O(\sqrt n),
$$
with convergence of the first two moments in the first assertion.

Now evaluate exactly these graphs at $\lambda$. This tilts the last normalized variable by $e^{\theta (X-\mu_{v_h})/B_h}$. Uniform exponential moments from [profiles.md](profiles.md) prove convergence to the tilted $W$, with convergence of both moments. The change in mean is $O(B_h)$ and the change in $A$ is $O(1/B_h)$ by [Lipschitz continuity](glue.md). Since $B_h\asymp u^b\gg\sqrt n$ with $B_h/\sqrt n\to\infty$, both $B_h$ and $n/B_h$ are $o(u)$. Therefore $\mu_\lambda-A(\lambda)\alpha\le u$ for all sufficiently large orders. The local profile theorem now supplies the central run, and the same sequence argument as in [near.md](near.md) yields the result with a fixed threshold constant.

## Replay and dependencies

~~~
python3 -IB high.py
~~~

The standalone [checker](high.py) uses integer polynomial arithmetic and the Python 3.9+ standard library. It tests the elementary scalar bounds in §§1–2, checks the first twelve moments independently by rational evaluations at three parameters, and verifies 9, 246 and 246 strictly positive coefficients in §4. The scalar estimates on exponentials use twelve Taylor terms after the constant, with the remaining terms bounded by a geometric series. The binary calibration up to $p=0.8145$ still uses [its own exact checks](binary.md). The degree, variance, joining and profile arguments are mathematical dependencies beyond the finite tests.
