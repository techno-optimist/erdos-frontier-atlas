# The largest holes for every irrational phase

Consider the [factorial series](fock.md)
$$
 f(z)=\sum_{k\ge0}e^{\pi i\alpha k^2}\frac{z^k}{(k!)^{1/p}},
 \qquad\beta=1-1/p,\qquad 2\le p<\infty .
$$
For irrational $\alpha$ let $\epsilon_q=\|q\alpha\|_{\mathbb R/\mathbb Z}$ and $X_q=q/\epsilon_q$. Then the covering radii satisfy
$$
 \boxed{\displaystyle
 \rho_n\asymp_{p}(n+1)^{1/2-\beta}
      +\sup_{q\ge1}\frac{X_q}{q(n+X_q)^\beta}
 }\qquad(n\ge0).                                                   \tag{1}
$$
The two sides may both be infinite. The following consequences are immediate.

* A finite covering radius for even one derivative is equivalent to a common finite radius for all derivatives, and to $\inf_q q^{p-1}\epsilon_q>0$.
* For $p>2$, $\rho_n\to0$ if and only if $q^{p-1}\epsilon_q\to\infty$.
* For $0\le\gamma\le1/2-1/p$, the rate $\rho_n=O((n+1)^{-\gamma})$ is equivalent to
$$
 \inf_q q^{\,1/(1/p+\gamma)-1}\epsilon_q>0.
$$
Indeed the $q$-term at fixed $n$ is asymptotic as $q\to\infty$ to $(q^{p-1}\epsilon_q)^{-1/p}$. If this tends to zero, split off a fixed finite prefix for the limit in $n$. For the last test, multiplying the $q$-term by $(n+1)^\gamma$ and maximizing in $n$ gives a quantity comparable to $X_q^{1/p+\gamma}/q$, as is seen by taking $n=\lfloor X_q\rfloor$ and comparing the ranges $n\le X_q$ and $n\ge X_q$.

## 1. The scale near a given circle

Use the notation of the factorial note, in particular
$$
 r=r_n(x)=\frac{x}{(n+x)^\beta},\qquad
 Q^2=(1/x-\beta/(n+x))^{-1}\in[x,px].
$$
For $x\ge1$ put
$$
 L=L(x)=\max_{q\ge1}\min\left(\frac{\sqrt x}{q},
                         \frac1{\sqrt x\,\epsilon_q}\right).
$$
Dirichlet approximation gives $L\ge c>0$, and irrationality gives $L=o(\sqrt x)$, by first excluding arbitrarily large $q$ in $L/\sqrt x$ and then treating each fixed $q$. Also $L(y)\asymp L(x)$ for $x/2\le y\le 2x$ by termwise comparison.

We first prove that for all sufficiently large $x$, uniformly in $n$, every point of modulus $r$ is within
$$
 C r L/\sqrt x                                                       \tag{2}
$$
of a zero of $f^{(n)}$. Write $t=\log r$ and
$$
 U(t)=\max_{j\ge0}\log a_j,\qquad a_j=r^j((n+j)!)^\beta/j!,
 \qquad m(x)=\tfrac12\log(Q L).
$$
The right derivative of $U$ is $\lfloor x\rfloor$ by the ratio test. We will use two facts with uniform constants. The first is
$$
 \log|f^{(n)}(re^{i\theta})|\le U(t)+m(x)+C,                           \tag{3}
$$
and the second is that for every $\theta$ there is a point with log radius and angle each within $C L/\sqrt x$ of $t,\theta$ where (3) holds in the reverse direction with $-C$. In the reverse inequality $U,m$ are evaluated at that point's own radius.

To prove this use the normalized chart of Section 2 of [the factorial note](fock.md). For arbitrary phase it approximates the model $T(w)$ with absolute error $O_B(x^{-1/4})$ on each fixed $w$-disk, by summing the two displayed correction terms absolutely. At $w=0$ its normalizing denominator is comparable to $e^{U(t)}\sqrt Q$. When $L$ is bounded by a fixed constant the model lattice has shortest length bounded below, since its squared lengths are of the form $h^2/Q^2+4\pi^2 Q^2(h\alpha-k)^2$ for integers $h,k$. The compactness and mean-square proof in [the spiral note, Section 2](spiral.md) gives bounded modulus on fixed disks and a value bounded below somewhere in a fixed disk. This proves both estimates in that case. In changing center by bounded $w$ one uses
$$
 U(t+\operatorname{Re}w/Q)=U(t)+x\operatorname{Re}w/Q+O_B(1),
$$
by integrating $\lfloor x\rfloor$ and using $dx/dt=Q^2$.

For large $L$ choose a maximizing $q$ and let $a$ be nearest to $q\alpha$. These integers are coprime since reducing would increase both entries in the minimum. Put $\delta=\alpha-a/q$ and $A=1-2\pi i\delta Q^2$. Then
$$
 M=Q/(q|A|)\asymp L .
$$
Write $\theta+2\pi\alpha n+2\pi\delta x-\pi a=2\pi m/q+\omega$ with $m$ an integer and $|\omega|\le\pi/q$. The discrete Fourier coefficients $b_\ell$ of
$$
 c_j=\exp(\pi i a j^2/q+\pi i a j+2\pi i m j/q)
$$
all have modulus $q^{-1/2}$ by the cyclic correlation argument in [the short converse](phase.md). Use the Gaussian Poisson formula there with $w=iQ\omega$, which accounts for the factor $e^{i\omega j}$ up to a constant phase. The approximation of the derivative itself is still at its own chart origin. Thus the modulus at the chart origin is at most
$$
 C\sqrt M \sum_{v\in\mathbb Z}
        \exp(-2\pi^2 M^2(v+q\omega/(2\pi))^2)\le C'\sqrt M.
$$
If $\omega=0$ the term $v=0$ dominates in modulus and gives a lower bound $c\sqrt M$ for large $M$. To arrange $\omega=0$, change the angle by at most $\pi/q$ if $|\delta|x\le1$. This is $O(L/\sqrt x)$ in that case. Otherwise keep the angle and change $x$ by at most $1/(2q|\delta|)=O(\sqrt x L)$. This changes $t$ by $O(L/\sqrt x)$ and preserves $M$ up to bounded factors, since the relative change in $x$ is $o(1)$. The same $a,q$ may still be used in the formula. This proves (3) and the high-value assertion by choosing the threshold for large $L$ sufficiently high.

## 2. From high values to a zero

About $z_0=re^{i\theta}$ use the chart $z=z_0 e^{w/\sqrt{x}}$. For every fixed $D$ and all sufficiently large $x$ the disk $|w|\le D L$ has log-radius change $o(1)$ and hence $x$ changes by a relative $o(1)$. Set
$$
 u(w)=\log|f^{(n)}(z)|-U(t)-m(x)-\sqrt x\operatorname{Re} w .
$$
The change of $m$ on this disk is bounded by a constant depending only on $p$. Integrating the right derivative of $U$ as above, now retaining quadratic terms using $dx/dt\asymp x$, shows
$$
 u(w)\le C(1+(\operatorname{Re}w)^2).
$$
Also within $C L$ of each point of the half-sized disk there is a point $v$ with
$$
 u(v)\ge c(\operatorname{Re}v)^2-C,
$$
by the high-value assertion, taking $D$ large. These constants are independent of $D$ once the lower threshold for $x$ can depend on $D$.

If there is no zero in the chart then $u$ is harmonic. Applying Harnack's inequality to $C'(D L)^2-u$, using the lower bound at a point near zero, gives $|u|\le C''(D L)^2$ in the disk of radius $3 D L/4$. The interior gradient estimate gives $|\nabla u|\le C''' D L$ on the half-sized disk. Thus for $|w|\le D L/4$ comparison with a nearby $v$ gives
$$
 u(w)\ge c'(\operatorname{Re}w)^2-C_1 D L^2 .
$$
The mean on $|w|=D L/4$ contradicts $u(0)\le C$ when $D$ is sufficiently large. This proves (2).

For bounded $x$ a move to any sufficiently large fixed $x$ costs only $O((n+1)^{-\beta})$. For larger $x$ the bound in (2) is a constant times
$$
 \max_{q\ge1}\frac{\min(x/q,\,1/\epsilon_q)}{(n+x)^\beta}.
$$
For each $q$ the maximum in $x$ is at $X_q$. This proves the upper estimate in (1) for each irrational phase.

In fact the constants here can depend on $p$ alone. Once $D$ is fixed the proof of (2) only needs $x\ge C_p$ and $L(x)/\sqrt x\le1/J$ for some large fixed $J=J_p$. Indeed every use of a relative $o(1)$ only needs a sufficiently small constant. The comparison estimates remain valid throughout the chart by the termwise comparison of $L$. Put
$$
 T=\max(C_p,2J\max_{1\le q\le J} X_q).
$$
For $x\ge T$ the terms of $L(x)/\sqrt x$ with $q\le J$ are at most $X_q/(q x)\le1/J$, and those with $q>J$ are at most $1/q$. For $x<T$ move to $T$ at cost $O(r_n(T))$, bounded by a constant depending only on $p$ times the right side of (1), since $r_n(2J X_q)\le2J r_n(X_q)$ and the relevant $q$ are at most $J$.

## 3. A zero-free disk for a close rational approximation

For the lower bound suppose $x/q^2$ is sufficiently large, where $0<x\le X_q$. Assume the nearest integer $a$ to $q\alpha$ is coprime to $q$, so that $\delta=\alpha-a/q$ satisfies $|\delta|\le1/x$. We claim there is a zero-free disk of radius at least
$$
 c\,r_n(x)/q                                                        \tag{4}
$$
for every $n$, uniformly even if $x\gg n$. Here the chart can be far too large for an absolute Gaussian approximation. Instead we shift the main integral to its complex saddle.

Choose $\theta$ as in Section 1 with $\omega=0$. Write $r=r_n(x)$ and $z=r e^{i\theta+\zeta}$ with $|\zeta|\le b/q$ for a sufficiently small fixed $b>0$. We choose $b$ last, independently of $q$. Up to a nonzero factor the derivative at $z$ is
$$
 \sum_{j\ge0} c_j e^{\Phi(j)},\qquad
 \Phi(y)=H(y)-H(x)+\pi i\delta(y-x)^2+\zeta(y-x),
$$
where
$$
 H(y)=y\log r+\beta\log\Gamma(n+y+1)-\log\Gamma(y+1).
$$
Use the real branch of log gamma on the positive axis and its analytic continuation to the right half-plane.

For sufficiently small fixed $\eta>0$ the following estimates hold on $|y-x|\le 3\eta x$, uniformly in $n$:
$$
 \begin{gathered}
 H'(x)=O(1/x),\quad H''(x)=-1/Q^2+O(1/x^2),\\
 |H'''(y)|\le C/x^2,\qquad
 |\Phi''(y)|\le C/x,\qquad
 \operatorname{Re}\Phi''(y)\le-c/x .
 \end{gathered}                                                     \tag{5}
$$
These follow by differentiating Stirling's formula on disks in a fixed sector by Cauchy's estimates, using $\log r+\beta\log(n+x)-\log x=0$ and $|\delta|\le1/x$. In particular for real $t,v$ in this range we have
$$
 \operatorname{Re}\Phi(t+iv)
 \le C-c(t-x)^2/x+C x(|\zeta|+|v|/x)^2.                            \tag{6}
$$
Indeed first bound the real part and real derivative at $x+iv$ by Taylor from $x$, then use the negative second derivative along that horizontal line and complete the square.

Take half-integers $U,V$ within one of $x-\eta x,x+\eta x$ respectively. Throughout the proof constants in negative exponential bounds may decrease from line to line. Terms of the sum outside $(U,V)$ cost $O(e^{-c x})$ in total. The boundary values are exponentially small by (6) and the outward ratios are bounded away from one by monotonicity of $r(n+j)^\beta/j$ with logarithmic derivative at most $-1/(pj)$, since $|\zeta|\le b/q\le b$ is small. Expand $c_j=\sum_\ell b_\ell e^{2\pi i\ell j/q}$ with $-q/2\le\ell<q/2$. For these frequencies put
$$
 I_\ell=\int_U^V e^{\Phi(y)+2\pi i\ell y/q}\,dy.
$$
Then uniformly
$$
 \sum_{U<j<V} e^{\Phi(j)+2\pi i\ell j/q}
       =I_\ell+O(e^{-c x}).                                         \tag{7}
$$
For clarity integrate the same integrand divided by $1-e^{-2\pi i y}$ around the positively oriented rectangle with real endpoints $U,V$ and heights $\pm h x$. Take $h>0$ sufficiently small depending on $\eta,p$, then $b$ sufficiently small. The residues give the sum. On the vertical edges the reciprocal denominator is at most one and (6) still gives exponential decay after the factor $e^{\pi h x}$ is allowed for. On the lower edge the reciprocal denominator is $1+O(e^{-2\pi h x})$ and on the upper edge it is $O(e^{-2\pi h x})$. The errors are exponentially small by (6), since $C(|\zeta|+h)^2<\pi h/2$. The lower-edge integral without the denominator shifts to the real line with exponentially small vertical edges, proving (7).

For $\ell\ne0$ shift $I_\ell$ to height $\operatorname{sgn}(\ell) d x/q$ with $d>0$ small and fixed. The same vertical-edge bound applies. The factor from the frequency is $e^{-2\pi|\ell|d x/q^2}$ and the cost in (6) is at most $e^{C+C(b+d)^2x/q^2}$. Choose $0<d<h$ small and then $b\le d$ so that $C(b+d)^2\le\pi d$. Integration gives
$$
 |I_\ell|\le C\sqrt x\, e^{-\pi d|\ell| x/q^2}+C e^{-c x}.           \tag{8}
$$

For $I_0$ there is a saddle $y_*$ with
$$
 \Phi'(y_*)=0,\qquad |y_*-x|\le C(1+b x/q),\qquad
 |\Phi(y_*)|\le C(1/x+b^2 x/q^2).
$$
In fact on the circle of the stated radius with a sufficiently large fixed constant the linear term $\Phi''(x)(y-x)$ dominates the constant and quadratic remainder in $\Phi'(y)$ by (5). Then apply Taylor again for the value. Taking $b$ sufficiently small ensures that $|\operatorname{Im}y_*|<h x$. Shift the integral to height $\operatorname{Im}y_*$, again with exponentially small vertical errors. With $y=y_*+s\sqrt x$ and real $s$, (5) bounds the integrand after division by $e^{\Phi(y_*)}$ by $e^{-c s^2}$. On $|s|\le x^{1/10}$ its exponent is $x\Phi''(y_*)s^2/2+O(|s|^3/\sqrt x)$. Thus
$$
 I_0=\sqrt x\,e^{\Phi(y_*)}
 \left(\sqrt{\frac{2\pi}{-x\Phi''(y_*)}}+o(1)\right)+O(e^{-c x}),
$$
where the square-root factor has modulus bounded below uniformly. Choose $b$ still smaller to make the constant multiplying $b^2$ in the bound on $|\Phi(y_*)|$ satisfy $C b^2<\pi d/2$. Since all $|b_\ell|=q^{-1/2}$, (7)–(8) show that $b_0 I_0$ dominates the sum of every other term in modulus once $x/q^2$ is sufficiently large. Indeed the relative nonzero-frequency cost is at most a constant times $\sum_{j\ge1}e^{-\pi d j x/(2q^2)}$, plus exponentially small errors since $q\le\sqrt x$ and we may take $Cb^2$ smaller than every fixed decay exponent in those errors. The derivative does not vanish for $|\zeta|\le b/q$. The local logarithm gives (4).

## 4. Completing the lower bound

First, every $n$ satisfies $\rho_n\ge c_p(n+1)^{1/2-\beta}$. For $R=(n+1)^{1/p}$,
$$
 \log\left(\frac{M_{f^{(n)}}(R)}{|f^{(n)}(0)|}\right)=O_p(n+1).
$$
For $j\le C_p(n+1)$ the relative terms are bounded by $(C'_p(n+1))^j/j!$, and beyond this the forward ratio is at most $1/2$ for large fixed $C_p$. Jensen's formula bounds the number of zeros within $R/2$ by $O_p(n+1)$. If $\rho_n<R/4$, disks about those zeros of radius $\rho_n$ cover the disk of radius $R/4$. Comparing areas gives the lower bound, also immediate when $\rho_n\ge R/4$.

If $X_q/q^2$ is bounded above by the fixed threshold in Section 3, its contribution in (1) is at most a constant times $\sqrt{X_q}/(n+X_q)^\beta\le C(n+1)^{1/2-\beta}$. If $a,q$ have a common divisor, reducing leaves $X_q$ unchanged and increases its contribution, since the distance to the nearest integer is divided by that same divisor. Thus (4) covers all remaining terms. The constants are independent of $n,q,\alpha$. In particular if the supremum is infinite, for each fixed $n$ the zero-free disks furnished by (4) have unbounded radii. This completes the proof of (1).

## 5. All disk radii at once

For every $1\le p<\infty$ and $R\ge0$ write
$$
 \Delta_n(R)=\sup_{|z|\le R}\operatorname{dist}(z,Z(f^{(n)})).
$$
With $r_n(0)=0$ the answer at every scale $X\ge0$ is
$$
 \Delta_n(r_n(X))\asymp_{p,\alpha}
 (n+1)^{-\beta}+\sup_{q\ge1}\frac{r_n(\min(X,X_q))}{q}.               \tag{9}
$$
Indeed the arguments in Sections 1–3 work for this full range of $p$. At $p=1$ the factorial calculation has $\beta=0$, $Q^2=x$ and the same estimates, with the ordinary exponential series amplitudes. Restricting the maximum over $x$ in Section 2 to $0<x\le X$ gives the upper bound. For the lower bound,
$$
 \Delta_n(0)\ge c_p(n+1)^{-\beta}
$$
because after division by $f^{(n)}(0)$ and substitution $z=w/(n+1)^\beta$ the sum of the nonconstant terms in modulus is bounded by $\sum_{j\ge1}|w|^j/(j!)^{1/p}$, which is small for small $|w|$. This accounts for $x=\min(X,X_q)<1$. Reduce the fraction as in Section 4. For large $x/q^2$ use (4) at this $x$. In the remaining case $x\ge1$ with $x/q^2$ bounded above, the Jensen estimate of Section 4 gives $\Delta_n(r_n(x))\ge c_p r_n(x)/\sqrt x$, sufficient since $x\le X$. To verify that estimate at radius $r_n(x)$, the relative terms up to $j=C_p x$ are bounded by $(C'_p x)^j/j!$ since $r_n(x)(n+j)^\beta\le C'_p x$ there. Beyond this the ratio is at most $(j/x)^{-1/p}$ and bounded by $1/2$ for large enough $C_p$. Thus Jensen bounds the number of zeros at half the radius by $O_p(x)$ and the same area argument applies.

Thus for $p=1$, corresponding up to rotation to the deformed exponential at a unit parameter, $\Delta_n(R)\asymp_\alpha 1+\sup_q\min(R/q,1/\epsilon_q)$.

For $p>1$ and a fixed $R>0$, $X\asymp_{p,R}(n+1)^\beta$ and
$$
 \Delta_n(R)\asymp_{p,\alpha,R}
 \sup_{q\ge1}\min\left(\frac1q,\frac{(n+1)^{-\beta}}{\epsilon_q}\right).
$$
This tends to zero for every irrational $\alpha$. For $0<\gamma\le\beta/2$, the upper bound $O((n+1)^{-\gamma})$ holds exactly when
$$
 \inf_{q\ge1}q^{\beta/\gamma-1}\epsilon_q>0 .
$$
Indeed the expression for a given $q$, multiplied by $(n+1)^\gamma$, is maximized up to a constant when $(n+1)^\beta\asymp X_q$. The same power criterion holds in any fixed nonempty open disk. Sufficiency follows by inclusion. If the test fails, take $q\to\infty$ exhibiting that failure, reducing the nearest fractions as in Section 4. Then $X_q/q^2\to\infty$ since $\beta/\gamma\ge2$. Choose a nonzero interior point of modulus $r_*$ and $n=\lfloor(X_q/r_*)^{1/\beta}\rfloor$, so $r_n(X_q)\to r_*$. The freedom in $m$ in Section 1 puts the centers in (4) arbitrarily near this point as $q\to\infty$. Their distances to the zeros are at least $c r_*/q$, contradicting the proposed rate since $X_q^{\gamma/\beta}/q\to\infty$.

## 6. Rational phases

For rational $\alpha=a/q$ in lowest terms the argument of Section 3 applies with $\delta=0$ for every sufficiently large $x$, since it only needs $|\delta|\le1/x$ and $x/q^2$ large. Take $m=an$ in Section 1, so the zero-free disks in (4) can all be centered on the same ray $\theta=\pi a$. Taking $x\to\infty$ for fixed $n$ proves $\rho_n=\infty$. For $p>1$ and any fixed $r>0$, the solution of $r_n(x)=r$ tends to infinity as $n\to\infty$. Thus a fixed disk about $r e^{\pi i a}$ of radius $c r/q$ misses all zeros of every sufficiently late derivative. Together with Section 5 this shows that for $p>1$ the cofinite property of Erdős #906 holds in the factorial family exactly at irrational phases.


See [the possible decay exponents](spectrum.md) for a continued-fraction
form and consequences of these estimates. For prior work and related
results on the pits effect see [the spiral note](spiral.md#prior-work).
These are proposed uniform estimates, pending external review.
