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

## Two pieces and a failed shortcut

The following arguments for special classes do not enter the universal
proof. Write \(c\) for logarithmic capacity.

* [Two contacts in one component](cover.md) gives the sharp answer for
  a supporting acute triangle when the double-contact component has
  capacity at most a quarter of the common enclosing radius.
* [An equilibrium measure estimate](uniform.md) gives the bound 2.05
  for two disjoint continua. The replay runs `check.py` and `uniform.py`.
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
