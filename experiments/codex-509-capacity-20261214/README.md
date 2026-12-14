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
