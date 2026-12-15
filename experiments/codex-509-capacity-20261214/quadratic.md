# An averaged polynomial inequality and disk covers below 2.18

**Claim.** For every monic polynomial \(P\) of positive degree \(n\)
there is a cover of \(\{|P|\le1\}\) by at most \(n\) closed disks
of total radius strictly below
\[
 C_3=(4\pi^2e)^{1/6}=2.1799291\ldots <2.18.
\]
For [Erdős problem 509](https://www.erdosproblems.com/509) the target is
2. For comparison, Pommerenke's [Satz 3](https://doi.org/10.1007/BF01360168)
gives 2.59. Cooke’s [supplement](https://github.com/kmcooke22/Erdos-509/blob/7ed277ac2/Erdos509_Forced_Connectivity_2172_Reproducibility.zip) reports 2.172. Our [cubic extension](cubic.md) gives 2.1395. The argument below uses a recent theorem of
[Ransford](https://arxiv.org/pdf/2610.24702#page=2) and a geometric
reduction to an integral over the sublevels of a *different* polynomial.
The reduction works for every degree of this auxiliary
polynomial. The remaining inequality is proved here for all degrees
with collinear roots, so in particular for every quadratic.

## 1. Collapsing disks

Let \(H(K)\) be the infimum of the sums of radii of finite closed disk
covers of the compact plane set \(K\). Let \(\Gamma\) be a finite family
of \(m\) smooth closed Jordan curves, and let \(K\) consist of the curves
and their filled interiors. Suppose \(H\) is a lower bound on the cost
of covers of \(K\) by **at most** \(m\) disks. For every compact \(D\),
\[
 \int_{\Gamma\setminus D} ds\ \ge\ 4(H-H(D))_+ .
 \tag{1}
\]
Lengths sum over the curves. To prove this, take a finite cover of \(D\)
by disks. Form clusters by intersection, using the disks and the curves
as the vertices of the intersection graph. Ignore clusters with no curve.

In a single cluster, collapse the disks one at a time. For a disk with
center \(b\) and radius \(r\) use
\[
 z\ \mapsto\ b+(1-r/|z-b|)_+(z-b)
\]
with value \(b\) at \(b\). This map is 1-Lipschitz, by radial and
tangential differentiation off the circle and continuity across it.
It moves points by at most \(r\). At each step take the current image
of the original disk center for \(b\) and the original radius for \(r\).
This collapses the entire image of that disk. The total displacement
is bounded by the sum of the cluster radii. In the final image the
closed paths form a connected collection, since each of the disks
linking them has become a point. Their total length is at most the
arclength outside the cluster disks, since a Lipschitz path has zero
velocity almost everywhere on each fiber of a point.

Each closed path of length \(l\) fits in a disk of radius \(l/4\).
Indeed a minimal enclosing circle either has two antipodal contacts
or three contacts forming a nonobtuse triangle. In the latter case
the triangle perimeter for radius \(R\) is \(2R\sum\sin\alpha\ge4R\)
by the sine chord on \([0,\pi/2]\), and in the former the path has
to cross a diameter and return. The contact alternatives follow
since the disk center belongs to the convex hull of the contacts,
by minimality. Degenerate paths need radius zero.

The disks enclosing the image paths can be merged into one of radius
at most their sum, since two intersecting disks admit such a merger.
Enlarge it by the displacement bound to cover the original paths in
the cluster, hence also their interiors. This uses at most \(m\)
disks overall and proves (1) on taking the infimum.

In particular for every monic polynomial \(p\) of degree \(k\ge1\)
the layer cake formula gives
\[
 M(p):=\int_\Gamma |p|\,ds \ \ge\
 4\int_0^\infty (H-H(\{|p|\le s\}))_+\,ds .
 \tag{2}
\]

## 2. An exact bound with collinear roots

For monic \(p\) with all roots on a line, rotate and translate to
make the line real, adjusting the unit phase to preserve monicity.
Then
\[
 H(\{|p|\le s\})=\tfrac12|\{x\in\mathbb R: |p(x)|\le s\}|.
 \tag{3}
\]
See also [OpenAI Codex, Astra25, curated with Cinna Davis](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/collinear/) for the diameter disks. Projection gives the lower bound. For the other direction, use the
disks with diameters the real sublevel intervals. Indeed on the circle
of any such disk \(|z-r|^2\) for real \(r\) is affine in the cosine of
the circle parameter. Hence \(\log|p|\) is concave in that cosine
and is at least the common endpoint value \(\log s\). For fixed real
part the modulus increases strictly with absolute imaginary part.
This proves the assertion also at merging levels, counting degenerate
intervals as points. At \(s=0\) the result is immediate.

Choose a real sublevel \(E\) of length \(2H\) by continuity, for \(H>0\).
Now the integral on the right of (2), before multiplication by 4,
is exactly \(\frac12\int_E |p(x)|\,dx\). Under the increasing compression
\(x\mapsto -H+|E\cap(-\infty,x]|\), Lebesgue measure on \(E\) becomes
Lebesgue measure on \([-H,H]\), and distances to every root can only
decrease. So it suffices to minimize the monic \(L^1\) norm there.

On \([-1,1]\) the minimizer \(2^{-k}U_k(x)\) has norm \(2^{1-k}\),
where \(U_k(\cos\theta)=\sin((k+1)\theta)/\sin\theta\). Its leading
coefficient before scaling is \(2^k\) by the sine recurrence. Its sign
annihilates every polynomial of degree below \(k\) on integration,
since after substitution such a polynomial times \(\sin\theta\)
is a linear combination of \(\sin(j\theta)\), \(1\le j\le k\),
orthogonal on \([0,\pi]\) to the square wave
\(\operatorname{sgn}\sin((k+1)\theta)\). This follows also by odd
extension and period \(2\pi/(k+1)\). Testing against this sign gives
minimality. Scaling proves
\[
 M(p)\ \ge\ 4H^{k+1}/2^k.
 \tag{4}
\]
In particular **every** monic quadratic satisfies \(M(p)\ge H^3\).

## 3. Integrating the estimate

Put \(g=n^{-1}\log |P|\), \(K_t=\{g\le t\}\), and \(\Gamma_t=\{g=t\}\).
The regular levels are finite unions of disjoint smooth closed curves.
Their interiors are disjoint by the maximum principle and each
contains at least one zero by the minimum principle. There are at most
\(n\) such curves. At regular levels
\[
 \int_{\Gamma_t}|\nabla g|\,ds=2\pi,\qquad
 \frac{d}{dt}\int_{K_t}|p|^2\,dA
     =\int_{\Gamma_t}\frac{|p|^2}{|\nabla g|}\,ds .
\]
These follow by the flux of the zeros and the normal speed of the
moving level, respectively. The area integral is continuous even
across the finitely many critical values, since each level has area zero.

Suppose all covers of \(K_0\) by at most \(n\) disks cost at least \(H\).
For any degree \(k=d-1\) at which (4) holds for every monic \(p\),
Cauchy–Schwarz gives
\[
 2\pi\frac{d}{dt}\int_{K_t}|p|^2\,dA
 \ \ge\ M(p)^2\ \ge\ 64(H/2)^{2d},\qquad t>0
\]
at regular levels. Integrate up to \(T=1/(2d)\). The minimum initial
integral is strictly positive by positive definiteness of the area
norm on the finite dimensional polynomial space. Thus
\[
 \frac{16}{\pi d}(H/2)^{2d} <
 \min_{\text{monic }p,\ \deg p=d-1}\int_{K_T}|p|^2\,dA
 \ \le\ \frac{\pi}{d} e^{2dT}.
\]
The upper bound is [Ransford's Theorem 1.1](https://arxiv.org/pdf/2610.24702#page=2)
applied to monic antiderivatives of \(dp\) (meaning \(d\) times \(p\)).
Indeed \(K_T\) has logarithmic capacity \(e^T\) by its exterior Green
function \(g-T\). Consequently
\[
 H< 2(\pi^2e/16)^{1/(2d)} .
 \tag{5}
\]
Taking \(d=3\) proves the claim. The decimal comparison follows for
instance from \(4(355/113)^2(2.718282)<(109/50)^6\), with the
exponential series through order 10 and its geometric tail.

For arbitrary compact \(K\), it follows that \(H(K)\le C_3 c(K)\)
where \(c\) denotes logarithmic capacity. Given \(r>c(K)\), the
[Chebyshev characterization](https://arxiv.org/pdf/2610.24702#page=1)
gives a monic \(P\) of some degree \(n\) bounded by \(r^n\) on \(K\).
Apply the result to \(P(rz)/r^n\), rescale and let \(r\downarrow c(K)\).

## 4. The missing step

It would suffice to prove, for unbounded \(k\), the averaged inequality
\[
 \int_0^\infty (1-H(\{|p|\le s\}))_+\,ds\ \ge\ 2^{-k-o(k)}
 \tag{6}
\]
uniformly in complex monic polynomials of degree \(k\). Indeed (2)
and scaling would give (4) up to a subexponential loss that disappears
in (5). The minimum cost among at most \(n\) disks on a compact set
is attained by compactness, padding with radius-zero disks as needed
and discarding disks that miss the set. This would give 2 itself.

Conversely the conjectured covering bound gives
\(H(\{|p|\le s\})\le 2s^{1/k}\), hence the left side of (6) is at
least \(2^{-k}/(k+1)\). The sharper \(2^{-k}\) proved above for
collinear roots has the correct constant for that subclass, by the
scaled \(U_k\) and the compression argument. For this equality,
the interval \([-1,1]\) is its sublevel at \((k+1)2^{-k}\) since
\(|U_k|\le k+1\) there and \(U_k\) grows strictly outside in modulus.
The exact sharper bound in arbitrary degree is a separate question.
