# Two zeros of the deformed exponential and graph laws

Local research draft, 14 December 2026. This is a proposed computer-assisted proof with finite checks and analytic arguments to review. It has not been formally verified or peer reviewed.

Put
\[
 E_q(z)=\sum_{k=0}^\infty q^{k(k-1)/2} z^k/k!,
 \qquad E_q'(z)=E_q(qz),\quad |q|\le1 .
\]
Order zeros by modulus with multiplicity. At \(q=0\) there is just the zero \(-1\), and at \(q=1\) none. Use \(Z=-z_1\). This fixes both the factor \(1/2\) in the exponent and the sign of the series by the functional equation and \(Z(0)=1\).

**Results proposed here**

* For every \(|q|\le1,\ q\ne1\), the first zero is unique, simple, and \(\Re Z>2/3\). It is holomorphic in the open disk. For \(0<|q|\le1,\ q\ne1\), every other zero satisfies \(|z_1|<|q||z_j|\).
* In every positive degree \(2/e-2/3\le[q^n]Z\le2/3\). The coefficients tend to \(1/e\), with an explicit term of order \(n^{-2/3}\). Every positive-degree coefficient of \(1-1/Z\) is strictly positive. These numbers form a probability distribution on the positive integers with mean \(e\) and infinite second moment. We also give coefficient asymptotics for the logarithm and reciprocal.
* The second zero is simple and alone in modulus with \(|z_2|<|q||z_j|\) for \(j\ge3\), \(0<|q|\le1,\ q\ne1\). Its normalized reciprocal gives a second probability law with **sharp coefficient comparisons** to the first.
* The ratio \(F=z_1/z_2\) has strictly positive Taylor coefficients in every positive degree, as proposed in [Sokal's Big Conjecture 7](https://webspace.maths.qmul.ac.uk/p.j.cameron/csgnotes/sokal/talk1.pdf#page=16). The shifted law \(F/q\) splits into exactly one through five independent, identically distributed nonnegative integer summands. The obstruction to six is in degree six.
* For arbitrary real powers \(Z_1^x(qZ_2/2)^y\), coefficientwise nonnegativity is equivalent to three tests. They are \(x+y\ge0\), \(3x+y\ge0\) and the nonnegativity of the degree-six coefficient.
* At \(q\to1\), uniformly in the entire closed disk, each fixed number of first zeros separates in modulus, with Airy asymptotics.
* For **every complete graph**, all nontrivial all-terminal reliability zeros have modulus strictly below 1. This is a proposed proof of [Buys, Question 4.1](https://arxiv.org/pdf/2604.07541#page=7) and [Sokal, Big Conjecture 3](https://webspace.maths.qmul.ac.uk/p.j.cameron/csgnotes/sokal/talk1.pdf#page=8).
* For the connected graph polynomial \(C_n\), put
  \(A_n(q)=[(-1)^{n-1}C_n(q-1)/(n-1)!]^{1/n}\), normalized at zero.
  For all sufficiently large \(n\), **all** positive-degree
  coefficients of \(1-A_n\) are strictly positive. This is the
  [stronger graph sign question](https://www.homepages.ucl.ac.uk/~ucahad0/sokal_EPSRC_research.pdf#page=6)
  for large orders. The proof does not give an effective threshold.
  The resulting probability law approaches that of \(1-1/Z\)
  in total variation with a positive explicit constant times
  \(n^{-5/2}\). The two laws agree through degree \(n-1\). Their difference then changes sign just once, near \(0.6750163\,n^{3/2}\), for all sufficiently large n. At order two this fails.

The two leading-root sign assertions are the leading-root cases of [Sokal, Big Conjectures 4 and 5, pp. 11–12](https://webspace.maths.qmul.ac.uk/p.j.cameron/csgnotes/sokal/talk1.pdf#page=11). This is root index 0 for Sokal and index 1 here. See also [Sokal's formulation, p. 6](https://www.homepages.ucl.ac.uk/~ucahad0/sokal_EPSRC_research.pdf#page=6) and [Kuznetsov, (7), p. 3](https://arxiv.org/pdf/2412.02462#page=3). In [Eremenko's list](https://www.math.purdue.edu/~eremenko/dvi/sokal.pdf) the corresponding questions are 1 and 5, the \(j=1\) case of 3, and 6 with the above normalization. The functional equation and Sokal's own sign convention matter when reading that list. We do not deduce strict separation of every successive pair for all parameters.

## How the pieces fit

1. [The turning point](edge.md) gives the uniform asymptotic analysis at 1, including exclusion of competing zeros outside the Airy scale. [The correction](correction.md) gives one more term. Sokal had already indicated saddle point asymptotics in terms of Airy functions.
2. [The small arc](arc.md) proves the boundary statement where \(|\arg q|\le(13/32)^3\) except at 1. This uses `arc.cpp` with outward arithmetic. [The exterior arc](exterior.md) covers \(|\arg q|\ge2\arctan(1/32)\) by `segment.py` using rational arithmetic. Together they cover the whole punctured parameter circle.
3. [The winding argument](winding.md) propagates uniqueness to the open disk. The superharmonic minimum has zero total Laplacian because the distinguished root has zero winding in an annulus. This avoids presuming that the root continues analytically throughout the disk.
4. The stronger gap is proved below. [The coefficient argument](coefficients.md) subtracts the boundary pole and uses a positive real part to control *every* degree.
5. [The stronger sign theorem](inverse.md) uses a finite Fourier correction, [a third derivative estimate](derivative.md) and a second rational certificate. With \(B=1-1/Z\), positivity and \((1-B(q))/(1-q)\to e\) as \(q\uparrow1\) give total mass 1 and mean \(e\) by monotone convergence applied first to \(B(q)\), then to \(\sum b_n(1-q^n)/(1-q)\). The tail asymptotic in the coefficient note gives infinite second moment.
6. [An eventual theorem](reliability.md) joins a random-tree bound and an Airy zero count at the same scale. [The all-orders proof](complete/README.md) uses explicit estimates on the boundary for \(n\ge80\) and a certified Schur recursion below 80. It uses the root location from Step 5, independently of the coefficient signs.
7. [Graph signs](graph_sign.md) uses the eventual theorem and a [finite Airy profile check](sign_bounds.md) to cover all frequencies by a single nonnegative Fourier kernel. The [transition law](transition.md) and [its crossing](crossing.md) give asymptotics, a total variation constant and a compound Poisson interpretation for an Airy transform. The initial series agreement is already in Sokal's programme.

8. [The second zero](ratio/README.md) uses [two larger contours](ratio/boundary.md) and [derivative bounds](ratio/estimates.md). The [power threshold](ratio/powers.md) comes from the one negative coefficient of the logarithm of the shifted ratio.
9. [A saddle point argument](saddle.md) uses the ratio sign theorem to reach the first differing coefficient below the transition. It gives the full crossing, stochastic order and a compound Poisson interpretation of the tilted finite quotient. [Independent contour inversion](review/bromwich.md) brackets the transition and the total variation constant \(1.61598801\) to within \(10^{-8}\) of that value.
10. The [joint powers](extension/cone.md) use a complementary logarithmic inequality. The [point and tail comparisons](extension/three.md) give an optimal ordered coupling of the size-biased laws. [An additional Airy term](extension/asymptotic.md) gives the eventual signs of successive differences of both ratios, for each fixed order.
11. The [order comparison](extension/adjacent/README.md) gives the proposed sign classification for weighted products of consecutive graph roots, and two distinct limiting thresholds. It uses the preceding graph and Airy estimates.

## Why the gap improves by a factor of \(1/|q|\)

For \(0<|q|<1\) remove the first factor and let \(R_2(q)\) be the least modulus of a zero of the quotient \(E_q(z)/(1+z/Z(q))\). Zeros exist since \(E_q\) is transcendental of order zero. The function \(\log R_2\) is continuous and superharmonic, even at collisions. Indeed choose a small disk around one minimizing zero, excluding 0 and all other distinct zeros. For nearby parameters the average of the log moduli of zeros in that disk is harmonic, by the contour integral of a local logarithm of \(z\) against the logarithmic derivative, divided by \(2\pi i\) times the multiplicity. It majorizes \(\log R_2\) locally with equality at the center. This gives the super-mean inequality, and continuity follows from Rouché on isolating circles.

Now
\[
 U=\log |q|+\log R_2-\log|Z|
\]
is superharmonic on the punctured disk. At 0, \(qE_q(w/q)\to w+w^2/2\) locally uniformly, so \(|q|R_2\to2\) and \(U\to\log 2\). At boundary points other than 1 the certificates and continuity give strictly positive lower limits. At 1 the lower limit is at least zero since \(R_2\ge |Z|\). By the minimum principle \(U\ge0\), and by the strong minimum principle \(U>0\). The boundary gap itself was proved in Step 2.

## Reproduction

Run `python3 -IB verify.py` in this folder. Requirements are Python 3.9 or later, a C++17 compiler named `c++` and IEEE binary64 with ordinary rounding. No downloads or input data are used. Compilation uses a temporary directory. The C++ calculation uses the precise flags and arithmetic assumptions in [the small arc note](arc.md). The replay requires all three modified polynomial proposals, two quadrature tests with excessive tail allowances, an incorrect candidate center, altered derivative proposals, a weakened angular cutoff and four Schur controls to be rejected. The full run includes 252 least-zero intervals, 32,768 central and 512 radial boxes, 1,024 derivative boxes, a reciprocal sign test over the exterior and degrees 1 through 255, 122,496 counting boxes and all graph orders from 2 through 79. The full run also checks six Airy root brackets, 63,488 intervals for the graph signs and 58 cells for the transition, including tests that reject an inflated truncation error and omission of higher gaps. The full run also includes the second-zero checks and controls in [the ratio section](ratio/README.md), the 49-cell inversion check and exact graph-law comparisons through degree 200 for 26 orders. [Three additional independent programs](review/README.md) recheck selected inputs separately. The [extension tests](extension/README.md) include two additional planted failures, a second exterior calculation with rational error bounds and the joint power and crossing certificates. The [consecutive-order checks](extension/adjacent/replay.py) certify two integral bounds and the profile extrema, including a tighter cutoff that must fail. Use `--core` for the least-zero computation and quick cross-checks alone.

A separate cross-check uses the connected-component recurrence for \(C_n(q-1)\) and the two moment identities in the graph proof for \(2\le n\le18\). It also checks zero exclusion in those orders by the exact Schur recursion. If \(P\) is real of degree \(d>0\), zero exclusion on the closed disk requires \(|P(0)|>|[q^d]P|\) by the root product. Under this inequality, \(P\) and \(P(0)P-[q^d]P\cdot q^d P(1/q)\) have the same zero count by Rouché whenever the circle is zero-free, and a circle zero for one is also one for the other. Iterate to a constant, removing positive integer content. Three planted failures include a unit-circle zero. The exact recursion here and the rounded backward checks of Step 6 give independent Schur tests at small orders.
