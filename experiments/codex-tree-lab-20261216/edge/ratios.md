# How close can a nonconstant law come to the last rank?

Use [the support theorem](support.md) for a fixed degree cap $\Delta\ge3$ or unrestricted degree. Let $\lambda_n\sim c(\log n)^3$ with $0<c<\infty$, put $C=1/(c^{1/3}\log 2)$ and $\Gamma=h_{\Delta-1}/6$. Take $l,u$ to be the support endpoints of a weak limit of
$$
             \frac{(\alpha-X)\log\log n}{\Gamma n}.
$$
Here $X$ is the size of a random independent set with weight $\lambda_n^X$ on a forest of order $n$, and $\alpha$ is the independence number.

**Example.** At $c=1$ every nonconstant limit satisfies
$$
        0<l<u<1,\qquad u<4l,\qquad 1-l<4(1-u).                       \tag{1}
$$
But $u>2l$ is attainable even for subcubic trees. The example and all the results below hold at each stated degree cap in its own units.

**Proposed general result.** For the function $F_1$ of [the support theorem, (1)](support.md), define
$$
       I(T)=\int_0^T\frac{dx}{F_1(x)},\qquad
       \theta_c=\frac{1}{I^{-1}(C)} .
$$
Every nonconstant limit stays strictly inside $(0,1)$. The exact supremum of $u/l$ over these limits is $1+\theta_c$, and it is **not attained**. The same holds for $(1-l)/(1-u)$. As $c\to\infty$,
$$
                     \theta_c\sim 4 c(\log2)^3 .
$$
More precisely, at **fixed** $c$ the largest possible upper endpoint for given $l$ satisfies
$$
 u_{\max}(l)=(1+\theta_c)l
       -\frac{4\theta_c^{5/2}F_1(1/\theta_c)^{3/2}}{3\sqrt3}\,
                        l^{3/2}+o(l^{3/2})\qquad(l\downarrow0).     \tag{2}
$$

## 1. Bounds from a single binary vertex

Write $\alpha_0=x+\theta$, $\beta_0=x$, $\kappa=3/4^{1/3}$. For any $0\le r,s\le1$ we have
$$
 \begin{aligned}
 F_\theta(x)&\ge \kappa\min\left\{
   (\alpha_0\beta_0^2 r(1-s)^2)^{1/3},
   (\beta_0\alpha_0^2 s(1-r)^2)^{1/3}
                          \right\},\\
 F_\theta(x)&\le \kappa(\alpha_0\beta_0^2)^{1/3}.                   \tag{3}
 \end{aligned}
$$
For the upper bound take a pattern with two equiprobable leaves. Choose positive labels with product one, making the root cost $\alpha_0 a_{\rm root}$ and the two leaf costs $\beta_0 a_i/2$ equal. The entropy in bits is one. This pattern meets even the subcubic equality constraint.

For the lower bound, at each vertex the expected cost is the probability of visiting it times its label times $\alpha_0$ or $\beta_0$ according to parity. At an odd binary vertex take a fraction $r$ of its own cost and a fraction $1-s$ of each child's cost. At even binary vertices swap $r,s$. This counts no cost more than once. Suppose an odd vertex has mass $p>0$ and the children have conditional masses $q,1-q$. By the product constraint on labels and the arithmetic-geometric mean inequality the charged cost is at least
$$
         3p\big(\alpha_0\beta_0^2 r(1-s)^2 q(1-q)\big)^{1/3}.
$$
Use the analogous expression at even vertices. The binary entropy in bits satisfies
$$
       H_2(q)\le 2\sqrt{q(1-q)}\le(4q(1-q))^{1/3}.
$$
For the first inequality on $0<q<1/2$, put $z=\frac12\log((1-q)/q)$. The derivative in $q$ of $2\sqrt{q(1-q)}-H_2(q)$ is $2(\sinh z-z/\log 2)$. This changes sign once from positive to negative as $q$ increases since $\sinh z/z$ increases from one to infinity with $z$. The difference vanishes at both endpoints. Symmetry gives the rest. Finally $\sum pH_2(q)$ over the binary vertices is the leaf entropy, by decomposing the logarithm of each path probability into its steps. This proves (3).

Taking $r=s=1/3$ gives $F_\theta(x)\ge(\alpha_0\beta_0^2)^{1/3}$. For $\theta>0$ take instead
$$
                      1-r=s=(\beta_0/\alpha_0)^{1/3}.
$$
Then the minimum gives
$$
  F_\theta(x)\ge \kappa(\alpha_0\beta_0^2)^{1/3}
                              \left(1-(\beta_0/\alpha_0)^{1/3}\right).
$$
In particular
$$
              F_1(x)\sim\kappa x^{2/3},\qquad
              I(T)\sim 4^{1/3}T^{1/3} \quad\text{at zero}.         \tag{4}
$$
This proves integrability. At infinity $I$ diverges since $F_1(x)\le x+1/2$. The inverse defining $\theta_c$ is therefore well defined, and (4) implies the displayed large-$c$ equivalent.

## 2. Where the endpoint constraint becomes homogeneous

Equation (1) of [the support theorem](support.md) gives $F_\theta(x)=\theta F_1(x/\theta)$ when $\theta>0$. Thus its upper value for $u-(1+\theta)l$ is
$$
          X_\theta(C)=\theta I^{-1}\big((I(1/\theta)-C)_+\big).    \tag{5}
$$
This maximum is zero for $\theta\ge\theta_c$ and positive for $0<\theta<\theta_c$. Therefore $u\le(1+\theta_c)l$, and there are pairs with $u>(1+\theta)l$ for each smaller positive $\theta$. Reflecting across $1/2$ gives the second constraint, so every nonconstant limit has $0<l<u<1$.

Put $T=1/\theta_c$. As $\theta$ increases to $\theta_c$ from below, differentiability of $I$ at $T$ and (4) yield
$$
       X_\theta(C)\sim K(\theta_c-\theta)^3,\qquad
       K=\frac{1}{4\theta_c^5 F_1(T)^3}.
$$
If $l>0$ and $u=(1+\theta_c)l$, then $(\theta_c-\theta)l\le X_\theta(C)$, impossible. This proves nonattainment.

For all sufficiently small $l>0$, any feasible $u$ satisfies $l+u\le1$ by the ratio bound already obtained. Here $u-(1+\theta)l$ always dominates the reflected expression. The support characterization therefore gives
$$
  u_{\max}(l)=(1+\theta_c)l-
           \max_{0\le t\le\theta_c}\big(tl-X_{\theta_c-t}(C)\big).
$$
The maximizing $t$ tends to zero since $X_\theta(C)$ is positive and nonincreasing for $\theta<\theta_c$. Bounding $X_{\theta_c-t}(C)$ above and below by $(K\pm\epsilon)t^3$ near zero and maximizing the cubics shows that the correction is asymptotic to $2l^{3/2}/(3\sqrt{3K})$. This is (2).

## 3. The numerical example without optimizing over trees

At $c=1$ we need to show $1<\theta_c<3$. For the lower bound, substitute $x=t^3$ in (3) and apply Jensen's inequality to $(1+t^3)^{-1/3}$ as a convex function of $t^3$. This gives
$$
 \int_0^1 \frac{dx}{F_1(x)}
      \ge 4^{1/3}\int_0^1 (1+t^3)^{-1/3}\,dt
      \ge (16/5)^{1/3}>\frac1{\log2}.
$$
For the upper bound on $\theta_c$ use $\theta=3$, $x=t^3$, $r=3/(3+4t)$ and $s=t/(4+t)$ in the lower estimate of (3). We get
$$
  \frac{3t^2}{F_3(t^3)}
   \le \max\left\{
       \left(\frac{(3+4t)(4+t)^2}{12(3+t^3)}\right)^{1/3},
       \left(\frac{(4+t)(3+4t)^2}{4(3+t^3)^2}\right)^{1/3}
            \right\}\le \frac{9+7t-3t^2}{8}
$$
for $0<t\le1$. For the last comparison cube both sides, clear the positive denominators, and substitute $t=z/(1+z)$. After clearing powers of $1+z$, both resulting difference polynomials have strictly positive coefficients, as verified in the [integer check](ratios.py). Continuity gives the endpoint at one. Thus
$$
             \int_0^1\frac{dx}{F_3(x)}
                \le23/16<1/\log2 .
$$
This proves $1<\theta_c<3$ and hence (1). For the finite arithmetic run the following with Python 3.9 or later.

~~~
python3 -IB ratios.py
~~~
