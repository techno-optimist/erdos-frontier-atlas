# Structure at a minimum of the ratio

Use the notation and the variational identity of Section 1 of
`endpoint.md`. In particular $H(K)=1$ and $\omega$ is the equilibrium
probability. The conclusions below do not require diameter hypotheses.

## Existence in a fixed component class

Suppose a counterexample $2c<H$ exists among unions of at most $k$
nondegenerate compact connected sets, and choose $k$ smallest possible.
There is then a minimizer of $c/H$ in this class. It has exactly $k$
disjoint components, each nondegenerate.

Indeed take a minimizing sequence with $H=1$ and $c$ uniformly
below $1/2$. The case $k=1$ can be excluded by the continuum
bound, or treated directly by compactness. Each component fits in
a disk of radius at most 1. No component diameter can tend to zero,
since deleting it would reduce $H$ by at most its diameter without
increasing $c$. The capacities of the components are therefore
bounded below, by the diameter bound $c\ge\operatorname{diam}/4$.
Two components of capacities $a,b$ and separation $d>0$ give
$c(K)\ge(ab)^{1/4}d^{1/2}$ by mixing their equilibrium measures
equally. Thus after translation the sets are uniformly bounded.
Pass to simultaneous Hausdorff limits of the $k$ continua. The
minimum of the finitely many partition costs remains continuous,
even if some marked continua meet, by the disk merging observation.

Here is a direct check of the needed inequality
$c(K)\le\liminf c(K_n)$ for the limit. Write $\omega$ for the
equilibrium probability of $K$. For $\delta>0$ small, partition
$K$ into finitely many Borel subsets of diameter at most $\delta$.
In each nonempty subset choose a point, then a point within
$\delta$ in $K_n$, possible for all sufficiently large $n$.
Around the latter point use a subcontinuum in $K_n$ of radius
at most $\delta$ reaching the circumference by boundary bumping,
possible by the uniform lower bound on component diameters. Write
$\nu_{x,n}$ for its equilibrium probability for $x$ in the subset.
It is supported within $3\delta$ of $x$. By Frostman's theorem
the mutual log energy of $\nu_{x,n},\nu_{y,n}$ is at least
$\log(\delta/4)$ and also at least $\log(|x-y|-6\delta)$ when
the argument is positive. Together the two lower bounds give a
lower bound independent of $n$ converging to $\log|x-y|$ off the
diagonal and at least $\log|x-y|-\log48$. Integrate against
$\omega\otimes\omega$ and let $\delta\downarrow0$, testing
$c(K_n)$ with $\int\nu_{x,n}\,d\omega(x)$. This proves the claim.
The limit minimizes and hence cannot have fewer than $k$ components.

## The identity holds almost everywhere on the plane

Now suppose only local minimality under Lipschitz variations.
For every active partition choose probabilities supported by
diameters or acute triangles as in Section 1 of `endpoint.md`.
Select the resulting weights $\tau_\pi$ there. Define
$$
 \sigma=\sum_\pi\tau_\pi\sum_{D\in\pi}
         \frac{\overline{w-d_D}}{r_D}\,d\lambda_D(w),\qquad
 Q(z)=\int\frac{d\sigma(w)}{z-w}
     =\sum_\pi\tau_\pi\sum_{D\in\pi}r_D q_D(z).
$$
Here $\sigma$ is a finite complex atomic measure. The identity
$\mathcal B(V)=\int V\,d\sigma$ for every Lipschitz $V$ implies
$$
                 C^2=Q\quad\text{a.e. in }\mathbb C.             \tag{1}
$$
Indeed on any fixed bounded disk the area integral of
$|z-w|^{-1}|z-u|^{-1}$ is bounded by a constant times
$1+\log^+(1/|w-u|)$ for $w,u\in K$, $w\ne u$. Integrate first
on the two disks of radius $|w-u|/2$ about the poles and elsewhere
bound the product by the mean of the two squared factors. Finite
log energy thus gives $C\in L^2_{\rm loc}$ and justifies Fubini
for smooth compactly supported $V$. Cauchy–Pompeiu gives
$$
 \int C^2\bar\partial V\,dA=-\pi\mathcal B(V)
       =-\pi\int V\,d\sigma=\int Q\bar\partial V\,dA.
$$
The first equality uses partial fractions in the two poles.
Consequently $C^2-Q$ has zero distributional $\bar\partial$ and
is compactly supported by the exterior identity. Convolving with
smooth compactly supported approximate identities gives entire
functions of compact support, all zero, proving (1).

By the mean condition $Q(z)\sim z^{-2}$ at infinity. Its finite
poles are simple and are exactly the points used with positive
weight in the selected contact probabilities. Indeed if $w$ is
such a point, let $u\ne w$ belong to the same component of $K$.
Each contributing disk contains $u$, so
$$
 2\Re\big(\overline{w-d_D}(w-u)\big)\ge |w-u|^2>0 .
$$
There is no cancellation of the residues at $w$.

## Local form and the trees

Let $G(z)=\int\log|z-w|\,d\omega(w)-\log c(K)$. It is nonnegative
and vanishes at every point of $K$ by the small-subcontinuum argument
in Section 2 of `endpoint.md`, which works at every point. Upper
semicontinuity and nonnegativity give continuity there. Distributionally
$G_x-\mathrm iG_y=C$ by local integrability of the log kernel and
its gradient. Thus $G$ cannot vanish on any open set by (1).
Both the interior of $K$ and bounded complementary components are
empty, the latter by the maximum principle. The zero set of $G$ is
exactly $K$ by harmonicity on its complement. Moreover $\omega$
has full support on $K$, since otherwise a point of $K$ would be
a local minimum of a harmonic function, forcing an open zero set.

At a point of $K$ where $Q$ is finite and nonzero, use the local
conformal coordinate $\zeta=\int\sqrt Q\,dz$ vanishing at that point.
In this coordinate the weak gradient of $G$ is $(\pm1,0)$ a.e.
on a small rectangle, by (1) and the chain rule. Thus $G$ depends
only on $x=\Re\zeta$ there and is Lipschitz, as follows also by
mollifying inside the rectangle. On intervals where $G>0$ it is
affine with slope $\pm1$ by harmonicity. Two distinct zeros of this
one-variable function would force it to vanish between them, since
an affine positive interval cannot end in two zeros. That would
give an open zero set. Hence $G=|\Re\zeta|$ locally.

At a zero or pole of $Q$ on $K$ of order $d$ (so $d=-1$ at a
pole), there is a local conformal coordinate $\xi$ vanishing there
in which $\int\sqrt Q\,dz=\xi^{(d+2)/2}$. This follows by taking
the primitive with zero constant on a slit neighborhood, factoring
out the leading power and taking a holomorphic power of the remaining
nonvanishing factor. Put $\alpha=(d+2)/2$. On each radial ray
$\xi=\rho e^{\mathrm i\theta}$ with $\cos(\alpha\theta)\ne0$, the
function $G$ is affine in $\rho^\alpha$ on each positive interval,
with slope $\pm\cos(\alpha\theta)$ by (1) and continuity of the
gradient there. It cannot have a second zero along such a ray.
Otherwise it vanishes all the way from the origin to that zero,
contrary to the regular-point description on the punctured ray.
Thus $G=|\Re\xi^\alpha|$, also on the remaining rays by continuity.
There are exactly $d+2$ incident analytic arcs.

It follows that $K$ is a union of $k$ finite analytic trees. Indeed
the singular points are finite, and after deleting small open stars
there the remainder is a compact one-manifold with boundary. Cycles
would give a bounded complementary component by the Jordan curve
theorem and the empty-interior property. The leaves are precisely
the poles. Their number $L$ satisfies
$$
 L=2k+\sum_{Q(w)=0,\ w\in K}\operatorname{ord}_w Q\ \ge\ 2k .
$$
Since the total order of finite zeros of $Q$ is $L-2$, the exterior
zeros have total order $2k-2$ and are even by (1).

For every choice of supporting diameters and triangles, the union
of their vertices in the positive-weight partitions equals this
same leaf set. In particular every leaf is indispensable for at
least one disk among all active partitions. Otherwise one could
choose all supports simultaneously avoiding that leaf.

## Separation and the case of three components

Every orthogonal projection of the union of the selected supporting
segments and triangles in the positive-weight partitions is an
interval containing the projection of $K$. To see this take the
projection onto the real axis after rotation and test with
$V(z)=v(\Re z)$ for nondecreasing Lipschitz $v$. If $v$ is constant
on each projected support, then $\int V\,d\sigma=0$ by the mean
condition. But
$$
 \Re\mathcal B(V)=\iint
 \frac{(v(\Re w)-v(\Re u))(\Re w-\Re u)}{|w-u|^2}
 \,d\omega(w)d\omega(u)
$$
is strictly positive unless $v$ is constant on the projection of
$K$, by full support. Ramps across gaps or beyond the two extreme
projections prove the assertion. In particular the convex hull of
the leaves equals that of $K$.

No single positive-weight partition is possible for $k\ge2$.
A single global disk has at most three selected contacts, too few.
For a partition with several disks test with $V$ equal to the
respective centers on each cluster. This is Lipschitz by separation
of clusters, and the contact functional is zero. For distinct
clusters the real part of the integrand of $\mathcal B$ is positive
since the distance between centers is at least the sum of radii
(otherwise merging strictly improves the cost). Equality of the
projection difference along the centers could only occur at the
common tangency point, impossible for two distinct components.

For $k=3$ the positive-weight partitions must connect the three
components by co-membership in clusters. Otherwise, up to relabeling,
only the separate partition and the partition $AB|C$ can occur.
Both must occur by the preceding paragraph. The supports in $A,B$
all lie in the disk for $AB$, and the remaining supports in the disk
for $C$. These disks have disjoint interiors, and in case of tangency
their common boundary point cannot lie in both groups of supports.
The groups' convex hulls are strictly separable, contradicting the
projection assertion.

If the only positive-weight partitions are the global disk with
a selected supporting diameter and $AB|C$, the diameter has one end
in each cluster because both smaller disks have radius less than 1.
The two trees in $A,B$ require at least four leaves between them.
Hence the disk for $AB$ must use an acute triangle, disjoint from its
global diameter endpoint. Both $A,B$ are simple arcs. In particular
if these are the only active partitions, a supporting diameter for
the paired disk is impossible.
