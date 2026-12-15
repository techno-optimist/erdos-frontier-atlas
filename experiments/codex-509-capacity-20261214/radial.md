# A capacity bound for conformal maps with controlled radial stretch

Let \(c\) denote logarithmic capacity. For the equilibrium probability
\(\omega\) of a nondegenerate continuum \(K\) put
\[
 M(z)=z\int\frac{d\omega(w)}{z-w}.
\]

**Angular estimate.** If \(0\in K\) and \(4c(K)<1\), then
\[
 \frac1{2\pi}\int_0^{2\pi}|2\operatorname{Re} M(e^{i\theta})^2-1|\,d\theta
 \le \frac{14}5 .
 \tag{1}
\]
The real part is taken after squaring. By the diameter bound the
whole continuum lies strictly inside the unit circle.

**Radial distortion.** Suppose \(H\) is univalent on the unit disk,
\(H(0)=0\), and
\[
 e^{-\delta}\le |H(z)/z|\le e^\delta
 \qquad (|z|<1).
\]
For every continuum \(K\) in the disk containing 0 with \(4c(K)\le1\),
\[
 c(H(K))\ge c(K)\exp(-14\delta/5).
 \tag{2}
\]
The same holds when \(K\) is in the closed disk and \(H\) extends
univalently to a neighborhood of \(K\).

We prove (1) by estimating the negative part of \(2\operatorname{Re} M^2-1\).
The main issue is the possible concentration as a continuum approaches
a diameter segment of length 1. A slit comparison cancels the
logarithmically divergent part of a quadratic mean.

## 1. A fixed-image estimate for schlicht functions

Let \(f\) be univalent in the unit disk with \(f(0)=0\), \(f'(0)=1\).
If \(0<|\zeta|<1\) and \(|f(\zeta)|=1/4\), put
\[
 m=\frac{f(\zeta)}{\zeta f'(\zeta)},\qquad g=-\log|\zeta|.
\]
We prove
\[
 |\arg m|<0.8397,\qquad |m|\sinh g\ge 2/e.
 \tag{3}
\]

Use the classical radial Loewner representation, for instance
[Schleißinger, Theorem 2.3.3](https://d-nb.info/1102824917/34#page=17).
There is a flow
\[
 \dot w=-w p(w,t),\qquad w(0)=\zeta,\qquad
 p(w,t)=\int\frac{1+\xi w}{1-\xi w}\,d\sigma_t(\xi),\qquad
 f(\zeta)=\lim_{t\to\infty}e^t w(t)
\]
with probability measures on the unit circle. The integral is the
Herglotz representation for the normalized positive-real-part function
\(p\), and the convergence is locally uniform.

Write \(\rho=|w|\), \(\xi w=\rho e^{i\varphi}\) and
\[
 e^{i\psi}=\frac{e^{i\varphi}-\rho}{1-\rho e^{i\varphi}} .
\]
Use \(\rho\) as a decreasing variable from \(r=|\zeta|\) to zero.
At each \(\rho\), denote expectation with respect to
\[
 \frac{1-\rho^2}{|1-\xi w|^2\operatorname{Re}p(w,t)}\,d\sigma_t(\xi)
\]
by \(\mathbb E\). This is a probability and
\(\dot\rho=-\rho\operatorname{Re}p\), so the substitution is valid
on finite intervals by the bounds on the Poisson kernel.
The logarithmic derivatives of \(w/(\zeta\partial_\zeta w)\) and
\(|e^t w|\) with respect to time are \(w p_w\) and
\(1-\operatorname{Re}p\), respectively. Consequently
\[
 \log m=\int_0^r \mathbb E e^{i\psi}\,\frac{2\,d\rho}{1-\rho^2},
 \qquad
 \log\frac{|f(\zeta)|}{r}
 =\int_0^r(\rho-\mathbb E\cos\varphi)\,\frac{2\,d\rho}{1-\rho^2}.
\]
The logarithm in the first identity is continued from time zero.
Put
\[
 y=\log\frac{1+\rho}{1-\rho},\qquad
 Y=\log\frac{1+r}{1-r},\qquad x=e^{-2Y},\qquad
 R=e^{-2y}/x,\qquad v=|\tan(\psi/2)|.
\]
Here \(v=e^y|\tan(\varphi/2)|\), allowing infinity by continuity.
Subtracting the value for \(\cos\varphi=1\) in the second identity,
we obtain
\[
 \int_1^{1/x}\mathbb E\frac{v^2}{1+xRv^2}\,dR
 =\frac1x\log\frac{|f(\zeta)|(1+r)^2}{r}
 \le\frac{-\log(1-x)}x .
 \tag{4}
\]
Also
\[
 Y-\log|m|=\int_1^{1/x}\mathbb E\frac{v^2}{R(1+v^2)}\,dR
 \le\frac{-\log(1-x)}x .
\]
Since \(e^Y\sinh g=2/(1-x)\) and
\(-(1-x)\log(1-x)\le x\), this proves the modulus bound of (3).

For the argument, \(|\arg m|\le Y\) suffices if \(x\ge1/4\).
Otherwise set \(\lambda=3\sqrt3/16\). The imaginary part of the
first integral and (4) give
\[
 |\arg m|\le
 J(x):=\lambda\frac{-\log(1-x)}x+
 \int_1^{1/x}\max_{v\ge0}
 \left[\frac{v}{R(1+v^2)}-\frac{\lambda v^2}{1+xRv^2}\right]dR .
\]
The maximum occurs at a unique \(v\in(0,1)\) satisfying
\[
 (1-v^2)\left(\frac{1+xRv^2}{1+v^2}\right)^2=2\lambda Rv .
\]
Indeed the left side decreases there, and beyond 1 both terms in
the maximand decrease. In particular \(v\le1/(2\lambda R)\).
Also \(v<3/4\) by substituting \(3/4\), using
\((1+xRv^2)^2/R\) nonincreasing in \(R\) and \(x\le1/4\).

In differentiating \(J\), the maximizing \(v\) contributes no
derivative by stationarity. At \(R=1/x\) the maximum equals
\((\sqrt{\lambda^2+x^2}-\lambda)/2\). Thus
\[
 J'(x)\le\frac{\lambda}{2(1-x)^2}
 +\lambda\int_1^\infty R\min\{3/4,1/(2\lambda R)\}^4\,dR
 -\frac1{2(\sqrt{\lambda^2+x^2}+\lambda)}<0.
\]
For the first term differentiate
\(-\log(1-x)/x=\int_0^1(1-xs)^{-1}ds\).
For the strict sign use \(x\le1/4\) and evaluate the integral as
\((3/4)^2/(4\lambda^2)-(3/4)^4/2\).

By the bound on \(v\) the nonnegative maxima are dominated by
\(1/(2\lambda R^2)\). In the limit \(x\downarrow0\) the optimizer
satisfies
\[
 R=R(v)=\frac{1-v^2}{2\lambda v(1+v^2)^2},
 \qquad 0<v\le1/\sqrt3 .
\]
Integration by parts gives \(\int_1^\infty v(R)^2dR=1\), since
\(\int_0^{1/\sqrt3}2v R(v)dv=4/3\).
Therefore
\[
 J(0+)=\int_0^{1/\sqrt3}
 \frac{v}{1+v^2}\frac{-R'(v)}{R(v)}\,dv
 =\operatorname{artanh}(1/\sqrt3)+\frac\pi3-\frac{\sqrt3}2
 <0.8397.
\]
For example use \(\pi<355/113\), \(\sqrt3>1.73205\), and
the positive series for \(\operatorname{artanh}\) through degree
19 with geometric tail. This completes (3).


### Simultaneous bound on modulus and argument

We need a joint consequence, with \(\alpha=3/25\),
\[
 \frac12-\operatorname{Re}m^2\le\alpha |m|^2.
 \tag{4a}
\]
Here is a short finite verification of this refinement. Put
\(B=|\arg m|\), \(D=Y-\log|m|\), \(u=v^2/(1+v^2)\), and change to
\(q=xR\). Thus
\[
 B\le\int_x^1\mathbb E\sqrt{u(1-u)}\,\frac{dq}q,\quad
 D=\int_x^1\mathbb E u\,\frac{dq}q,\quad
 \int_x^1\mathbb E\frac{q u}{1-u+q u}\,\frac{dq}q\le-\log(1-x).
\]
Since \(1/4=|f(\zeta)|\le r/(1-r)^2\) by the growth theorem (also
by using \(\cos\varphi\ge-1\) in the integral), we have
\(r\ge3-2\sqrt2\) and \(x\le1/2\).
For \(x\le1/1024\), (4) gives \(D<1.001\), so
\(x e^{2D}/2<0.004<\alpha+\cos(2B)\) by (3).
For the remaining rectangle
\(1/1024\le x\le1/2\), \(0\le B\le861/1024\),
(4a) is equivalent to
\[
 D+\ell(B)+\tfrac12\log(x/2)\le0,\qquad
 \ell(B)=-\tfrac12\log(\alpha+\cos(2B)).
\]
The function \(\ell\) is increasing and convex, since
\(\ell''=2(1+\alpha\cos(2B))/(\alpha+\cos(2B))^2\).
On a cell take an upper chord \(j+k B\), \(k\ge0\).
For any \(p\ge0\), the left side is bounded above by
\[
 j-p\log(1-x)+\tfrac12\log(x/2)+
   \int_x^1 L(q)\,\frac{dq}q,\qquad
 L(q)=\max_{0\le u\le1}
 \left[u+k\sqrt{u(1-u)}-\frac{p q u}{1-u+q u}\right].
\]
This expression is convex as a function of \(\log x\), since
\(L\) is nonincreasing, so it suffices to check the endpoints in
\(x\) using the same \(p\). Also \(L\) is nonnegative and convex in
\(q\), by taking a maximum of convex functions. Hence \(L(q)/q\)
is convex and the trapezoid rule gives an upper bound.

At each node choose any \(u_0\in[0,1]\). Replace the last term in
brackets by its tangent upper bound as a function of \(u\).
For \(A=pq/(1-(1-q)u_0)^2\), maximizing the resulting expression
gives the elementary upper bound
\[
 L(q)\le A(1-q)u_0^2+
      \tfrac12\left(1-A+\sqrt{(1-A)^2+k^2}\right).
\]

Run `python3 -IB support_check.py` to verify this dual bound using
Python 3.9 or newer. The [verifier](support_check.py) contains 79
closed rectangles. Each row gives two endpoints of \(x\), two of
\(B\), and the nonnegative parameter \(p\), all in units of
\(2^{-36}\). The final integer controls the trapezoid subdivision.
The verifier checks the rectangular cover by sweeping the strips
between successive \(x\)-coordinates. It checks both \(x\)-endpoints
of every box with slack greater than \(10^{-8}\).
It also confirms rejection after deleting the first rectangle and
after setting its dual parameter to zero.

All bounds are rational. For \(\ell\), the cosine series through
degrees 24 and 26 gives upper and lower bounds. On reducing a
logarithm to an argument \(1\le t\le2\) by powers of two, sum
\(2\sum y^j/j\) for odd \(j\) through 49, where
\(y=(t-1)/(t+1)\). The tail lies between zero and
\(2/(51\cdot3^{51}(1-1/9))\). This includes the calculation of
\(\log2\). Take the upper chord value at the left endpoint and
round up the slope using both endpoint errors. Other than the
dyadic coordinates, computed bounds are rounded outward in units
of \(2^{-64}\). Floating point is used only for suggesting
\(u_0\). The verifier checks that the chosen dyadic value lies in
\([0,1]\). For the tangent upper bound the quantity \(A\) is an
exact fraction and the radical is rounded up by integer square
root. The trapezoid sum adds upper bounds on the ordinates with
exact nonnegative weights.

## 2. Comparison with a slit

For (1), first rescale to \(4c(K)=1\), with \(K\) still containing 0.
We estimate the mean on the unit circle when \(R=\max_{w\in K}|w|<1\).
A rotation puts \(R\) in \(K\). Write \(\epsilon=-\log R\).
Let \(\Phi\) map the exterior unit disk conformally onto the unbounded
complementary domain, with \(\Phi(w)=w/4+O(1)\), and let
\(\phi=\Phi^{-1}\). Then for \(|z|=1\) and \(w=\phi(z)\),
\[
 g=\log|w|=\log4+\int\log|z-\xi|\,d\omega(\xi),
 \quad M(z)=\frac{z\phi'(z)}{\phi(z)}=\frac{z}{w\Phi'(w)}.
\]
Apply (3) and (4a) to the normalized schlicht function
\(f(\zeta)=1/(4\Phi(1/\zeta))\) at \(\zeta=1/w\). Its value
has modulus \(1/4\), and \(m=M(z)\). In particular, with
\(\alpha=0.12\),
\[
 N(z):=(1/2-\operatorname{Re} M(z)^2)_+\le\alpha |M(z)|^2,
 \qquad |M(z)|\sinh g\ge2/e .
 \tag{5}
\]


There is an analytic function
\[
 h(w)=\exp\chi(w),\qquad
 \chi(w)=\operatorname{arcosh}(2\Phi(w)/R-1)
 =\log w+\epsilon+\sum_{j\ge1}a_j w^{-j}.
\]
Here \(\chi\) is defined modulo \(2\pi i\). The square root in
\(h=2\Phi/R-1+\sqrt{(2\Phi/R-1)^2-1}\) exists since the radicand
has a double pole at infinity and no zeros in the exterior, both
0 and \(R\) being in \(K\). Take the branch giving the stated
asymptotic. The map \(h\) is univalent and its image is disjoint
from the image of \(1/h\) by univalence of \(\Phi\) and omission
of 0 and \(R\) by \(\Phi\).

Compare the two boundary curves obtained from \(|w|=b>1\)
under \(h\) and \(1/h\). The second lies inside the first, since
the two closed image domains are disjoint and the map
\(1/h\) takes infinity to zero. The integral of \(|z|^{-2}dA(z)\)
over the intervening annulus equals the boundary integral of
\(\log|z|\,d\arg z\). With \(w=b e^{i\theta}\), the two contributions
are equal, yielding
\[
 0\le 2\int_0^{2\pi}\operatorname{Re}\chi\,
 \partial_\theta\operatorname{Im}\chi\,d\theta
 =4\pi\left(\log b+\epsilon-\tfrac12\sum j|a_j|^2 b^{-2j}\right).
\]
Hence \(\sum j|a_j|^2\le2\epsilon\). Cauchy–Schwarz and differentiation
of \(\chi\) give
\[
 |w\chi'(w)-1|\le u:=\frac{\sqrt{\epsilon/2}}{\sinh g},\qquad
 M(z)w\chi'(w)=M_0(z):=(1-R/z)^{-1/2},
 \tag{6}
\]
where the square root is positive at infinity.

We use (6) only for \(0<\epsilon\le0.01\). In this range
\[
 u\le0.74,\qquad
 u(1-u)\le\frac{e}{2\sqrt2}\sqrt\epsilon\,|M_0(z)|.
 \tag{7}
\]
For the first inequality set \(d=1-R\) and
\(S=1-\operatorname{Re}(\bar z\xi)\) for \(\xi\) distributed as
\(\omega\). Then \(|z-\xi|\ge S\ge d\).
On \([d,\infty)\) a concave increasing minorant of \(\log S\) is
given by the chord from \(d\) to \(3d\), followed by \(\log S\).
Extend the straight line down to zero. By
[Baernstein, Laugesen and Pritsker, Theorem 2](https://publish.illinois.edu/rlaugesen/files/2023/07/BaernsteinLaugesenPritsker4.pdf#page=2),
the projection of the equilibrium probability is dominated in convex
order by the arcsine law of radius \(1/2\) at its mean. The mean of
\(S\) is at least \(1/2\), since the continuum contains 0 and lies
in the disk of radius \(1/2\) about its equilibrium centroid, also
a consequence of that theorem. Thus the expectation of the minorant
is at least its arcsine average on \([0,1]\).

The arcsine mean of \(\log S\) there is \(-\log4\), and the
chord correction is
\[
 g\ge\int_0^{3d}\frac{\log(d/t)+(t/d-1)\log(3)/2}
                         {\pi\sqrt{t(1-t)}}\,dt .
\]
The numerator is nonnegative on \((0,d)\), but nonpositive on
\((d,3d)\). In replacing \((1-t)^{-1/2}\) by 1, subtract an
error of at most
\[
 \big((1-3d)^{-1/2}-1\big)\,\frac{2\sqrt{3d}\log3}{\pi}.
\]
The remaining integral equals
\(4\sqrt{3d}(1-\log(3)/2)/\pi\).
Using \(d\ge0.995\epsilon\) and \(d\le0.01\) gives
\(g\ge0.97\sqrt\epsilon\), proving the first part of (7).
The second follows from (5) and (6).

Since \(\operatorname{Re} M_0^2\ge1/2\), we have
\[
 N\le |M^2-M_0^2|\le(2u+u^2)|M|^2.
\]
Therefore by (5)–(7)
\[
 \begin{aligned}
 N&\le\alpha (|M|^2-|M_0|^2)
 +\left(\alpha-\frac{(\alpha-2u-u^2)_+}{(1+u)^2}\right)|M_0|^2\\
 &\le\alpha (|M|^2-|M_0|^2)
 +\min(\alpha,2.32\sqrt\epsilon\,|M_0|)\,|M_0|^2.
 \end{aligned}
 \tag{8}
\]
Indeed the parenthesis is bounded above by
\(2.4u(1-u)\). For \(u\le0.06\) use
\((1+\alpha)(2+u)\le2.4(1-u)(1+u)^2\).
For \(0.06\le u\le0.74\), check the endpoints of
the concave quadratic against \(\alpha\). Finally \(2.4e/(2\sqrt2)<2.32\).

## 3. Integrating the cancellation

Use \(\langle\cdot\rangle\) for the mean on the unit circle.
Set \(m_j=\int z^j\,d\omega(z)\) and \(b_j=4^{-j}\binom{2j}j\).
We use the anchored continuum moment estimate
\[
 |m_j|\le b_j\le(\pi j)^{-1/2},\qquad j\ge1.
\]
For the first inequality, see the
[two-interval comparison, Section 1](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/)
by OpenAI Codex, Astra25 codex2-1, curated with
[Cinna Davis](https://itsdavis.com/). The bound there follows from
[Ponnusamy, Sharma and Wirths, Theorem 1 and (2.2)](https://arxiv.org/pdf/1811.01208#page=3)
applied to \(1/(4\Phi(1/z))\). The second bound follows by
integrating \(\cos^{2j} t\le e^{-jt^2}\) from 0 to \(\pi/2\).

For \(\epsilon\ge0.01\), Parseval gives
\[
 \langle|M|^2\rangle=1+\sum_{j\ge1}|m_j|^2
 \le 1+\frac{1+\log400}{\pi}+\frac{e^{-8}}{1-e^{-0.02}}<3.25,
\]
using \(|m_j|\le R^j\) past 400. Thus \(\langle N\rangle<0.4\).

Now assume \(\epsilon\le0.01\). For \(j\ge4\) we also have
\[
 |m_j|\le R^{j/2}\int|z|^{j/2}\,d\omega(z)
       \le 2 R^{j/2}/\sqrt{\pi j}.
\]
Indeed rotate the centroid to \(a\in[0,1/2]\).
The centroid disk yields
\(|z|^2\le a^2+1/4+2a(\operatorname{Re}z-a)\).
Raise this to the power \(j/4\) and apply the projection comparison
to the positive part raised to that power. The expectation is at most
the mean of \((a^2+1/4+a\cos t)^{j/4}\). This mean is nondecreasing
in \(a\ge0\), being convex and even, as is seen by writing the
integrand as \(|a+e^{it}/2|^{j/2}\). At \(a=1/2\) it is the mean
of \(|\cos(t/2)|^{j/2}\), bounded by the same Gaussian argument.

Take \(n=\lfloor1/\epsilon\rfloor\). Parseval now gives
\[
 \begin{aligned}
 \langle |M|^2-|M_0|^2\rangle
 &=\sum_{j\ge1} (|m_j|^2-b_j^2 R^{2j})\\
 &\le\frac1\pi\left(\sum_{j=1}^n\frac{1-e^{-2j\epsilon}}j
            +4\sum_{j>n}\frac{e^{-j\epsilon}}j\right)\\
 &\le\frac1\pi\left(\int_0^1\frac{1-e^{-2t}}t\,dt
           +4\int_{0.99}^\infty\frac{e^{-t}}t\,dt\right)<0.8.
 \end{aligned}
\]
Both integrands decrease. The first integral is below 1.34 by the
exponential series through degree five. For the second use 1.02 as
an upper bound on the integrand up to 1, then \(1/t\le(3-t)/2\)
from 1 to 2 and \(1/t\le1/2\) beyond, giving less than 0.27.

To bound the second mean in (8), put \(v=2\sin(\theta/2)\)
for \(0\le\theta\le\pi\). Then
\[
 |M_0|^4=\frac{e^\epsilon}{4\sinh^2(\epsilon/2)+v^2}
      \le\frac{e^\epsilon}{\epsilon^2+v^2}.
\]
Define
\[
 F(v)=\frac1{\sqrt{\epsilon^2+v^2}}
         \min\left(1,\frac{20\sqrt\epsilon}
                              {(\epsilon^2+v^2)^{1/4}}\right).
\]
As \(2.32 e^{0.0025}<20\alpha\), the desired mean is at most
\[
 \frac{\alpha e^{0.005}}\pi\int_0^2
             \frac{F(v)}{\sqrt{1-v^2/4}}\,dv
 \le\frac{\alpha e^{0.005}}\pi\int_0^\infty F(v)\,dv.
\]
Indeed \(v^{3/2}F(v)\) is nondecreasing, so the excess from the
Jacobian is at most
\[
 2F(2)\int_0^1 x^{-2}\left(\frac1{\sqrt{1-x^2}}-1\right)dx
 =2F(2),
\]
whereas \(\int_2^\infty F(v)\,dv\ge4F(2)\).
Finally split the integral at \(400\epsilon\) and use
\(F(v)\le20\sqrt\epsilon/v^{3/2}\) above it. This gives an upper
bound of \(\operatorname{arsinh}(400)+2<8.69\) for the integral.
Thus (8) yields
\[
 \langle N\rangle\le0.8\alpha+8.69\alpha e^{0.005}/\pi<0.44 .
\]
Since \(\langle\operatorname{Re} M^2\rangle=1\), we have
\(\langle|2\operatorname{Re} M^2-1|\rangle=1+4\langle N\rangle<2.8\).
The same upper bound holds at larger radii, by the Poisson formula.
If \(R=1\), equality in the diameter bound forces the unit segment
after rotation. Indeed \(1/(4\Phi(1/\zeta))\) omits \(1/4\), so is
a rotation of the Koebe function by the equality case of the quarter
theorem. Thus \(M^2=z/(z-1)\) and \(2\operatorname{Re} M^2-1\ge0\)
on larger circles. Scaling back proves (1).

## 4. From the angular bound to conformal distortion

Write \(H(z)=z\exp h(z)\), so \(|\operatorname{Re} h|\le\delta\).
The case \(\delta=0\) is immediate. For \(0\le t\le1\) put
\[
 H_t(z)=z\exp(t h(z)),\quad r_t=e^{-2\delta t/\pi},\quad
 \rho_t=r_t e^{-\delta t}.
\]
The strip bound gives \(|h'(z)|\le4\delta/(\pi(1-|z|^2))\).
Indeed at zero use the first Fourier coefficient of the real part
and the mean of \(|\cos\theta|\), then precompose with a disk
automorphism. Hence \(\operatorname{Re}(zH_t'(z)/H_t(z))>0\)
on \(|z|<r_t\), since \(\sinh u\ge u\).
The images of circles there have strictly increasing argument and
wind once about zero. Thus \(H_t\) is univalent there, and its image
contains \(|w|<\rho_t\) by the lower bound on modulus.

If \(K\) contains a point of modulus at least \(r_1\), the diameter
bound already gives \(4c(H(K))\ge\rho_1\), sufficient for (2).
Thus suppose \(K\subset\{|z|<r_1\}\). Write \(K_t=H_t(K)\).
Whenever \(4c(K_t)<\rho_t\), choose a circle of radius \(a\)
strictly between these two values. The velocity at \(w\in K_t\) is
\[
 V(w)=w p(w),\qquad p=h\circ H_t^{-1},
\]
where \(p\) is analytic in the disk of radius \(\rho_t\) and
\(|\operatorname{Re}p|\le\delta\). Write \(M_t\) for the function
of \(K_t\) as in (1). With \(\omega_t\) its equilibrium probability
and means on \(|w|=a\),
\[
 \begin{aligned}
 \frac{d}{dt}\log c(K_t)
 &=\operatorname{Re}\iint
  \frac{V(z)-V(w)}{z-w}\,d\omega_t(z)d\omega_t(w)\\
 &=\operatorname{Re}\langle M_t^2 p\rangle
  =\langle(2\operatorname{Re} M_t^2-1)\operatorname{Re}p\rangle
 \ge-14\delta/5.
 \end{aligned}
\]
For the first identity differentiate the energy maximum. More
explicitly, pull the probabilities back to \(K\). The change in
the logarithmic kernel is differentiable uniformly off the diagonal
because the divided differences extend continuously and never vanish.
The maximizing probabilities vary weakly continuously by compactness,
upper semicontinuity of energy and uniqueness, so testing both
maximizers gives the derivative. This also gives continuity of the
capacity for all \(t\). For the second identity expand the power
series of \(p\) and the Laurent series of \(M_t\) on the chosen
circle. The continuum lies strictly inside by the diameter bound,
and the constant term is exactly the integrated divided difference.
For the third identity \(\langle M_t^2\bar p\rangle=\overline{p(0)}\).
The final inequality is (1) after scaling.

If \(4c(K_1)\ge\rho_1\), we are done. Otherwise integrate the
derivative bound from the last equality \(4c(K_t)=\rho_t\), or from
zero if there is no such equality. Since \(1+2/\pi<14/5\), this
proves (2).
