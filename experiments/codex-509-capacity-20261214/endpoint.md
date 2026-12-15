# A ray test at an extremal disk cover

For a compact plane set $K$ let $c(K)$ be its logarithmic capacity and
$H(K)$ the smallest sum of disk radii in a finite cover. Here $K$ is a
union of $k$ disjoint nondegenerate continua. The minimum is attained
by taking a partition of the components and the smallest enclosing
disk of each part, since touching or overlapping disks may be merged
without increasing the cost. Call such a minimizing partition active.

**Proposition.** Suppose $k\le3$ and $c/H$ is locally minimal at $K$
under small Lipschitz perturbations of the identity. Suppose the
smallest enclosing disk of $K$ has radius $H(K)$ and is supported by
a diameter with endpoints $p_-,p_+\in K$. For each active partition
and each sign, assume the disk of the cluster containing $p_\pm$
admits a supporting diameter either through $p_\pm$ or perpendicular
to the common diameter, with both endpoints in that cluster.
Then $2c(K)\ge H(K)$.

This is a necessary-condition argument for a minimizer. It does not
settle the general case of three components. The endpoint conditions
may be relaxed as indicated in Section 4. There is no condition on
the support of a third disk.

Normalize $H(K)=1$, the enclosing disk to the unit disk, and
$p_\pm=\pm1$. We first construct an identity valid for any local
minimum, including without the diameter hypotheses.

## 1. A variational identity for selected contacts

For each disk $D$ in each active partition $\pi$, let $d_D$ denote
its center and $r_D$ its radius. Select a probability $\lambda_D$ on
contacts in the covered cluster with mean $d_D$. Such a probability
exists by the characterizing convex hull property of the smallest
enclosing disk. We may always select either equal masses at opposite
ends of a diameter or suitable masses at the vertices of an acute
triangle. Put
$$
 q_D(z)=\frac{1}{z-d_D}\int\frac{d\lambda_D(w)}{z-w}.
$$
For a supporting diameter $[a,b]$ this is $1/((z-a)(z-b))$.

Let $\omega$ denote the equilibrium probability of $K$, and
$C(z)=\int(z-w)^{-1}d\omega(w)$. There are weights
$\tau_\pi\ge0$ summing to one such that
$$
 C(z)^2=\sum_\pi\tau_\pi\sum_{D\in\pi} r_D q_D(z)
 \quad\text{outside the convex hull of }K.                      \tag{1}
$$
The weights may depend on the chosen contact probabilities.

In fact perturb $w$ to $w+\epsilon V(w)$ for Lipschitz complex $V$.
The derivative of log capacity is the real part of
$$
 \mathcal B(V)=\iint\frac{V(w)-V(u)}{w-u}\,d\omega(w)d\omega(u).
$$
Indeed for real $\epsilon$ the change in the log kernel equals the
displayed real integrand times $\epsilon$ with a uniform
$O(\epsilon^2)$ error off the diagonal. Testing with $\omega$ and
the pulled-back equilibrium measures of the perturbed sets gives the
derivative. The latter probabilities converge weakly to $\omega$ by
the uniform comparison of energies, upper semicontinuity and uniqueness.
The bounded integrand is continuous off the diagonal, which has zero
limiting product measure.

For $\epsilon>0$ the radius of the perturbed cluster is at least
$$
 r_D+\epsilon\Re\int V(w)\frac{\overline{w-d_D}}{r_D}\,d\lambda_D(w)
$$
by projecting the displacements from any proposed new center onto
the original contact normals. The proposed center cancels by the mean
condition. Nonactive partitions have strict slack and there are only
finitely many. Local minimality implies
$$
 \Re\mathcal B(V)\ \ge\ \min_{\pi\ {\rm active}}
 \Re\sum_{D\in\pi}\int V(w)\frac{\overline{w-d_D}}{r_D}\,d\lambda_D(w).
$$
Consequently the left functional is a convex combination of the right
functionals, by finite-dimensional separation in their span. Using
$\mathrm i V$ gives the same complex identity. Take $V(w)=1/(z-w)$,
subtract its value at $d_D$ in each contact integral and use
$|w-d_D|=r_D$ there. This proves (1).

## 2. A scalar criterion

Take the ray toward $+1$. Use the subadditive, positively homogeneous
function
$$
 N(q)=\frac{|q|+\Re q}{2}=(\Re\sqrt q)^2.
$$
For real $t>1$ we have
$$
 2\sqrt{t^2-1}\,\Re C(t)
 \ \le\ 1+(t^2-1)\sum_\pi\tau_\pi\sum_{D\in\pi}r_D N(q_D(t)).
$$
This is $2x\le1+x^2$ and (1). By integrating, it suffices for
$2c(K)\ge1$ that every active partition satisfy
$$
 \sum_{D\in\pi}r_D J(D)\le0,\qquad
 J(D)=\int_1^\infty
     \left[(t^2-1) N(q_D(t))-1\right]\frac{dt}{\sqrt{t^2-1}} .   \tag{2}
$$
Indeed the left side of
$$
 \log(2c(K))=\int_1^\infty\left(\frac{1}{\sqrt{t^2-1}}-
                                       \Re C(t)\right)dt
$$
is obtained by evaluating the real log potential of $\omega$ at 1
and using $\operatorname{arcosh}t-\log t\to\log2$. In (2) the
integrands are integrable since the rational functions have at most
simple poles at $1$ and start with $1/t^2$ at infinity.

For completeness the potential at 1 is exactly $\log c(K)$. Take a
subcontinuum through 1 inside the radius-$\delta$ disk about 1 reaching
its circumference, by boundary bumping of the component. Its equilibrium
probability $\nu_\delta$ has potential at least $\log(\delta/4)$
everywhere by the diameter bound and Frostman's theorem. Then
$\int U_{\nu_\delta}\,d\omega=\log c(K)$ by the equilibrium property,
using the $\log|z-w|$ sign convention. The positive part of
$\log|1-z|-U_{\nu_\delta}(z)$ is bounded by $\log8$ within distance
$2\delta$ of 1 and by $\log2$ outside. It tends to zero off 1. Thus
$U_\omega(1)\le\log c(K)$, and Frostman gives the reverse. Along the
outgoing ray all distances to $K$ decrease to their endpoint values as
$t\downarrow1$, so the integral evaluation is valid by monotone
convergence.

## 3. The disk at the endpoint

Suppose a disk of radius $r\in(0,1]$ has chosen support diameter
$[1,b]$ with $|b|\le1$. Then
$$
 J(D)\le J([1-2r,1])
      =2\sqrt{\frac{1-r}{r}}\arccos\sqrt r .                    \tag{3}
$$
Here and below the notation $J$ on a real interval uses its two
endpoints as contacts of its diameter disk. The inequality is strict
unless $b=1-2r$. The explicit value follows by
$t=(1+x^2)/(1-x^2)$ in (2).

Write $b=1-2r e^{\mathrm i\theta}$, $h=1-\cos\theta$ and $\eta=1-r$.
The condition on $b$ gives $0\le h\le\eta<1$. The case $h=0$ is
immediate. For $h>0$, substituting $t=1+2rx$ gives
$$
 \sqrt r\,[J(D)-J([1-2r,1])]
 =\int_0^\infty \sqrt{\frac{1+rx}{x}}
    \left[N\left(\frac1{x+e^{\mathrm i\theta}}\right)
                       -\frac1{x+1}\right]dx .
$$
Put $y=x/(1+x)$ and $v=2hy(1-y)$. The square bracket equals
$$
 \frac{1-y}{2(1-v)}
       \left[\sqrt{1-v}-1-h(1-y)+2v\right]
 \ \le\ \frac{h(1-y)^2(3y-1)}{2(1-v)} .
$$
Thus the difference after scaling is at most $h/2$ times
$$
 I=\int_0^1 \frac{(3y-1)\sqrt{1-\eta y}}
                         {\sqrt y\,(1-2hy(1-y))}\,dy .
$$
It suffices to prove $I<0$ when $\eta=h$. Indeed the ratio
$\sqrt{(1-\eta y)/(1-hy)}$ is nonincreasing, so in an upper bound
it can be replaced by its value at $1/3$.

Write $\sqrt{1-z}=1-\sum_{j\ge1}b_j z^j$ with
$b_j=4^{-j}\binom{2j}{j}/(2j-1)$. Expand $I$ at $\eta=h$ in powers
of $h$. The series converge absolutely after integration since
$h<1$ and $2hy(1-y)\le1/2$. The constant term is zero. In degree
$n\ge1$ the coefficient from the constant term in the square root is
$$
 2^n\int_0^1 (3y-1)y^{n-1/2}(1-y)^n\,dy
   =2^n\frac{n}{2n+3/2}\mathrm B(n+1/2,n+1)>0.
$$
By the same beta integral the terms from $b_j$, $1\le j\le n$,
are negative, with absolute ratio to this positive term
$$
 b_j\left(1+\frac jn\right)
    \prod_{a=0}^{j-1}\frac{2n+3/2-a}{2(n-a)}
    \ >\ b_j\left(1+\frac jn\right).
$$
The lower bounds sum to one. Indeed for
$c_n=4^{-n}\binom{2n}{n}$ one has
$\sum_{j=1}^n b_j=1-c_n$ and $\sum_{j=1}^n j b_j=n c_n$,
both by induction. All positive-degree coefficients are therefore
negative. This proves (3).

### A perpendicular support

Suppose instead that the chosen diameter is vertical, with contacts
$z_\pm=x+\mathrm i r(s\pm1)$ in the unit disk. Since the diameter disk
contains 1, after reflection $0\le s<1$. Define
$$
 P_s(h)=\frac{1}{(h-\mathrm i s)^2+1},\qquad
 \Phi_s(h)=N(P_s(h))-P_0(h).
$$
We claim that the largest value of $J$ at fixed $x,r$ occurs at
$s=0$. First we show that
$$
      \int_0^\infty \sqrt h\,\Phi_s(h)\,dh\le0.                 \tag{4}
$$
In units of $\pi/\sqrt2$ the integral of $\sqrt h\,\Re P_s(h)$
is $(\sqrt{1+s}+\sqrt{1-s})/2$. Indeed the real part is the average
of $(1\pm s)/(h^2+(1\pm s)^2)$ for the two signs. To integrate
$|P_s|$ use
$$
 |P_s(h)|=\frac1\pi\int_0^\pi
             \frac{d\theta}{h^2+1+s^2+2s\cos\theta},
$$
by the tangent half-angle substitution. Integrating first in $h$
in the same units gives the average of
$(1+s^2+2s\cos\theta)^{-1/4}$. This is
$\sum_{j\ge0}((1/4)_j/j!)^2s^{2j}$ by the binomial series on
the two conjugate factors, with $(a)_j$ the rising factorial.
The real-part integral has series $1-\sum_{j\ge1}b_{2j}s^{2j}$
with the notation above. For $j\ge1$ put
$R_j=((1/4)_j/j!)^2/b_{2j}$. Then $R_1=1/2$ and
$$
 \frac{R_{j+1}}{R_j}
   =1+\frac{3}{8(j+1)(j-1/4)}\le1+\frac1{2j(j+1)}.
$$
Thus $R_j\le e^{1/2}/2<1$. Averaging the two series proves (4).

For $0<s<1$ the sign of $\Phi_s$ changes only once, from positive
to negative. To verify this put $t=h^2$, $e=s^2$, $d=t+1$ and
$M=\sqrt{(d-e)^2+4te}$. Then $N(P_s)=(M+d-e)/(2M^2)$. Any zero
of $\Phi_s$ must satisfy $dM=d^2+(5t-3)e+2e^2$. Squaring and
dividing by $e$ yields
$$
 8t^3+(12+28e)t^2+(20e^2-24e)t-4(1-e)^3=0.
$$
There is exactly one positive root by the signs of the coefficients.
At zero $\Phi_s$ is positive and at infinity it is asymptotic to
$-2s^2/h^4$, giving the claim.

In the difference of the two $J$ integrals take $t=x+rh$.
Apart from the positive constant $1/r$, the difference is the integral
in (4) with the additional factor
$$
 \sqrt{\big(r^2h+2rx+(x^2-1)/h\big)_+}.
$$
Here $x>0$ since the disk contains 1 and the contacts are in the unit
disk, except for the trivial $r=1$ case. The factor is nondecreasing
and vanishes up to $h=(1-x)/r$. Replacing it by its value at the
sign change gives an upper bound, proving the claim.

For the centered chord $s=0$ we have
$N(q_D(t))=1/((t-x)^2+r^2)$, largest when $x=\sqrt{1-r^2}$.
At that value put $a=r/(1+x)$, so $r=2a/(1+a^2)$. In (2) use
$t=(1+u^2)/(1-u^2)$. For $0<r<1$ the two values to compare are
$$
 J_{\rm vert}=2\int_0^1\frac{u^2-a^2}{u^4+a^2}\,du,\qquad
 J_{\rm right}=2\int_0^1\frac{du}{u^2+b^2},\quad
 b^2=\frac{r}{1-r}=\frac{2a}{(1-a)^2}.
$$
Extending both integrals to infinity gives the same value
$\pi(1-a)/\sqrt{2a}$, by scaling and
$\int_0^\infty (1+v^4)^{-1}\,dv
=\int_0^\infty v^2(1+v^4)^{-1}\,dv=\pi/(2\sqrt2)$.
On $u\ge1$ the first integrand is strictly larger, since
$$
 (b^2-a^2)u^2-a^2(1+b^2)
 \ge b^2(1-a^2)-2a^2>0.
$$
This proves (3) strictly. When $r=1$ the vertical kernel is
$1/(t^2+1)$, giving the same conclusion directly.

## 4. Ordering the other disks

For a disk of center $d$ and radius $s$, if $\Re d\le x$ and
$x+s\le1$, then
$$
 J(D)\le J([x-s,x+s]).
$$
Indeed $|q_D(t)|\le (|t-d|^2-s^2)^{-1}$ for $|t-d|>s$.
To see this write the random contact as $d+sZ$, with $|Z|=1$
and $\mathbb E Z=0$. For $|w|<1$ put $F(w)=\mathbb E(1-wZ)^{-1}$.
Then $\Re F>1/2$, and $1-1/F$ maps the disk to itself with a
double zero at zero. Schwarz's lemma gives $|F|\le(1-|w|^2)^{-1}$.
Take $w=s/(t-d)$ and use $N(q)\le|q|$.

Place consecutive real intervals of lengths twice the disk radii
from $-1$ to 1, putting the disk containing $+1$ last and that
containing $-1$ first. The sum in (2) is exactly zero for these
intervals, by telescoping
$$
 \frac{s}{(t-a)(t-b)}=\frac12\left(\frac1{t-b}-\frac1{t-a}\right),
 \qquad b-a=2s.
$$
The first disk's actual center has real part at most $-1+s$ since
it contains $-1$. The last disk satisfies (3). This settles all
partitions with at most two disks. The global one-disk partition
uses $[-1,1]$ itself.

For $k=3$ there can be only one three-disk partition. If active,
denote its first and last radii by $s_-,s_+$, and its middle center
by $d_0$. The center of the real interval allotted to that middle
disk is $s_--s_+$. After reflecting the whole configuration if
necessary, $\Re d_0\le s_--s_+$. Thus the middle comparison also
holds. This proves the proposition.

In particular the endpoint diameter hypothesis is needed only at
the chosen outgoing endpoint. At a disk where the center already lies
at the aligned projection $1-r$, the Schwarz bound alone suffices.
The same criterion works for any number of components if one common
choice of endpoint and individual orderings of the other disks give
the stated center inequalities in every active partition.

## 5. An acute triangle or a different exposed direction

In the unit-disk normalization suppose instead the enclosing circle
is supported by an acute triangle $1,B,C$. Assume $H(K)=1$.
The following hypotheses again imply $2c(K)\ge1$ at a local minimum.

* In each active partition with at least two disks, $B,C$ lie in
  one cluster, and the disk of the cluster containing 1 has a
  supporting diameter through 1 or perpendicular to the real axis.
* If a three-disk partition is active, the center of the remaining
  disk satisfies $\Re d_0\le s_--s_+$ with $s_-$ the radius of the
  disk covering $B,C$ and $s_+$ the radius at 1.

Indeed the single global disk satisfies (2) by Schwarz's lemma in
Section 4. For every other active partition the radius $s_-$ is
less than 1, so the cluster containing $B,C$ cannot contain 1
as well. Write $d$ for its center. The scalar products of $d$
with $B,C$ are strictly positive. A positive linear combination of
$B,C$ is negative real since the triangle surrounds the origin,
so $\Re d<0$. The vertex whose imaginary coordinate has sign
opposite to $\Im d$ is at squared distance at least
$(1+\Re d)^2$ from $d$. Hence $\Re d\le -1+s_-$. The comparisons
of Section 4 apply directly.

More generally use $H(K)=1$ and an exposed point $1\in K$ with
$\Re z\le1$ on $K$. In each active partition order the disks with
the cluster of 1 last and assign the consecutive real intervals as
before. It suffices that each center have real part no greater than
the assigned interval midpoint, with the following alternatives for
the last disk of radius $r$.

* Use a supporting diameter $[1,b]$ with $|b|\le1$.
* Use a vertical supporting diameter with center of real part
  $x\le\sqrt{1-r^2}$.

In the vertical case the disk contains 1 so $x\ge1-r$ and $|s|<1$
in the notation of Section 3. At $r=1$ the center condition forces
$x=0$, $s=0$. No other use of the global unit disk is needed.
The potential on the ray still converges to the endpoint potential
by monotone convergence. Thus this version does not require the
single global disk to be optimal.
