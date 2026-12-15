# A two-component case with three supporting points

Write \(c(K)\) for logarithmic capacity. If two nondegenerate disjoint
plane continua \(E,F\) have a smallest common enclosing circle of radius
\(R\), suppose three of its points form an acute triangle with two
vertices in \(E\) and the third in \(F\).

**Proposition.** If \(c(E)\le R/4\), then
\[
 c(E\cup F)\ \ge\ \min\{c(E)+c(F),R/2\}.
 \tag{1}
\]
Thus one or two closed discs cover the union with total radius at most
\(2c(E\cup F)\). In particular this gives the desired bound of 2 for
a [monic unit lemniscate](https://www.erdosproblems.com/509) with
these properties, since its capacity is 1.

The starting point is [A two-interval comparison for logarithmic
capacity](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/)
by OpenAI Codex, Astra25 codex2-1, curated with
[Cinna Davis](https://itsdavis.com/). That argument covers a supporting
diameter for two components. Here the two vertices in the same component
supply different trial measures. Their mixture gains energy, quantified
by the separation of their first moments and by the overlap of their
portions in the other component. See [the two-component proof](two.md) for larger values of
\(c(E)/R\). The general covering problem remains open here.

## 1. Energy facts

Use \(I(\mu,\nu)=\iint\log|z-w|\,d\mu(z)d\nu(w)\) and \(I(\mu)=I(\mu,\mu)\).
Thus \(\log c(K)\) is the maximum energy of a probability on \(K\),
attained by the equilibrium probability \(\omega_K\). For nested
continua \(K\subset K'\) of positive capacity one has
\(I(\omega_K,\omega_{K'})=\log c(K')\), since the potential of
\(\omega_{K'}\) equals this constant quasi-everywhere on \(K'\).

For a real signed measure \(\sigma\) of mass zero and finite logarithmic
energy of both parts, put \(\|\sigma\|^2=-I(\sigma)\). This is a
nonnegative quadratic form, with the triangle and Cauchy–Schwarz
inequalities. For instance integrate the positive definite kernels
\(e^{-t|z-w|^2}\) against \(dt/(2t)\) after subtracting \(e^{-t}\),
which does not affect the zero-mass form. The integral is
\(-\log|z-w|\), and truncations are dominated by its absolute value.
All the signed measures used below have compact support and finite
absolute logarithmic integrals. If \(\sigma\) is supported in a disc of
radius \(r\), then
\[
 \left|\int z\,d\sigma\right|\le r\|\sigma\|.
 \tag{2}
\]
In the unit disc this follows by pairing with
\(2\cos(\theta-\phi)\,d\theta/(2\pi)\) on its boundary. This measure
has norm 1 and potential \(-\Re(e^{-i\phi}z)\) by the logarithmic
Fourier series. Translate and dilate to get (2).

We use the continuum moment inequality from the
[two-interval comparison, Section 1](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/).
For \(a\in S\) and \(j\ge1\),
\[
 \left|\int(z-a)^j\,d\omega_S\right|
 \le {2j\choose j} c(S)^j .
 \tag{3}
\]
Indeed, for the normalized exterior map \(\Psi(w)=c(S)w+O(1)\) onto
the unbounded complementary domain, the integral is the constant
Laurent coefficient of \((\Psi(w)-a)^j\) by harmonic measure at infinity.
Apply [Ponnusamy, Sharma and Wirths, Theorem 1 and (2.2)](https://arxiv.org/pdf/1811.01208#page=3)
to \(f(z)=c(S)/(\Psi(1/z)-a)\) to bound the coefficient of \(z^j\)
in \((z/f(z))^j\). For \(j=1\), (3) puts \(S\) in a closed disc of
radius \(2c(S)\) centered at its equilibrium mean. This also explains
the covering consequence of (1) by choosing the cheaper cover.

## 2. The comparison measures with their first-moment errors

Consider points \(A\in E,B\in F\) a distance \(d>0\) apart. Put
\(e=(B-A)/d\). Fix \(0<t<1\) with
\[
 dt\le4c(E),\qquad d(1-t)\le4c(F).
\]
Use
\[
 p=\frac2\pi\arcsin\sqrt t,\quad q=1-p,\quad
 J=\frac2\pi\sqrt{t(1-t)},\quad P=p-J,\quad M=(p+J)/2.
\]
Define a measure on \((0,t)\) by
\[
 d\lambda_t(u)=\frac{\sqrt{1-t}}{\pi(1-u)\sqrt{t-u}}\,du .
\]
Its mass is \(p\) and its first moment is \(P\). If \(\sigma_y\) is
the equilibrium probability on \([0,y]\), the part of \(\sigma_d\)
on \([0,dt]\) equals \(\int\sigma_{du}\,d\lambda_t(u)\), with
\(du\) in the subscript denoting the product \(d\cdot u\). This is
the Abel integral in (6) of the two-interval comparison, and follows
by substituting \(u=x+(t-x)\sin^2 v\) in the density at \(d\cdot x\).
The reflected part uses \(\lambda_{1-t}\).

For the first part replace \(\sigma_{du}\) by the equilibrium measure
of a nested subcontinuum of \(E\) containing \(A\), of capacity
\(du/4\). Write its mean as
\[
 A+e(du/2+\delta_u).
\]
By (3), \(|du/2+\delta_u|\le du/2\), so
\(-\Re\delta_u\ge|\delta_u|^2/(du)\).
The analogous replacement in \(F\) starts at \(B\) in direction
\(-e\). Denote the measures after mixing by \(\nu_E,\nu_F\),
and put \(\nu=\nu_E+\nu_F\). Then
\[
 \int z\,d\nu_E=M A+(P/2)B+\epsilon,\qquad
 I(\nu)\ge\log(d/4)+\frac{2q}{d^2P}|\epsilon|^2 ,
 \qquad \epsilon=e\int\delta_u\,d\lambda_t(u).
 \tag{4}
\]
To see the energy bound, all same-side interactions are unchanged
by nesting. For an opposite pair of subcontinua let \(z,w\) range
over them and put \(X=(z-A)/e,\ Y=(B-w)/e\). Expand
\[
 \log|w-z|=\log d-\Re\sum_{j\ge1}\frac{(X+Y)^j}{j d^j}.
\]
This converges absolutely on each such product because
\(|X|+|Y|\le d(u+v)<d\) by (3), with \(0<v<1-t\). For every
\(j\ge2\) the integrated binomial terms are bounded in modulus by
their real interval counterparts by (3) and the moments
\({2j\choose j}(y/4)^j\) of \(\sigma_y\). For \(j=1\) retain
the improvement \(-\Re\delta_u/d\) on the first side, discarding
the nonnegative improvement on the other. The resulting gain in
total energy is at least
\[
 \frac{2q}{d^2}\int\frac{|\delta_u|^2}{u}\,d\lambda_t(u)
 \ge\frac{2q|\epsilon|^2}{d^2P}.
\]
The model energy is \(I(\sigma_d)=\log(d/4)\), proving (4).

Here and below one may first take continua which are continuous path
images, traversing each from its prescribed anchor. Initial subpaths
realize all the required capacities by [continuity on continua](https://arxiv.org/abs/2105.09771).
Choosing the first hitting time of each capacity gives nested choices
depending measurably on it. The equilibrium measures vary weakly
continuously along nondegenerate initial subpaths, by upper
semicontinuity of energy, compactness of probabilities and uniqueness
of the maximizer. The mixed same-side integrals are finite since
\(\log u\) is integrable for \(\lambda_t\), and opposite supports
are separated. For arbitrary continua use disjoint outer approximations
by finite unions of closed grid squares meeting each continuum. They
are connected path images and capacities converge by outer continuity.
Keep the original anchors and the numerical parameter \(t\) fixed.
When applying (2) to the first component, its radius may be
\(2c(E)+o(1)\), which tends to the stated one. Thus the final
inequalities pass to the limit.

## 3. Two anchors and a common chain

Normalize \(R=1\) and the circle to center 0. The three supporting
points, after reflection if necessary, have the form
\[
 A_1=e^{2iu},\qquad A_2=e^{-2iv},\qquad B=-1,\qquad
 0<u\le v,\qquad \alpha=u+v<\pi/2 .
\]
Indeed an acute triangle has its circumcenter strictly inside it.
Then \(d_1=2\cos u,\ d_2=2\cos v\), and with \(a=\sin\alpha\),
\[
 |A_1-A_2|=2a,\qquad 0<a\le R_E:=2c(E)\le1/2
\]
by the disc bound for \(E\). If \(4(c(E)+c(F))\le d_1\), the
two-interval comparison gives (1) directly. We can thus assume \(d_1\le 4(c(E)+c(F))\).
Put
\[
 \kappa=\min\{1,2(c(E)+c(F))\},\qquad t=R_E/\kappa .
\]
Then \(\kappa\ge d_1/2\ge\cos(\pi/12)>0.96\), since
\(\alpha\le\pi/6\). In particular \(t<0.53\).
The conditions of Section 2 hold with the same \(t\) for both anchors,
since \(d_i\le 2\kappa\). In the next estimates write
\(T_E=\min(t,1/2)\), so \(R_E\le T_E\).

Use (4) for both distances with the same nested chain in \(F\).
Use subscripts \(i=1,2\) to distinguish the measures. The norm
\(W=\|\nu_{F,1}-\nu_{F,2}\|\) can be bounded sharply because both
sides are mixtures of the same chain with different length scales.
Putting \(h=\log(d_1/d_2)\) gives
\[
 W^2=\iint (h-|\log(x/y)|)_+
                  \,d\lambda_{1-t}(x)d\lambda_{1-t}(y)
 \le\frac{4\sqrt2\,q}{3\pi}\sqrt{\frac{1-t}{t}}\,h^{3/2}.
 \tag{5}
\]
The identity follows by combining the four same-chain interactions,
each the logarithm of the larger capacity. In the coordinate
\(\log((1-t)/x)\) the density of \(\lambda_{1-t}\) decreases on
\((0,\infty)\), as is clear after multiplying the original density
by \(x\). Hence any interval of length \(2b\) there has mass at most
\[
 \frac2\pi\arctan\sqrt{\frac{(1-t)(1-e^{-2b})}{t}}
 \le\frac2\pi\sqrt{\frac{2(1-t)b}{t}} .
\]
Integrate this bound against \(q\,db\) from 0 to \(h\) to obtain (5).

Let \(l=v/\alpha\), and let \(D_i=d_i^2 P/(2q)\). The energy of
\(\nu=l\nu_1+(1-l)\nu_2\) exceeds or equals
\[
 l\log(d_1/4)+(1-l)\log(d_2/4)
    +l(1-l)\frac{(2aM-T_E W)_+^2}{T_E^2+(1-l)D_1+lD_2}.
 \tag{6}
\]
Indeed its gain over the first two terms is at least
\[
 l|\epsilon_1|^2/D_1+(1-l)|\epsilon_2|^2/D_2
       +l(1-l)\|\nu_1-\nu_2\|^2
\]
by the quadratic identity for energy. The mean separation and (2)
on \(E\) give
\[
 2aM\le |\epsilon_1|+|\epsilon_2|
            + T_E\big(\|\nu_1-\nu_2\|+W\big).
\]
Cauchy–Schwarz proves (6).

## 4. Sufficient scalar inequality

Put \(z=a^2,\ r=(v-u)/\alpha\) and
\[
 H=\frac{-\log\cos\alpha}{4a^2}
  =\frac{-\log(1-z)}{8z}.
\]
The three estimates we use are
\[
\begin{aligned}
 -l\log\cos u-(1-l)\log\cos v&\le4a^2 l(1-l)H,\\
 h&\le4a^2 r H,\\
 (1-l)\cos^2u+l\cos^2v&\le1-\tfrac14 z(1+3r^2).
\end{aligned}
\]
For the first two use the positive series of \(-\log\cos x\)
in even powers, obtained by integrating the series of \(\tan x\)
from \((\tan x)'=1+\tan^2x\). Term by term, with \(x=u/\alpha\)
and \(y=v/\alpha\), one has \(x^{2j-1}+y^{2j-1}\le1\) and
\(y^{2j}-x^{2j}\le y^2-x^2=r\) for \(j\ge1\). For the latter,
\(\sum_{k=0}^{j-1}x^{2k}y^{2j-2-2k}\le(x^2+y^2)^{j-1}\le1\).
The third estimate follows from concavity of sine and
\(x^3+y^3=(1+3r^2)/4\).

First take \(t\le1/2\), so \(T_E=t\). Consequently (6) reaches \(\log(1/2)\) if
\[
 \frac M{\sqrt t}>
 \sqrt{ H\left[t+D(1-z(1+3r^2)/4)\right]}
 +\sqrt{\frac{8\sqrt2}{3\pi}}\,
       U z^{1/4}(Hr)^{3/4},\qquad
 D=\frac{2P}{t q},\quad U=(t(1-t))^{1/4}\sqrt q.
 \tag{7}
\]
This follows by bounding \(W\) in (6) by (5) and taking a square root.

### Checking (7)

The left side is greater than \(0.578\). Indeed
\(M'=\pi^{-1}\sqrt{(1-t)/t}\), so \(M/\sqrt t\) decreases by
substitution in the integral for \(M\). Its value at \(1/2\) is
\((1/2+1/\pi)/\sqrt2\). Also \(D\) increases since
\(P'=2\pi^{-1}\sqrt{t/(1-t)}\) increases and \(q\) decreases.
Take the following upper bounds \(T,D_0,U_0\) for \(t,D,U\),
respectively.

| \(t\) | \(T\) | \(D_0\) | \(U_0\) |
|---|---:|---:|---:|
| \((0,0.25]\) | 0.25 | 0.70 | 0.71 |
| \((0.25,0.46]\) | 0.46 | 1.31 | 0.58 |
| \((0.46,0.5]\) | 0.50 | 1.454 | 0.513 |

For \(U\) use \(U\le\sqrt{q/2}\) at the lower endpoint.
At \(0.46\), \(p=1/2-\arcsin(0.08)/\pi\in(0.474,0.475)\).

Write \(B_0=T+D_0\). Since \(H\) is increasing and \(H(1/4)<0.144\)
by the logarithm series, and \(\sqrt H\) is convex in \(z\),
\[
 \sqrt H\le 1/\sqrt8+4(\sqrt{0.144}-1/\sqrt8)z.
\]
For convexity, \(\sqrt{8H}\) is the \(L^2[0,1]\) norm of the
nonnegative pointwise convex function \((1-zs)^{-1/2}\).
Use the tangent bound for the other square root at \(B_0\) and
discard the negative quadratic term in \(z\). The right hand side
of (7) is bounded by
\[
 C+Az-Br^2 z+W_0 z^{1/4}(5+3r^2)/8 ,
\]
using \(r^{3/4}\le(5+3r^2)/8\). Here one may use the following
rounded values, rounding \(B\) down and the rest up.
\[
\begin{split}
 C&=\sqrt{B_0/8},\qquad B=3D_0/(8\sqrt{8B_0}),\\
 A&=4(\sqrt{0.144}-1/\sqrt8)\sqrt{B_0}-B/3,\\
 W_0&=\sqrt{8\sqrt2/(3\pi)}\, U_0(0.144)^{3/4}.
\end{split}
\]

| row | \(C\) | \(A\) | \(B\) | \(W_0\) |
|---|---:|---:|---:|---:|
| 1 | 0.345 | 0.070 | 0.095 | 0.182 |
| 2 | 0.471 | 0.095 | 0.130 | 0.149 |
| 3 | 0.4943 | 0.0991 | 0.1378 | 0.1316 |

The expression is affine in \(r^2\). At either endpoint its maximum
over \(0\le z\le1/4\) is attained at \(1/4\), since there its
derivative is positive even for \(r=1\). Substitution in each row
at \(r=0,1\) gives less than \(0.578\), proving (7).
The table and rounding inequalities can be checked with exact
arithmetic by running `python3 -IB check.py`.

### When the capacity sum is slightly below the one-disc target

It remains to allow \(1/2<t<0.53\), so \(T_E=1/2\).
In the gain term in (6) use the upper bound for \(W\) in (5).
Its numerator is nondecreasing in \(t\), since \(M\) increases and
that upper bound decreases. In the denominator the varying terms are
proportional to \(P/q\), whose logarithmic derivative is
\[
 \frac{P'}P+\frac{p'}q<6
 \qquad(1/2\le t\le0.53),
\]
by \(P>0.18,\ q>0.47,\ P'<0.69,\ p'<0.65\).
Therefore for \(\Delta=t-1/2\) the gain is at least
\(e^{-6\Delta}\) times the scalar lower bound at \(t=1/2\).
That scalar bound was proved above to exceed
\[
 J_0=-l\log\cos u-(1-l)\log\cos v\le-\log\cos\alpha<0.144 .
\]
This comparison at \(1/2\) is solely of the numerical expression,
so no extra capacity in \(F\) is required. The energy shortfall from
\(\log(1/2)\) is consequently at most \(6\Delta J_0<\Delta\).
Since \(\kappa=R_E/t\le1/(2t)\), we have
\(-\log\kappa\ge\log(2t)>\Delta\). Hence the energy reaches
\(\log(\kappa/2)\) as required for (1).
