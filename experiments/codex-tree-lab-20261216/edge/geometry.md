# The sharp midpoint penalty and a limiting shape attained at finite activity multipliers

Fix $\lambda_n\sim c(\log n)^3$ with $0<c<\infty$. For forests of degree at most $\Delta\ge3$, including unrestricted degree, use [the support theorem](support.md) and its normalization
$$
 Z_n=\frac{(\alpha-X)\log\log n}{\Gamma n},\qquad
 \Gamma=\frac{h_{\Delta-1}}6,\qquad C=\frac1{c^{1/3}\log2},\qquad \rho=e^{-C}.
$$
Here $\alpha$ is maximum independent-set size and a random independent set of size $X$ has weight $\lambda_n^X$. Let $[l,u]\subset[0,1]$ be the smallest closed interval supporting a weak limit of $Z_n$. Write
$$
               w=u-l,\qquad m=(u+l)/2,\qquad y=\min(m,1-m).
$$
The function $F=F_1$ from [the finite optimization](support.md) depends on the degree cap. Define
$$
 J(t)=F(t)-t,\qquad I(t)=\int_0^t\frac{ds}{F(s)},\qquad
 t_*=\inf\{t>0:J(t)=1/2\}.
$$
Then $0<t_*<\infty$. We derive two consequences of the proposed support theorem.

* The **largest** coefficient $\eta$ giving $w+\eta|l+u-1|\le\rho$ for every limit is
  $$
                              \eta=\frac{\rho}{1+2t_*}.             \tag{1}
  $$
* If $C\ge I(t_*)$, the **entire** feasible region, in coordinates $(m,w/\rho)$, is independent of $c$. This threshold is sharp. Let $t_y\in[0,t_*]$ be the unique solution of $J(t_y)=y$, setting $J(0)=0$. For every such $C$, the widths possible at midpoint $m$ are exactly
  $$
    0\le\frac{w}{\rho}\le
               W(y)=\frac{y+t_y}{t_*+1/2}
                         \exp\big(I(t_*)-I(t_y)\big).              \tag{2}
  $$
  At a particular midpoint $0<y<1/2$ this same formula starts to hold **exactly** at the earlier threshold $C=I(t_*)-I(t_y)$. Below that threshold the largest scaled width is strictly smaller.

As in the support theorem, connected trees suffice. Within each admissible interval the probability law is arbitrary.

## 1. The largest coefficient

By [the support theorem, §2](support.md) every pair of rates has sum at least one, and $F(t)\le t+1/2$ with equality for all sufficiently large $t$ by [the perturbed transfer bound](skew.md). Thus $J$ is nondecreasing and concave as an infimum of affine functions with nonnegative slopes. By [the bounds near zero](ratios.md), $F(t)\sim(3/4^{1/3})t^{2/3}$ there, so $J(0)=0$ by continuity and $I$ is finite and continuous at zero. This gives the claimed bounds on $t_*$. Concavity forces $J$ to be strictly increasing up to $t_*$, and $J=1/2$ thereafter. The function $I$ is strictly increasing onto $[0,\infty)$.

Take $0<\eta<1$ and set $\theta=2\eta/(1-\eta)$, $T=1/\theta$. The maximum over feasible pairs of $w+\eta|l+u-1|$ equals
$$
        \eta+(1-\eta)X_\theta(C),\qquad
        X_\theta(C)=T^{-1}I^{-1}\big((I(T)-C)_+\big).
$$
Indeed the maximum for each of the two signs is given by [the support theorem, §5](support.md) and [the substitution for $X_\theta$](ratios.md). Hence the proposed inequality holds exactly when
$$
                 I^{-1}\big((I(T)-C)_+\big)\le d,\qquad
                 d=\rho(T+1/2)-1/2 .
$$
A negative $d$ fails immediately. For $d\ge0$,
$$
                I(T)-I(d)\ge\log\frac{T+1/2}{d+1/2}=C,
$$
with strict inequality if and only if $d<t_*$. Thus the midpoint inequality holds exactly for $d\ge t_*$, or $\eta\le\rho/(1+2t_*)$. Larger coefficients at least one already fail at $l=u=0$. This proves (1).

## 2. All multipliers

For $t\ge0$ put
$$
       T(t)=I^{-1}\big(C+I(t)\big),\qquad
       B(t)=I(t)-\log(t+1/2).
$$
The maximum width divided by $\rho$ at the given midpoint equals
$$
 \begin{aligned}
 W_C(y)
       &=\frac1{\rho}\inf_{t\ge0}\frac{y+t}{T(t)+1/2}\\
       &=\inf_{t\ge0}(y+t)\exp\big(B(T(t))-I(t)\big).              \tag{3}
 \end{aligned}
$$
To see this, the two endpoint inequalities of [the support theorem](support.md) at $\theta=1/T>0$ combine to give
$$
         w\le\frac{y+I^{-1}((I(T)-C)_+)}{T+1/2}.
$$
For $T\le T(0)$ the strongest is at $T=T(0)$. Parameterize the remaining $T$ by $T(t)$. This already enforces $w\le 2y$ by $t=0$ and $w\le\rho$ by $t\to\infty$, since $F(s)=s+1/2$ eventually. These are all the constraints. The exponential form follows from $I(T(t))=C+I(t)$.

Here is a scalar rule for minimizing (3) at any $C>0$. Define
$$
 K_C(t)=(T(t)+1/2)\frac{F(t)}{F(T(t))}-t.
$$
Use $F(0)=0$. This continuous function increases weakly from zero to $1/2$ and is constant at $1/2$ for $t\ge t_*$. Indeed $T'(t)=F(T(t))/F(t)$ for $t>0$ and
$$
            K_C'(t)=\frac{T(t)+1/2}{F(T(t))}
                                \big(F'(t)-F'(T(t))\big)\ge0
$$
almost everywhere, by concavity of $F$ and $T(t)>t$. All functions here are locally Lipschitz on $(0,\infty)$, and $T$ has positive continuous derivative there, so the differentiations and monotonicity conclusion are valid. The derivative in $t$ of $(y+t)/(T(t)+1/2)$ has the sign of $K_C(t)-y$. Thus **any** $t$ with $K_C(t)=y$ gives the infimum. In particular $W_C$ is strictly concave on $[0,1/2]$. It is concave as an infimum of affine functions, and equality in a chord at an interior point would give the same positive finite minimizing $t$ for both endpoints of the chord. Their two values of $y$ would both equal $K_C(t)$, which is impossible.

## 3. Where the profile stops changing

Since $F(t)\le t+1/2$, the function $B(t)$ is strictly increasing up to $t_*$ and constant thereafter. This follows by differentiating on $(0,\infty)$ and using continuity at zero. Thus $W_C(y)$ is nondecreasing in $C$ by (3). If $C+I(t_y)\ge I(t_*)$ then $T(t_y)\ge t_*$ and $K_C(t_y)=J(t_y)=y$. Evaluating (3) at this minimizer gives (2). If $0<y<1/2$ and $C+I(t_y)<I(t_*)$, then $B(T(t_y))<B(t_*)$, so the same trial value gives a strict upper bound below (2).

Finally $t_y\downarrow0$ as $y\downarrow0$, proving sharpness of the global threshold. At $y=0$ and $y=1/2$ the scaled maximum is respectively zero and one for every $C$. The latter is the unique widest midpoint by (1).
