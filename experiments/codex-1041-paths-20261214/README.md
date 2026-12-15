# When the shortest path between roots exceeds two

P1041 · 14 December 2026 · research notes and interval certificates for review

[Erdős problem 1041](https://www.erdosproblems.com/1041) asks whether a monic polynomial with every zero in the open unit disc always admits a path shorter than two joining two zeros in its open unit lemniscate. [ani's September 2026 counterexample](https://www.erdosproblems.com/forum/thread/1041#post-8861) already answers the original question negatively in degree seven. [Will Cook's account](https://github.com/wcook04/plectis-erdos/blob/main/paper/1041/erdos-1041-lemniscate-newton-flow.tex) gives the starting data and geometry for that case.

**One distance to nine decimal places.** In [an explicit degree-16 example](evenpaths.md), the infimum of the lengths of paths between the only joinable pair of distinct roots lies in
$$
           [2.0007657729450,\ 2.0007657734343].
$$
[The crossing lemma and certificate](corridor.md) use points just outside the allowed region and a polygonal path through the allowed set. The method applies more generally to paths in simply connected plane domains.

We also study **which degrees** admit such examples. A positive integer is $y$-smooth when all its prime factors are at most $y$.

**Proposed theorem.** For every 23-smooth degree $n$ satisfying any of

* $25,35,49,121$ or $169$ divides $n$,
* the exponent of $3$ in $n$ equals two or is at least four,

there are monic polynomials $f$, arbitrarily close to $z^n-1$, with all zeros simple and strictly inside the unit circle, for which every connected set joining two distinct zeros in $\{|f|<1\}$ has one-dimensional Hausdorff measure greater than two. In each example exactly one component of that open set contains two zeros, so the inequality applies to actual paths.

At most $O((\log X)^4)$ of the $\Theta((\log X)^9)$ positive 23-smooth integers up to $X$ escape the construction. For 13-smooth degrees only **twelve possible odd parts** need to be excepted, giving at most $O(\log X)$ omissions. See [the arithmetic and additional seeds](smooth.md) and [the case of 35](audit/README.md). These are sufficient conditions. The set of 23-smooth integers itself has ordinary density zero.

Examples include every integer from **11 to 23**. More generally, start at 7, 9, or any of 11 through 23 except 12. Multiply in any order, as often as desired, by
$$
      5,\ 7,\ 9,\ 11,\ 13,\ 14,\ 15,\ 16,\ 17,\ 19,\ 21,\ 23.
$$
Optionally multiply by eight as a final step. The proof for 12 is separate. Every interval $[X,(1+\epsilon)X]$ for fixed $\epsilon>0$ and sufficiently large $X$ contains examples of both parities by [the earlier counting argument](multipliers.md).

## The geometric idea

Two roots converge to different points of the unit circle. To get from one to the other inside the lemniscate, a path must meet a tiny region near the critical point that connects their two sheets. The region sits just far enough on the opposite side of the origin that the two distances already sum to more than two. The same lower bound holds for a connected set by projecting the separate sheets onto the radial coordinate.

To change degree, insert a smaller copy of this configuration near zero. Additional critical points appear farther out. The proof adjusts their critical values to keep them outside the connected component of interest. When those outer critical points are simple, a cubic term selects the required sign. When two coalesce, there are three possible directions in which to split them. Solving that choice on a circle of sites gives a second-order sign test. Uniform estimates in the frequency variable allow arbitrarily many iterations.

## Reading order

The notes are cumulative. Earlier degree lists are subsets of the families proved later. In steps 3 and 4 below $L$ denotes any product of $5,9,11,13,15,17,19,21,23$, including the empty product.

1. [Degree nine and the slit](paths.md) explains the geometry. [An explicit scale](explicit.md) gives Gaussian rational coefficients by taking $s=10^{-12}$, with a guaranteed length surplus greater than $1.5\cdot10^{-13}$. The function `coefficient_example` in [scale.py](scale.py) returns the coefficients in ascending order for rational $s$.
2. [The fivefold lift](lift.md) proves the infinite sequence $9\cdot5^a$ and derives the residue formula.
3. [Ten multipliers](multipliers.md) proves the $9L,72L$ cases. [The seven-based pattern](seven.md) and [three frequencies near one third](near.md) give $7L,56L$ without a divisibility assumption on the odd input.
4. [The vanishing middle coefficient](neutral.md) gives the additional $448L$ case. First multiply seven by eight with unequal outer levels. Then apply the odd multipliers, and finally multiply by eight again.
5. [Degree twelve](twelve.md) uses a separate even pattern. No further lifting from twelve is assumed.
6. [Two more even families](evenpaths.md) and [the interval from 11 to 23](interval.md) add the remaining starting points. One proposed bend in degree 15 failed the exact test. The corrected path and a test against that failure are included.
7. [A finite example in degree seven](visible.md) gives length above 2.00005. [The degree-16 example](evenpaths.md) gives length above 2.0007 using a slit in the value plane. [Horizontal crossings](corridor.md) give the tighter two-sided estimate above by a different argument.
8. [Sevenfold lifts](sevenfold.md) and [even inputs](evenseven.md) develop the three-ray argument. [Fourteenfold](fourteen.md) and [sixteenfold lifts](sixteen.md) recover a zero middle coefficient by tuning levels. An [independent check](audit/README.md) uses ordinary powers.
9. [The smooth degrees](smooth.md) combines the lifts with new starting points up to degree 52 and nine finite applications of larger multipliers.

The final contraction parameter is taken after fixing the pattern. Earlier small parameters may depend on the chosen finite sequence of lifts. The construction in arbitrary degree is existential. The computer checks certify the inequalities used by the argument, not the entire theorem. No claim of priority or formal verification is made.

## Replay

Run `python3 -IB replay.py` in this directory with Python 3.9 or later. This uses one process, the standard library and no network. Allow a few minutes. It includes the following checks.

* Exact rational comparisons in degrees 7, 9 and 12 and the explicit scale in degree 9. A larger scale deliberately fails the uniform error bounds.
* Ten systems for the outer critical points with interval pivots and a separate rejected perturbation of each starting coefficient. The determinant and the cubic term are sampled on two grids. The proofs bound the gaps by Taylor remainders and Bernstein's inequality.
* The even-input self-frequency systems, the degree-56 cubic slopes and the change of the middle coefficient under a redistribution of critical levels.
* The finite path examples and the two distance checks. For just the degree-16 result run `python3 -IB evenpaths.py`, `python3 -IB corridor.py` and `python3 -IB corridor_alt.py`.
* Three further outer polynomials with double critical points, six independent ordinary-power calculations, the additional seeds and mixed terms, and the finite recursion for the exceptions. The replay also rejects mutations of the three new seed centers.

### A second calculation in degree 56

[direct56.py](direct56.py) checks all 49 outer equations together in ordinary powers. It shares the dyadic operations and the degree-eight critical-point enclosure with [multipliers.py](multipliers.py). It bypasses the Fourier decomposition and central residue computation. Rational initial guesses give centers $o$ for the seventh roots. The code verifies linear Rouché dominance at radius $10^{-25}$ by the residual and derivative tests with $|o|<2$ and nonlinear tail below $3^7(10^{-25})^2$. The 49 enclosures are disjoint. A rational left preconditioner followed by interval elimination proves invertibility.

With $u=-A'/Q_0''$ the first displacement, the ordinary cubic forcing is
$$
             B'u+A''u^2/2+Q_0'''u^3/6 .
$$
Stationarity cancels all second-displacement terms. The supports $\{1,3\}$ and $\{2,3\}$ isolate the required cubics separately. This calculation gives
$$
 -1629559<h_*<-1629543,\quad
 67.9797<M_*/h_*<67.9808,\quad -219<R<-218.79.
$$
These are sufficient for the sign change in [the zero-middle construction](neutral.md).

## Explore the distance

To generate a standalone local illustration, run

~~~sh
python3 -IB viewer.py > Detour.html
~~~

Open the resulting file in a browser. The generator runs the E16
geometry checks and the distance calculation, then embeds their
coordinates in the page. The level sets and the two arms of the
slit are drawn numerically. The display can miss extremely small
gaps. The proof is in the rational calculations above. The viewer
requires no network connection.
