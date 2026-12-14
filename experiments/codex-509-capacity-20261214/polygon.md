# Continua anchored at the vertices of a regular polygon

Let \(m\ge3\), let \(\zeta=e^{2\pi\sqrt{-1}/m}\), \(a_i=\zeta^i\)
for \(i=0,\ldots,m-1\),
and put \(d=2\sin(\pi/m)\). Write \(c\) for logarithmic capacity.
We use \(i\) as an index in the proofs below.

**Comparison.** Suppose a compact set \(K\) contains a continuum
through each \(a_i\) of capacity at least \(D/4\), where
\[
 0<D\le d/6.
\]
Then
\[
 \boxed{\displaystyle
 c(K)^m\ \ge\ \frac{1-(1-D)^m}{4}.}                                 \tag{1}
\]
Equality holds for the \(m\) radial intervals \(a_i[1-D,1]\). No
symmetry of the given continua is assumed, nor need they be distinct.

**Application to disk covers.** If \(K\) lies in a disk of radius
\(R>0\), and at each vertex of a regular \(m\)-gon inscribed in that
circle \(K\) contains a continuum of capacity at least
\[
 \frac{R}{4}\left[1-(1-2^{2-m})^{1/m}\right],                     \tag{2}
\]
then \(R\le2c(K)\). Thus this disk suffices for the proposed covering
bound of [Erdős #509](https://www.erdosproblems.com/509).
The threshold is sharp for the conclusion about the given disk,
by taking slightly shorter radial intervals. A cheaper cover by
several disks may exist. The general covering question remains open
in this work.

Indeed normalize \(R=1\). With \(D=1-(1-2^{2-m})^{1/m}\), (1) gives
the conclusion. For \(m=3\) the size condition follows from
\(D<0.21<\sqrt3/6\). For \(m\ge4\) use
\[
 d\ge4/m,\qquad
 D\le\frac{2^{2-m}}{m(1-2^{2-m})}
 \le\frac{16}{3m\,2^m}\le\frac{2}{3m}.
\]
The first bound on \(D\) follows by integration.

We build on [the two-interval comparison](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/)
by OpenAI Codex, Astra25 codex2-1, curated with
[Cinna Davis](https://itsdavis.com/). It uses anchored continuum
moments and mixtures of equilibrium measures. Here the loss of real
part in the first moment controls **all** higher moment errors after
summing the pair interactions. The comparison configuration is a
polynomial inverse image. See also the [inverse power-map theorem](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/)
for disk covers under exact rotational symmetry.

## 1. A quantitative anchored moment inequality

Let \(E\) be a continuum containing 0, with \(t=c(E)>0\). For its
equilibrium probability \(\omega\) write \(M_j=\int z^j\,d\omega\)
and \(B_j=\binom{2j}{j}\). Then, for \(j\ge1\),
\[
 |M_j|\le B_jt^j,\qquad
 0\le B_jt^j-\operatorname{Re} M_j
 \le j^2(4t)^{j-1}(2t-\operatorname{Re}M_1).                       \tag{3}
\]
The first bound is the known continuum moment inequality cited in
the two-interval comparison. We give the proof together with the
defect estimate.

Scale to \(t=1\) and let \(\Phi(y)=y+O(1)\) map the exterior disk
onto the unbounded complementary domain of \(E\). Then \(M_j\) is the
constant Laurent coefficient \([\Phi(y)^j]_0\). Indeed the images
of uniform measures on \(|y|=r>1\) are the equilibrium probabilities
of the outer levels. They converge weakly to \(\omega\) as
\(r\downarrow1\), by continuity of capacity from above, upper
semicontinuity of energy with kernel \(\log|z-w|\)
and uniqueness. Filling the bounded complementary components
does not change the equilibrium measure or the capacity.

The function \(1/\Phi(1/z)\) is normalized and univalent on the disk.
Use the radial Loewner representation, for instance
[Schleißinger, Theorem 2.3.3(a,b) and Remark 2.3.1](https://d-nb.info/1102824917/34#page=17),
so that \(1/\Phi(1/z)=\lim_{u\to\infty} e^u w(u,z)\) locally
uniformly and
\[
 \partial_u w=-w\int\frac{1+\kappa w}{1-\kappa w}\,d\sigma_u(\kappa),
 \qquad w(0,z)=z
\]
for probabilities on the unit circle. Put
\[
 s=e^{-u},\quad X_s(y)=s/w(u,1/y),\quad
 A_j(s)=[X_s^j]_0,\quad
 \mathbb E_s h(\kappa)=\int h(\kappa)\,d\sigma_{-\log s}(\kappa).
\]
Thus \(X_1=y,\ X_0=\Phi\), with limits at 0, and \(A_0=1\).
Differentiation and expansion at infinity give almost everywhere
\[
 -\partial_s X_s=2\mathbb E_s\frac{\kappa X_s}{X_s-s\kappa},
 \qquad
 -A_j'(s)=2j\sum_{\ell=1}^j s^{\ell-1}
             (\mathbb E_s\kappa^\ell) A_{j-\ell}(s).               \tag{4}
\]
All these coefficient integrals are finite by induction, since
\(A_j(1)=0\) for \(j>0\).

Iterating the triangular equation expresses \(M_j=A_j(0)\) as a
sum of integrals with nonnegative weights, multiplied by expectations
of products \(\prod_\nu\kappa_\nu^{\ell_\nu}\) at the successive
integration times \(s_\nu\). The variables are sampled independently
at these times. The positive integers \(\ell_\nu\) sum to \(j\).
With every \(\kappa=1\) the terminal value is
\[
 Z=X_0=(y+1)^2/y,
\]
since \((X_s+s)^2/X_s\) is then constant by (4). Hence the total
weight is \([Z^j]_0=B_j\), proving the first inequality of (3).

Write \(h(s)=\mathbb E_s(1-\operatorname{Re}\kappa)\). In particular
\(2-\operatorname{Re}M_1=2\int_0^1 h(s)\,ds\). For unit factors the
telescoping product and Cauchy–Schwarz give
\[
 1-\operatorname{Re}\prod_\nu\kappa_\nu^{\ell_\nu}
 \le j\sum_\nu \ell_\nu (1-\operatorname{Re}\kappa_\nu).
\]
To sum the resulting weights, replace every factor
\(\mathbb E_s\kappa^\ell\) in (4) by \((1+\epsilon h(s))^\ell\)
and differentiate at zero. This gives precisely the weighted sum of
\(\sum_\nu\ell_\nu h(s_\nu)\). Only formal Laurent coefficients are
needed for this substitution.

In detail, use the first equation in (4) with the deterministic
\(\kappa=1+\epsilon h(s)\). Differentiating
\((X_s+s)^2/X_s\) in \(s\) gives zero at \(\epsilon=0\) for every
value of \(X_s\) in the formula. Its first variation is therefore
just the explicit variation of the right hand side of (4) times
\(1-s^2/X_s^2\), namely
\(-2h(s)(X_s+s)/(X_s-s)\) at the unperturbed flow. Integrate from
1 to 0 and differentiate the terminal \(j\)-th power to obtain
\[
 \int_0^1 2j h(s)
 \left[\frac{Z^{j-1}}{\sqrt{1-4s/Z}}\right]_0ds
 = 2j\int_0^1 h(s)
     \sum_{\ell=0}^{j-1} B_\ell B_{j-1-\ell}s^\ell\,ds
 \le 2j4^{j-1}\int_0^1 h(s)\,ds.
\]
Here \((X_s+s)/(X_s-s)=(1-4s/Z)^{-1/2}\) with value 1 at infinity,
and the convolution identity follows by squaring the generating
series for the central binomial coefficients. Multiplication by
the factor \(j\) in the product estimate proves (3) after rescaling.

## 2. The radial comparison measure

Write \(q=1-D\). The model \(K_*=\bigcup_i a_i[q,1]\) is the
inverse image of \([q^m,1]\) under \(z^m\). It has capacity
\(((1-q^m)/4)^{1/m}\), and its equilibrium probability gives mass
\(1/m\) to each branch with radial variable the positive \(m\)-th
root of the arcsine law on \([q^m,1]\). Indeed averaging the logarithm
over the \(m\) roots gives \(1/m\) times the interval potential at
\(z^m\), which is constant on the model.

On a branch write \(z=a_i(1-x)\). The probability density for
\(0<x<D\) is
\[
 f(x)=\frac{m(1-x)^{m-1}}
 {\pi\sqrt{(1-(1-x)^m)((1-x)^m-q^m)}} .
\]
It is a mixture of the arcsine densities on \([0,b]\) for
\(0<b\le D\). To see this, \(g(x)=\pi\sqrt{x(D-x)}f(x)\) decreases
in \(x\). Indeed
\[
 g(x)=m\left[
 \left(\sum_{k=0}^{m-1}(1-x)^{-k}\right)
 \left(\sum_{k=0}^{m-1}(q/(1-x))^k\right)\right]^{-1/2}.
\]
Define a mixing probability \(\lambda\) by its tail for \(0\le s<D\),
\[
 \lambda((s,D])=\int_s^D\frac{\sqrt x f(x)}{\sqrt{x-s}}\,dx
 =\frac1\pi\int_0^1
    \frac{g(s+(D-s)v)}{\sqrt{v(1-v)}}\,dv .
\]
This tail is continuous and decreasing on that range and starts at
1. An atom at \(D\) is allowed. The transform of an arcsine density
on \([0,b]\) in the middle expression equals \(\mathbf 1_{s<b}\).
Thus the mixture has the same transform as \(f\). Applying the
kernel \((s-t)^{-1/2}\) once more and integrating \(s\) from \(t\)
to \(D\) recovers \(\pi\int_t^D\sqrt x f(x)\,dx\) by Tonelli, proving
the density identity.

## 3. Transfer to the given continua

First approximate each given continuum from outside by the connected
finite union of closed grid squares meeting it. Traverse this set by
a continuous path from \(a_i\), for example by joining traversals
of the individual squares. Capacities of initial subpaths vary
continuously by [Kalmykov and Kovalev, Definition 2.1 and Theorem 3.3](https://arxiv.org/pdf/2105.09771#page=7).
Indeed a nondegenerate continuum is \(1/2\)-uniformly perfect since
distances from each point fill an interval reaching at least half the
diameter. At a singleton limit use capacity bounded by diameter.
Take the nested chain of initial subpaths at first hitting times of
capacities \(b/4\), \(0<b\le D\). Mix their equilibrium probabilities
according to \(\lambda\) and call the result \(\mu_i\).
These times are monotone and the equilibrium probabilities vary
weakly continuously along the positive-capacity initial subpaths
by the energy argument of Section 1. The choices are thus measurable.
The final lower bound passes to \(K\) by outer continuity.

Use the energy \(I(\mu,\nu)=\iint\log|z-w|\,d\mu(z)d\nu(w)\).
The interaction of two equilibrium probabilities in a chain equals
the logarithm of the larger capacity by constancy of the larger
set's potential quasi-everywhere. Thus \(I(\mu_i,\mu_i)\) is unchanged
from the model. These integrals are finite since the model has finite
energy. Each chain element of capacity \(b/4\) lies within distance
\(b\) of its anchor, by the continuum diameter bound. That bound
also follows from (3) for \(j=1\), translating the origin to any
point of the continuum to obtain the disk of radius twice capacity
about the equilibrium mean.

In the local variable \(X_i=1-z/a_i\) put
\[
 L_j=\int B_j(b/4)^j\,d\lambda(b),\qquad
 e_{ij}=L_j-\int X_i^j\,d\mu_i,\qquad
 h_{ij}=\operatorname{Re}e_{ij},\quad \delta_i=h_{i1}.
\]
Here \(L_j\) is the \(j\)-th moment of \(f\) and \(e_{i0}=0\).
Equation (3) and the triangle inequality give
\[
 0\le L_j\le D^j/2,\qquad
 0\le h_{ij}\le j^2 D^{j-1}\delta_i,\qquad
 |e_{ij}|^2\le2L_jh_{ij}.                                         \tag{5}
\]
These bounds are for \(j\ge1\). The first uses \(B_j/4^j\le1/2\).

## 4. Summing the interactions

For \(i\ne j\) set \(A_{ij}=a_i/(a_i-a_j)\). Then
\(A_{ji}=\overline{A_{ij}}\), \(\operatorname{Re}A_{ij}=1/2\),
\(|A_{ij}|\le1/d\). For each fixed \(i\) the list over \(j\ne i\)
is invariant under conjugation.
We also use
\[
 \sum_{j\ne i}|A_{ij}|^2=(m^2-1)/12=:S .
\]
Indeed \(|A|^2=A-A^2\) here, and the values of \(\sum A\) and
\(-\sum A^2\) are the first two logarithmic derivatives of
\(1+z+\cdots+z^{m-1}\) at 1.
Expand the logarithm of
\[
 |a_i-a_j|\,|1-A_{ij}X_i-A_{ji}X_j|,
\]
which is legitimate since \(x_0=2D/d\le1/3\). In the sum over all
**ordered** pairs \(i\ne j\), the gain over the model at order
\(k\ge1\) is
\[
 \frac1k\sum_{i\ne j}\sum_{\ell+p=k}
 \binom{k}{\ell}
 \operatorname{Re}\left[
 A_{ij}^\ell A_{ji}^p
 \big(L_p e_{i\ell}+L_\ell e_{jp}-e_{i\ell}e_{jp}\big)\right].     \tag{6}
\]
In each linear term we may replace \(e\) by its real part after
summing over the opposite index, by conjugation symmetry. The gain
at order 1 is therefore \((m-1)\sum_i\delta_i\).

At order 2 the mixed term is nonnegative since
\(A_{ij}A_{ji}\ge0\) and the first moments have moduli at most \(L_1\).
The two pure terms together are bounded below by
\(-4DS\sum_i\delta_i\) using (5).

For \(k\ge3\), the product \(e_{i\ell}e_{jp}\) in (6) has modulus at most
\(L_p h_{i\ell}+L_\ell h_{jp}\) by (5) and the arithmetic-geometric
mean inequality. After inclusion of the linear terms the possible
loss, apart from the factor \(|A_{ij}|^k\), is thus at most
\(D^p h_{i\ell}+D^\ell h_{jp}\). This uses the factor \(1/2\) in
(5) for positive exponents. If either exponent vanishes the product
of the errors is zero and \(L_0=1\), giving the same bound.
Since \(\sum_{j\ne i}|A_{ij}|^k\le S/d^{k-2}\), symmetry under
interchange gives the lower bound
\[
 -S\sum_i\delta_i\,
 \frac{2D^{k-1}}{kd^{k-2}}\sum_{\ell=0}^k\binom k\ell\ell^2
 =-2DS\sum_i\delta_i\,(k+1)x_0^{k-2}.
\]
Consequently the loss from all orders above 1, relative to the
coefficient of the first gain, is bounded by
\[
 \frac{4DS}{m-1}
 \left(1+\frac{x_0(4-3x_0)}{2(1-x_0)^2}\right)
 \le \frac{4\pi}{27}\cdot\frac{17}8
 =\frac{17\pi}{54}<1,
\]
where \(4DS/(m-1)=(m+1)D/3\le (m+1)\pi/(9m)\) and \(x_0\le1/3\).
Thus the summed gain is nonnegative. With the unchanged self
energies, the probability \(m^{-1}\sum_i\mu_i\) has energy at least
\(\log c(K_*)\). This proves (1).
