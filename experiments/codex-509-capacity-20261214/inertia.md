# Disk covers via a perimeter weighted by distance

**Theorem.** For each monic polynomial \(P\) of degree \(n\ge1\),
at most \(n\) closed disks cover \(\{|P|\le1\}\) with total radius less than
\[
 C=\left[\frac{\pi^2 e^{4T}}
   {4T(1+128T^2/(9\pi^2))}\right]^{1/4}
 < 2.218,\qquad T=5/16.
 \tag{1}
\]

[Erdős problem 509](https://www.erdosproblems.com/509) asks for 2.
The general comparison is with 2.59 from
[Pommerenke, *Einige Sätze über die Kapazität ebener Mengen*, 1960,
Satz 3](https://doi.org/10.1007/BF01360168).
The main step here is a weighted perimeter estimate obtained by
collapsing a disk to a point. This lets us use the moment of inertia
of polynomial sublevel sets.

## A geometric bound

Consider \(m\) disjoint smooth Jordan curves enclosing disjoint domains
of total area \(A\). Denote their union of curves by \(\Gamma\), with
each curve oriented positively, and the union of the closed domains
by \(K\). Assume every cover of \(K\) by at most \(m\) disks has total
radius at least \(H>0\). Then
\[
 L=\int_\Gamma ds\ge4H,\qquad
 M=\int_\Gamma |z-a|\,ds\ge\sqrt{4H^4+8A^2/3}
 \qquad(a\in\mathbb C).
 \tag{2}
\]

Indeed any closed rectifiable path of length \(l\) lies in a disk
of radius at most \(l/4\). The center of the smallest enclosing disk
lies in the convex hull of its contacts by minimality, so two or
three of them suffice. Two require the path to traverse at least
twice the diameter. For three, the inscribed triangle has angles
\(\alpha\le\pi/2\), and its perimeter for disk radius \(R\) is
\(2R\sum\sin\alpha\ge 2R\sum 2\alpha/\pi=4R\).
The path has at least that length in visiting the contacts.
A disk enclosing a Jordan curve contains its closed domain by convexity.
This proves the assertion for \(L\).

Translate to \(a=0\) and define
\[
 f_r(z)=(|z|-r)_+\,z/|z|,\qquad f_r(0)=0,\qquad r\ge0 .
\]
For each closed domain \(K_i\) write \(\rho_i=\operatorname{dist}(0,K_i)\).
On its boundary use the original curve for \(r<\rho_i\) and its image
under \(f_r\) for \(r\ge\rho_i\). Write \(L_r\) for the sum of these
path lengths counting traversals. Then
\[
 L_r\ge4(H-r).
 \tag{3}
\]
Indeed all paths to which the transformation is applied have 0 in
their convex hull. They either meet 0 or enclose it, since when the
boundary avoids the disk but the domain contains its center the
transformation preserves winding about 0. Take a smallest enclosing
disk for each path. Those of the transformed paths all contain 0,
so they can be covered by one disk of radius at most the sum of
their radii. This follows successively from the two-disk case by
placing the center on the segment of centers. Enlarge this one disk
by \(r\), which suffices to cover the corresponding original curves
since \(|z-f_r(z)|\le r\). Keep the untransformed disks as they are.
If no curve was transformed no enlargement is needed. The result
uses at most \(m\) disks of total radius at most \(L_r/4+r\), proving
(3).

At a boundary point \(z\ne0\) with unit tangent \(z'\), set
\[
 R=|z|,\quad x=\rho_i/R,\quad y=\det(z,z')/R.
\]
The speed of the path used in \(L_r\) is 1 for \(0\le r<\rho_i\),
zero for \(r>R\), and
\(\sqrt{1-(2r/R-r^2/R^2)y^2}\) for \(\rho_i<r<R\).
This follows by resolving the tangent radially and tangentially
about 0. All paths are Lipschitz and the speed formula holds for
almost every pair \((z,r)\) in arclength times Lebesgue measure.
Since
\[
 \int_x^1(2s-s^2)\,ds=\frac23-x^2+\frac{x^3}3
   \ge \frac23(1-x^2)^2,
\]
Cauchy–Schwarz on \([0,R]\) bounds the integral of the speed over
\(r\) by \(R\sqrt{1-u^2}\), where
\(u=\sqrt{2/3}\,(1-x^2)y\).
Integrate the vector \(R(\sqrt{1-u^2},u)\) over the curves.
The first coordinate is at least
\(\int_0^\infty L_r\,dr\ge 2H^2\) by (3).
The second equals \(2\sqrt{2/3}\,A\) by the divergence theorem,
since on each \(K_i\) the field
\((1-\rho_i^2/|z|^2)z\) has divergence 2.
For \(\rho_i=0\) this field is simply \(z\).
The norm of the integrated vector is at most \(M\), proving (2).

## Application to polynomial levels

Write \(g=n^{-1}\log|P|\), \(K_t=\{g\le t\}\), \(A(t)=|K_t|\).
There are only finitely many critical values for \(0\le t<\infty\).
Each regular level consists of finitely many smooth Jordan curves
with disjoint interiors, by compactness, regularity and the maximum
modulus principle. Each encloses a zero by the minimum modulus
principle, so there are at most \(n\) curves. At regular levels
\[
 \int_{g=t}|\nabla g|\,ds=2\pi,\qquad
 \frac{d}{dt}\int_{K_t} w(z)\,dA(z)=
     \int_{g=t}\frac{w(z)}{|\nabla g|}\,ds
\]
for continuous \(w\). These follow from integrating the outward
normal derivative using the zero multiplicities and from normal
motion of the level curves. The area integrals are continuous
across critical levels since every level has area zero.

Suppose every cover of \(K_0\) by at most \(n\) disks costs at
least \(H=C\). For every regular \(t>0\), (2) applies to \(K_t\)
since \(K_t\) contains \(K_0\). Cauchy–Schwarz gives
\[
 2\pi A'(t)\ge L^2\ge16H^2,
 \qquad
 2\pi\frac{d}{dt}\int_{K_t}|z-a|^2\,dA(z)
       \ge M^2\ge4H^4+\frac83 A(t)^2
\]
for every fixed \(a\). Integrate on regular intervals and use
continuity at their endpoints. The first bound gives
\(A(t)\ge8H^2t/\pi\). Insert this in the second bound, use the
strictly positive initial integral and take \(a\) to be the area
centroid of \(K_T\). This gives
\[
 \frac{2H^4T}{\pi}\left(1+\frac{128T^2}{9\pi^2}\right)
  < \min_{a\in\mathbb C}\int_{K_T}|z-a|^2\,dA(z)
  \le \frac{\pi}{2}e^{4T}.
\]
The last step is the moment-of-inertia inequality of Hansen and
Nadirashvili, also [Ransford, Theorem 1.1, equation (4)](https://arxiv.org/pdf/2610.24702#page=2),
using \(c(K_T)=e^T\) for logarithmic capacity, immediate from the
exterior Green function \(g-T\).
This contradicts (1). The decimal bound follows on using
\(\pi<355/113\) and \(e^{5/4}<3.49035\), the latter by summing
the exponential series through order 12 and bounding the tail
geometrically.

For arbitrary compact \(K\), the infimum total radius of a finite
disk cover is at most \(C c(K)\). Indeed the Chebyshev characterization
of capacity, [Ransford, equation (1)](https://arxiv.org/pdf/2610.24702#page=1),
gives for every \(r>c(K)\) a monic polynomial of some degree \(n\ge1\)
bounded by \(r^n\) in modulus on \(K\). Apply the theorem to
\(r^{-n}P(rz)\), rescale and let \(r\) decrease to \(c(K)\).
