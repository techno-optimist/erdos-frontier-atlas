# How much disk radius does a monic lemniscate need?

Research notes for [Erdős #509](https://www.erdosproblems.com/509),
14 December 2026. Let \(K=\{z: |P(z)|\le1\}\) with \(P\) monic of
degree \(n>0\). The goal is a disk cover of total radius at most 2.

**Proposed universal bound** At most \(n\) disks suffice with sum
of radii less than **2.1395**. The problem at 2 is still open in
this work. This is an informal proof with an exact finite calculation.
It has had internal checks only.

1. [Collapsing disks and a quadratic](quadratic.md) gives the method
   and a short proof of a bound below 2.18 without computation. A
   polynomial of any degree with all roots on a line satisfies the
   required sharp averaged inequality.
2. [A cubic](cubic.md) improves the bound to 2.1395. All cubics reduce
   to a single movable root in a bounded region. Two integer checks
   prove the same lower bound for an integral over the sublevels.
3. [Earlier estimates](inertia.md) use just a weighted perimeter and
   the moment of inertia. The [area and lens argument](lenses.md)
   explains the starting point with elementary plane geometry.
   Both are retained for comparison.

## Replay

Run `python3 -IB replay.py` in this directory with Python 3.9+ and a
C++17 compiler supporting signed 128-bit arithmetic. Only a temporary
executable is created. The two modes share code for proposing disks,
handling the parameter boxes, checking inclusion of roots and evaluating
the integral. They differ in the proof for an entire circular boundary.
On the local Clang build, the trigonometric mode certified 2,186 boxes
through depth 9. The Bernstein mode certified 2,175 through depth 8.
Both completed again with undefined-behavior sanitization. The modes
also check planted failures. The analytic argument, the implementation
and the external results remain subject to mathematical review.

## The sharp result for two pieces

**Proposed theorem** Any two nondegenerate disjoint plane continua
$E,F$ can be covered by one or two disks with total radii at most
$2c(E\cup F)$, where $c$ denotes logarithmic capacity. This includes
two-component lemniscates. The proof is independent of the cubic
argument. The factor 2 is sharp even for pairs of disjoint collinear
intervals, by taking the gap to zero.

1. [Two continua](two.md) gives the reduction and the last comparison.
   Start there. For a supporting triangle with two vertices in a
   small component it uses [two nested chains](cover.md).
2. [A derivative estimate](loewner.md) controls a change of variable
   in terms of distance from the equilibrium centroid. There are
   [equality examples](sharp.md) throughout the range of the defect.
3. [The gap between intervals](gap.md) maps one component to a slit.
   It proves the estimate away from equality and supplies the
   inequalities needed in the remaining range.
4. [Radial distortion](radial.md) deals with that range using an
   angular integral. The [negative example](slit.md) shows why the
   absolute value matters. The real-part calculation requires a
   factor of two, included in the proof and its estimates.

The two-component argument uses only standard Python for its finite
checks. Run `python3 -IB check.py` for the three-row table, then
`python3 -IB support_check.py` and `python3 -IB support_alt.py`.
The latter two use the same 79 rectangles and multiplier data. The
second program independently reads just the data section of the
first. It checks the cover by area and disjoint interiors, encloses
the logarithm by a different series, uses sine for the cosine bound
and replaces the square root by a tangent before taking the maximum
at two endpoints. Only the first uses floating point to propose
tangencies. Both use exact rational comparisons. The full replay
also includes the earlier [2.05 comparison](uniform.md).

## What a three-component counterexample would require

**Proposed reduction** Write $H$ for the least sum of radii, $c$ for
logarithmic capacity. If $2c<H$ is possible on at most three disjoint
nondegenerate plane continua, a minimum of $c/H$ exists there. Each
minimizer consists of three finite trees of analytic arcs. Their
common smallest enclosing circle has no supporting diameter. The sum
of the three individual enclosing radii is exactly $H$. Every supporting
acute triangle has two vertices in one component and the third in
another. After normalizing the enclosing radius to one, its angles
are bounded away from zero and from $\pi/2$. The radius of the
component with two vertices stays bounded away from zero and one.
No effective gaps are obtained. This last case is unresolved here.

This concerns a minimizer over all these compact sets. An individual
set with a supporting diameter need not be stationary. In particular
the reduction alone does not prove a universal three-piece bound.

1. [The first reduction](split.md) forces the individual disks to be optimal together. It uses
   [averaging from opposite points](diameter.md) even when the global
   disk costs more than $H$, and [two rays through vertices](acute.md)
   for an acute triangle. As a byproduct there is a second proof of the
   sharp cover for two continua.
2. [The ray test](endpoint.md) comes from first variation of capacity
   and an identity for the square of a Cauchy transform. Its initial
   restrictions on the contact geometry can be removed using
   [a reduction for triangles](harmonic.md) and
   [the two-contact comparison](focal.md). The
   [alternate proof](twin.md) uses [a direct estimate](edge.md)
   near a case of equality. They share the convexity step and moment
   formulas. An earlier scratch integral lost a power of the variable
   under inversion. Neither route uses that integral.
3. [Existence, trees and separation](structure.md) derives the
   structure from the variational identity. For background on
   critical measures and quadratic differentials see
   [Martínez-Finkelshtein and Rakhmanov, Theorem 5.1](https://arxiv.org/pdf/0902.0193#page=17).
   The selected disk contacts give the poles and their residues here.
4. [Fractional disk covers](weights.md) agree with the ordinary
   minimum on three components. They can be cheaper even on
   [four straight segments](fraction.md).
5. A support triangle with three different components is impossible.
   Use [two competing pairs](separate.md) with the three-disk
   partition when the one-disk cost is optimal, or
   [an adjustment of radii](shrink.md) when it is too expensive.
   [At most one competing pair](last.md) completes this case.
6. For a triangle with two contacts in the same component, the
   [two-point Loewner estimate](near.md) rules out radius near one.
   It also excludes degenerating triangles for radii bounded below.
   The [small-radius comparison](small.md) then supplies that last
   bound. All three contacts in one component would force its
   radius to equal the global radius, contradicting optimality of
   the three individual disks together.

The main replay includes `rays.py` for the four-segment obstruction,
the radius coefficients and equality controls, `acute_verify.py` for
358 boxes, and `focal.py`, `twin.py` and `edge.py` for the two-contact
bounds. The additional `independent.py` checks the moment bounds with
64 terms and uses different grids and extrema in the integral estimates.

The last steps add two integer interval calculations, `separate.cpp`
and `last.cpp`, and the 55 rational intervals in `shrink.py`. For
each C++ check the replay first requires rejection of an upper
bound reduced from 1 to 0.01 on a single equilateral test. In
both cases the tested quantity includes
$2H(q-a,1-q,a)/H(a,1-2a,a)$ in the scalar notation of
[the two-pair case](separate.md), with $q=3/4$,
$a=(1-\sqrt{3}/2)/2$ or $q=(\sqrt{21}-3)/2$, $a=3/32$
respectively. Both quotients exceed 0.19. These controls exercise
the rejection path. The full box checks use the stated upper
bound 1.

## More than two pieces

* [Regular polygons](polygon.md) gives a sharp capacity lower bound when
  continua of sufficient capacity pass through the vertices. The
  continua can have different shapes. A bound on the loss in every
  anchored moment in terms of the first moment is the main tool.
  [Moving the vertices](perturbed.md) gives a quantitative version
  under angular perturbations.
* [Optimal covers](forest.md) shows that tight pairs form a forest
  and that two optimal partitions have a cut vertex in each incidence
  component with at least two clusters on each side. The example
  at the end shows why a cycle in this second graph is still possible.

Run `python3 -IB many.py` to check the moment recurrence through degree
40, the constants and all 52 partitions of the example. The recurrence
checks illustrate the general proof. The partition check uses exact
squared radii and lower bounds on the sums of the square roots.

## Shortcuts that fail

* [A counterexample](centroids.md) rules out inferring
  \(c(E\cup F)\ge c(E)+c(F)\) just from disjoint interiors of the two
  disks centered at their equilibrium means with radii twice their
  capacities. The disk and interval example leaves room in the actual
  covering budget.
* [Critical values](critical.md) explain why a proposed shortcut to
  the cubic estimate fails even for a polynomial as simple as \(z^3-1\).

## Context

The classical general comparison is [Pommerenke's 2.59 bound](https://doi.org/10.1007/BF01360168).
Cooke's [reproducibility supplement](https://github.com/kmcooke22/Erdos-509/blob/7ed277ac2/Erdos509_Forced_Connectivity_2172_Reproducibility.zip)
reports 2.172 by a different method. The final comparison in
`JOINT_PROOF.md` was consulted, without adopting or independently
verifying the full supplement. The cubic proof uses
[Ransford's least-squares estimate](https://arxiv.org/pdf/2610.24702#page=2).
For prior work on collinear roots see the [diameter-disk argument](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/collinear/).
The two-piece estimates build on the [two-interval comparison](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/).
No claim of priority is made.
