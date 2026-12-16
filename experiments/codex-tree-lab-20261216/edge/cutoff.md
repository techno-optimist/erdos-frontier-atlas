# The sharp activity threshold away from equality

The [first martingale estimate](martingale.md) and the [five-branch construction](window.md) left a small interval of activities between their thresholds. This note closes that interval by using the integer number of children. The [critical case](critical.md) is treated separately.

**Proposed theorem.** For each fixed activity $0<\lambda<\lambda_5$, where

$$
 p=1/\sqrt5,\qquad \lambda_5=p/(1-p)^6=15.67367648\ldots ,
$$

the size of an independent set of a growing forest, weighted by $\lambda$ to the size and standardized by its mean and standard deviation, converges to a standard normal. The variance is of order the number of vertices. These statements hold uniformly on compact subintervals of $(0,\lambda_5)$. For every fixed $\lambda>\lambda_5$ there is a sequence of bounded-degree trees for which the variance is superlinear and the standardized limit is non-Gaussian.

The last part is exactly [the construction](window.md). This note proves the first part. There is no assertion about the optimal rank interval of log-concavity here. A threshold for universal normality need not be a threshold for that different property.

## 1. What the martingale proof needs

Keep the symbols $t_v,h_v,H_v$ from the [martingale proof](martingale.md). In particular $H_v$ is the sum of $h_w$ over the children $w$ of $v$. In place of $L_v=\kappa+H_v$ use

$$
                     L_v=\kappa+f(H_v)
$$

where $\kappa>0$, $f(y)\ge c_0 y$ for $y\ge0$ and some $c_0>0$, and $f$ has polynomial growth. It suffices to find $\rho<1$ such that

$$
             \sum_{w\text{ child of }v}t_w^2 L_w\le \rho L_v . \tag{1}
$$

Indeed the matrix in §1 of that proof then has norm at most $\sqrt\rho$. In §§2–3 the lower bound $L_v\ge\kappa$ and the uniform decay of $t_v L_v^2$ as $H_v\to\infty$ still hold. For the row tail in §3 we use $\sum h_w/L_v\le1/c_0$ in place of one, and the same factor applies to the Cauchy–Schwarz bound for the variance of the conditional variance sum in §4. All later steps are unchanged.

## 2. Two cubics

Write

$$
 h_*=-\log(1-p),\qquad H_*=5h_*,\qquad
 c=\frac{2(1-p)/p-1/(pH_*)-1/h_*}{5+1/p}.
$$

Use $D=1/25$, $E=1/5$ and set

$$
 \begin{aligned}
 g(y)&=1+c(y-H_*)+D(y-H_*)^2, & f(y)&=y\,g(y),\\
 Q(x)&=1+5c(x-h_*)-E(x-h_*)^2, & P(x)&=x\,Q(x).
 \end{aligned}
$$

The [rational checker](cubic.py) gives $0<c<1/200$ and $1/2<h_*<3/5$. Thus $g(y)\ge1-c^2/(4D)>0.99$. Also $f$ is strictly increasing, as its derivative has positive leading coefficient and negative discriminant.

We will use two facts.

1. For all $0<t\le\lambda_5/(1+\lambda_5)$, with $h=-\log(1-t)$ and $H=\log(\lambda_5(1-t)/t)$,
$$
                 t^2 f(H)\le P(h). \tag{2}
$$
2. For any finite list of nonnegative real numbers $x_i$,
$$
                 \sum_i P(x_i)\le f\left(\sum_i x_i\right). \tag{3}
$$

Here is how they imply (1). At each smaller activity $\lambda$, replace $H$ in (2) by $H_\lambda=\log(\lambda(1-t)/t)$ on its admissible range. Since $f$ is strictly increasing, the inequality becomes strict. Also $P(h)>0$ there and $P(h)/t\to Q(0)>0$ at zero. The ratio $t^2 f(H_\lambda)/P(h)$ tends uniformly to zero at zero because $f$ is cubic. By compactness, on any fixed closed activity interval inside $(0,\lambda_5)$ the ratio is bounded above by some number strictly below one. Since $t^2/P(h)$ is bounded too, one can choose $\kappa>0$ small enough that

$$
            t^2(\kappa+f(H_\lambda))\le \rho P(h)
$$

still holds with $\rho<1$. Sum over children and apply (3) with $x_i=h_w$ to get (1).

## 3. Why integrality helps

To prove (3), fix the total $y>0$ and the number of entries and maximize the sum of the cubics over this compact simplex. Among maximizers choose one with the fewest positive entries. Write $P(x)=a x+b x^2-E x^3$. For any pair of entries of sum $s$,

$$
      P(x)+P(s-x)=P(s)+(3Es-2b)x(s-x).
$$

If both entries are positive, the coefficient of $x(s-x)$ must be positive, since otherwise replacing the pair by $s,0$ cannot decrease the sum. Consequently the two entries must be equal. Thus there are some **integer** $d\ge1$ equal positive parts $x=y/d$ and the remaining parts are zero. The zero-total and empty cases are immediate.

It remains to check $Q(x)\le g(dx)$ for each integer $d\ge1$ and $x\ge0$. The difference is

$$
          c(d-5)x+D(dx-H_*)^2+E(x-h_*)^2 .
$$

For $d\ge5$ it is nonnegative term by term. For $d=1,2,3,4$ its leading coefficient is positive and [the checker](cubic.py) gives strictly negative discriminant in each case. Allowing real $d$ close to five from below would spoil this argument at $x=h_*$.

## 4. The scalar bound

For (2) write $R(t)=P(h)-t^2 f(H)$ at activity $\lambda_5$. At $t=p$ one has $h=h_*$, $H=H_*$ and $p^2H_*=h_*$. Hence $R(p)=0$. The two curves are tangent there by the choice of $c$. Indeed with $t=1-e^{-h}$ we have $dH/dh=-1/t$, so at $h_*$

$$
 \frac{d}{dh}\log\left(\frac{t^2 f(H)}h\right)
 =\frac{2(1-p)}p-\frac1{pH_*}-\frac cp-\frac1{h_*}=5c .
$$

This matches the logarithmic derivative of $Q$ there, giving $R'(p)=0$.

For $0<t\le0.01$ we have $h\le0.02$, $Q(h)>0.9$, $H\le Y=\log(16/t)$ and $Y>7$. Then $g(Y)\le1+Y/200+Y^2/25\le Y^2/10$. The function $tY^3$ increases over this range, and $\log1600<8$. Therefore $t^2f(H)\le t^2Y^3/10\le0.512t< P(h)$.

For $0.35\le t\le0.75$, direct differentiation gives

$$
 (1-t)^2 R''(t)=P'(h)+P''(h)
 -2(1-t)^2 f(H)+(3-2t)f'(H)-f''(H).
$$

The checker gives a strictly positive lower bound on six subintervals covering this whole range. Together with tangency this proves (2) throughout the range.

On the remaining intervals $[0.01,0.35]$ and $[0.75,0.941]$, the checker bounds $P(h)-r^2 f(H(l))$ below on subintervals $[l,r]$, using monotonicity of $f$ and decreasing $H$. This is enough for the admissible points, because $\lambda_5/(1+\lambda_5)<0.941$ and $f(H)\ge0$ there. These two checks respectively use 29 and 8 subintervals.

## 5. Replay and scope

~~~
python3 -IB cubic.py
python3 -IB mesh.py
~~~

The code brackets $p$ by squaring rational endpoints. It performs rational interval arithmetic with outward enclosure of logarithms. For a log argument $y\ge1$ it removes an integer power of two and uses

$$
 \log x=2\sum_{k=1,3,\ldots,33}\frac{z^k}k+R,\qquad
 z=\frac{x-1}{x+1},\quad
 0\le R\le \frac94\,3^{-35},\qquad 1\le x\le2.
$$

Here $k$ runs through the odd integers in the indicated range. The same enclosure gives $\log2$. Each resulting lower endpoint is rounded down and each upper endpoint up to a multiple of $10^{-12}$. Every subinterval must either pass the stated strict test or split into two passing subintervals. Exceeding the depth cap is a failure. Neither the equality at $p$ nor the derivative equality there depends on numerical rounding.

[mesh.py](mesh.py) checks the same inequalities a second way. It expands both cubics in ordinary powers and bounds their linear and quadratic coefficients separately. On each of 931 fixed intervals of width $10^{-3}$ it bounds the expanded expression term by term, using the same three ranges for $t$ as above. For $1\le x\le2$ the logarithm uses $\sum_{k=1}^{32}(1-1/x)^k/k$, rounding each term down to a multiple of $10^{-12}$. The tail is at most $2^{-32}$, so an upper correction of $10^{-9}$ covers truncation and rounding, also for each copy of $\log 2$. The script checks the four degree cases again and verifies that inserting the fractional degree $4.99$ into the comparison at $h_*$ would fail.

The proof addresses both strict sides of $\lambda_5$. At equality the contraction can lose its uniform margin. The [critical-case argument](critical.md) handles this loss for standardized weak convergence.
