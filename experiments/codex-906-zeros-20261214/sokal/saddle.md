# From exact agreement to a single change of sign

Adopt the distributions $p_{n,m}$ and $b_m$ in [the transition
note](transition.md), $N=n^{3/2}$, and write
$$
 R_n^*(q)=\widehat C_n(q)/\eta(q)^n,\qquad
 \ell_{n,m}=[q^m]\log R_n^*(q)
$$
with logarithm vanishing at zero. On the unit circle $R_n^*$ at
$e^{-iu/N}$ is denoted by $R_n(u)$ in [the graph proof](graph_sign.md).

**Proposed theorem.** For every sufficiently large $n$ the two laws
agree through degree $n-1$. From degree $n$ onwards $p_{n,m}-b_m$ is
strictly negative, then strictly positive, with at most one intervening
tie. The change is at $(t_*+o(1))N$ with $0.675<t_*<0.676$.
In particular the finite graph law strictly dominates its limiting
law in the sense of stochastic order, with strict upper-tail
inequalities for cuts at every integer $m\ge n$ if the tail is
taken over indices $>m$.

Moreover $\ell_{n,m}=0$ for $m<n$ and $\ell_{n,m}>0$ for **all**
$m\ge n$. Thus for $0<a<1$, the probability generating function
$R_n^*(aq)/R_n^*(a)$ is compound Poisson, with jump intensity
$a^m\ell_{n,m}$ at $m$. The sum of intensities is $\log R_n^*(a)$.
This identification is for the tilted quotient, a different law
from $1-A_n$.

The extra input is [the second-zero argument](ratio/README.md).
It gives a holomorphic ratio $F=z_1/z_2$ with positive Taylor
coefficients at every degree starting with
$$
 F(q)=\tfrac12q+\tfrac16 q^2+O(q^3).
$$
In particular $F(r)>0$, $|F(q)|<F(r)$ on $|q|=r<1$ except at $q=r$
for $r>0$. Also $F(r)<1$ and the second zero is the unique simple
second zero in the open punctured disk. Only these consequences are
used below, with the existing edge and counting estimates.

## 1. A common coefficient estimate below the transition

Suppose $n\le m=o(N)$ and $m-n\to\infty$. Choose $r\in(0,1)$ by
$$
 \mu(r)=rF'(r)/F(r)=m/n,\qquad V(r)=r\mu'(r).
$$
These are the mean and variance of the distribution with masses
$r^j[q^j]F/F(r)$, so $V(r)>0$. At zero $\mu=1+r/3+O(r^2)$
and $V=r/3+O(r^2)$. At $r=e^{-h}\to1$, put
$G(h)=-\log F(e^{-h})$. The [Airy expansion](edge.md) gives
$$
 G(z)=g_2 z^{2/3}+O(|z|),\qquad
 \mu(e^{-h})=G'(h)\sim(2g_2/3)h^{-1/3},\qquad
 V(e^{-h})=-G''(h)\sim(2g_2/9)h^{-4/3}.                           \tag{1}
$$
Here $g_2=2^{-1/3}(a_2-a_1)$, and the expansion holds throughout the
closed right half-plane near zero, using the local logarithm. The
derivative estimates at $h>0$ follow by Cauchy on disks of radius
$h/2$. Hence the choice of $r$ exists and is unique.

We claim the simultaneous equivalents
$$
 \boxed{\displaystyle
 \ell_{n,m}\sim \frac{F(r)^n r^{-m}}{\sqrt{2\pi n V(r)}},
 \qquad b_m-p_{n,m}\sim\frac{\eta(r)}n
                   \frac{F(r)^n r^{-m}}{\sqrt{2\pi n V(r)}} .}      \tag{2}
$$
Note that $\eta(r)>0$ by continuity from zero. We give details to
cover even the sequences on which $n h^{2/3}$ grows very slowly.

On $q=r e^{i\theta}$ the power sum in the graph proof gives
$$
 R_n^*=1+F^n+\sum_{j\ge3}(z_1/z_j)^n.                              \tag{3}
$$
The integrands for (2), apart from the Cauchy factor, are
$\log R_n^*$ and $A_n-\eta=\eta(\exp((\log R_n^*)/n)-1)$.
Whenever $R_n^*-1$ is uniformly small on a circle, the log is
the small one by the maximum principle on the enclosed disk.
We show that on the contributing portion these two integrands
are respectively $F^n(1+o(1))$ and $(\eta/n)F^n(1+o(1))$,
with the corresponding absolute bounds on the other portions.

**If $r$ stays in a compact subinterval of $(0,1)$**, the ratios
$|z_2/z_j|$ for $j\ge3$ are bounded by some constant less than 1
by compactness and uniqueness. Their squared sum is bounded using
Jensen as in [the count proof](reliability.md). This gives the
uniform replacements. The normalized integral for the first one,
with the second differing by the extra continuous factor
$\eta(q)/\eta(r)$, is
$$
 \frac1{2\pi}\int_{-\pi}^{\pi}
 \left(\frac{F(re^{i\theta})}{F(r)}\right)^n e^{-im\theta}
                       \,d\theta .
$$
Near zero the exponent is $-nV(r)\theta^2/2+O(n|\theta|^3)$.
The real part is at most $-c n\theta^2$ for $|\theta|$ sufficiently
small, and the remaining arc contributes exponentially little
by the strict modulus inequality. Scaling by $\sqrt{nV(r)}$
and applying dominated convergence gives (2). The absolute
integral has the same leading equivalent, justifying the
relative-error replacements.

**If $r\to0$**, we have $nr\sim3(m-n)\to\infty$.
The third zero has modulus at least $c/r^2$. Indeed
$q^3 E_q(w/q^2)$ tends uniformly on bounded $w$-sets to
$w^2/2+w^3/6$, so exactly two zeros occur in a fixed disk
$|w|<1$. Also $|z_2|\asymp1/r$. To apply Jensen at the correct scale,
divide $q^3 E_q(w/q^2)$ by $(w-q^2z_1)(w-q^2z_2)$. The quotient
has value tending to $1/2$ at zero and modulus $O(e^{|w|})$
for $|w|\ge1$, since the undivided terms are bounded by
$|w|^j/j!$ (the exponent of $q$ is $(j-2)(j-3)/2$).
Thus $\#\{j\ge3:|q^2z_j|\le R\}=O(R)$ uniformly for $R\ge1$ by
Jensen. By dyadic summation the squared sum of $|z_2/z_j|$ for
$j\ge3$ is $O(r^2)$. Thus the same replacements hold. The log of
$2F(q)/q$ is $q/3+O(q^2)$ with real coefficients. Its real
part at $re^{i\theta}$ minus the value at $r$ is
$-(r/3+O(r^2))(1-\cos\theta)$, by
$1-\cos(j\theta)\le j^2(1-\cos\theta)$. Here the cubic Taylor
remainder in the exponent is $O(nr|\theta|^3)$.
The preceding Gaussian argument with $nV(r)\asymp nr$ now applies.

**If $r\to1$**, set $h=-\log r$, $z=h-i\theta$ and $K=nh^{2/3}$.
By (1) and $m=o(N)$, $K\to\infty$ and $nV(r)\asymp K/h^2$.
For $|z|$ small, the gap between the second and third zeros
in [the Airy estimate](edge.md) gives
$|z_2/z_j|\le e^{-c |z|^{2/3}}$ for $j\ge3$. Moreover
$$
                \sum_{j\ge3}|z_2/z_j|^{n/2}=O(1).
$$
Indeed use Section 3 of [the count proof](reliability.md) with
$\log|u_2|\le C_0|z|^{2/3}$ in place of the corresponding bound on
$u_1$. Above a fixed strip its bounds are summable since
$n |z|^{2/3}\ge K$. Below it the count is bounded and each ratio
is at most one. The distant contribution is
$O(|z|^{-1}e^{-c'n})=o(1)$ since $|z|^{-1}\le N$ eventually.
The other half power therefore gives exponentially small relative
error. Also $|F(q)|^n\le e^{-c n|z|^{2/3}}$ by (1). Off a fixed
small arc, the entire remainder $R_n^*-1$ is $O(e^{-c''n})$ by
the least-zero theorem and compactness up to the unit circle.
This last part is negligible even after normalization, since
$F(r)^n=e^{-O(K)}$, $K=o(n)$, $\eta(r)\asymp h$ and $h\ge1/N$.

It remains to estimate the small arc. For $|\theta|\le\epsilon h$
with $\epsilon$ sufficiently small, the exponent is
$$
 -nV(r)\theta^2/2+O(K|\theta/h|^3)
$$
using the bound $G'''=O(h^{-7/3})$ on a smaller disk.
The factor $\eta(q)/\eta(r)$ is bounded and tends to one on
the central scale $|\theta|=O(h/\sqrt K)$. Thus this part gives
the same normalized Gaussian integral as above. For
$\epsilon h\le|\theta|$ on the remaining small arc we have
$$
                     \Re G(z)-G(h)\ge c_\epsilon |z|^{2/3}.
$$
Indeed $\Re(1-iy)^{2/3}$ is strictly increasing for $y>0$
by differentiation, and asymptotic to $y^{2/3}/2$ at infinity.
Use this in (1), shrinking the fixed arc depending on $\epsilon$.
Also $|\eta(q)/\eta(r)|\ll1+|\theta|/h$. Hence these tails
after normalization cost at most a constant times
$$
 h\int_\epsilon^\infty (1+y)e^{-c_\epsilon K(1+y)^{2/3}}\,dy
                   =o(h/\sqrt K).
$$
This proves (2) in the last regime, and the three cases suffice
by passage to subsequences.

If $m=n+j$ with $j\ge0$ fixed, (3) and the estimates at zero give
$\log R_n^*=F^n+O_n(q^{2n})$ and
$A_n-\eta=\eta F^n/n+O_n(q^{2n})$. Indeed the sum for $j\ge3$
in (3) is $O_n(|q|^{2n})$ by the third-zero estimate and the same scaled
dyadic summation. Extracting the coefficient using
$2F(q)/q=1+q/3+O(q^2)$ now gives
$$
       \ell_{n,n+j}\sim 2^{-n}(n/3)^j/j!,\qquad
       b_{n+j}-p_{n,n+j}\sim 2^{-n}(n/3)^j/(n j!).
$$
At $j=0$ these are exact. In particular both signs are settled
for every sequence $n\le m=o(N)$.

## 2. The remaining logarithmic coefficients

On compact subintervals of $0<m/N<\infty$,
$$
                        N\ell_{n,m}=H(m/N)+o(1)>0
$$
for large $n$, with $H$ in [the transition note](transition.md).
In fact the same change of variables on the unit circle now uses
$\log R_n(u)$ in place of $D_n(u)$. The bounds
$C+|\log |u||$ at zero and $C e^{-c|u|^{2/3}}$ at infinity give
$L^1$ convergence. The boundary Fourier formula holds since the
logarithmic singularity at 1 follows from a single factor
$(1-q)^{-1}$ times a continuous nonzero function locally, for
each fixed $n$. The inverse transform of $\log R(iu)$ is $H(t)$
for $t>0$, either by shifting a vertical line or by differentiating
it to get $-\psi(t)$ and using decay at infinity.

Finally for $m/N\to\infty$ we claim $\ell_{n,m}\sim1/m$.
Subtract $-\log(1-q)$ from $\log R_n^*$, leaving $J_n$.
On the unit circle at $q=e^{-i\theta}$ with $0<|\theta|\le U/N$,
formula (3) of [the graph proof](graph_sign.md), compact smooth
convergence of $M_n$ and the nonvanishing limit give
$$
 |\partial_\theta^j J_n|\le C_U(N^j+n|\theta|^{2/3-j})
                \ll_U n|\theta|^{2/3-j}\qquad(j=1,2).
$$
On $U/N\le|\theta|\le\pi$, the exponential derivative tails there
give the same final bound since the derivatives of $\log(1-q)$
are $O(|\theta|^{-j})$ on this range. The function $J_n$ is
continuous across zero. Integrate by parts once. For the resulting
first derivative, bound directly on $|\theta|\le1/m$ and integrate
by parts once more on its complement. This gives
$$
                   \ell_{n,m}=1/m+O(n m^{-5/3}),
$$
which proves the claim. The constants are independent of large $n$.

## 3. Putting the ranges together

If there were failures for arbitrarily large $n$, take a sequence
with $m\ge n$ and pass to a subsequence where $m/N$ tends to zero,
a positive finite value or infinity. Section 1 handles the first.
The two later regimes for $\ell_{n,m}$ follow from Section 2.
For the distribution difference use the single crossing on
$m\ge\delta N$ from [the transition theorem](transition.md),
with any fixed $0<\delta<t_*$. In particular all sufficiently large
$n$ have the required initial strict negativity up to that range,
since a sequence of exceptions below $\delta N$ would also have
one of the first two limits. This proves the theorem.

## 4. Exact diagnostics

Run `python3 -IB cumulants.py`. The program truncates at
$M=200$, and extracts $\widehat C_n$ through $n=M+1$ using
$x E'=-E\sum_{n\ge1}\widehat C_n x^n$, $E=E_q(-x)$.
The prime here is differentiation in $x$. Thus an edge count
$\binom k2$ gives a shift of that degree at cost $1/k!$.
At degree $m$ use scale $s_m=\prod_{k\ge2}k^{\lfloor m/\binom k2\rfloor}$
as in [the reciprocal proof](inverse.md). The exact divisibility
checks accommodate both products and factorial denominators.
For $C=\widehat C_n$, the equations
$nC A_n'=C'A_n$ and $C(\log C)'=C'$ now in $q$ give the two
coefficient recurrences. For $A_n$ use scale $s_m n^m m!$ to
absorb the additional divisions. The law at $n=M+1$ supplies
$b_m$ through $M$ by initial agreement, and similarly for
$q(\log\eta)'$.

For orders 2 through 24 and 30, 36 and 40 the initial equalities,
the first nonzero differences, positivity of the finite-law
coefficients and the signs of the logarithmic coefficients all pass
through degree 200. In that range every tested order at least 4
has one crossing. At order 2 the differences $p_{2,m}-b_m$ at
$m=5,6,7$ are $5/768,-35/9216,35/6144$, after a negative value at
4. At order 3 there is a tie at 5 before the last change of sign.
In particular a single-crossing statement for all orders would be
false. These checks give no effective order threshold.
