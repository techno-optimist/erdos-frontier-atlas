# A disk cover of total radius below 2.1395

Research draft for [Erdős problem 509](https://www.erdosproblems.com/509),
14 December 2026. The proposed theorem uses two computer checks of
one geometric estimate. Both use exact integer certificates. A
[shorter argument without a computer](quadratic.md) gives 2.18.

**Theorem.** For any monic complex polynomial \(P\) of degree \(n\ge1\),
at most \(n\) closed disks cover \(\{|P|\le1\}\) with sum of radii
strictly less than
\[
 C=\left(\frac{\pi\sqrt e}{2\beta}\right)^{1/4}
   =2.13949936\ldots<2.1395,\qquad \beta=\frac{1236}{10000}.
\]
The corresponding finite-cover content of every compact plane set
is at most \(C\) times its logarithmic capacity.

The conjectural constant is 2. Pommerenke's
[Satz 3](https://doi.org/10.1007/BF01360168) gives 2.59. Cooke's
[forced connectivity supplement](https://github.com/kmcooke22/Erdos-509/blob/7ed277ac2/Erdos509_Forced_Connectivity_2172_Reproducibility.zip)
reports 2.172 by a different method. We use neither estimate. This
draft has no external review, and no claim of priority is intended.

## 1. Why a cubic suffices

For a compact plane set \(K\), let \(H(K)\) denote the infimum
of the total radii of finite disk covers. For a monic cubic \(p\) set
\[
 h_p(s)=H(\{|p|\le s\}),\qquad
 D_p(T)=\int_0^\infty(T-h_p(s))_+\,ds.
\]
Our finite lemma is
\[
 D_p(T)\ \ge\ \beta T^4\qquad(T\ge0).                         \tag{1}
\]
For comparison the best possible coefficient is at most \(1/8\),
attained by the monic Chebyshev polynomial of the second kind on
a suitably scaled real interval. See [the collinear calculation](quadratic.md).

Indeed suppose \(H>0\) is a lower bound for the cost of any cover
of \(\{|P|\le1\}\) by at most \(n\) disks. Put \(g=n^{-1}\log|P|\),
\(K_t=\{g\le t\}\). Write \(\Gamma_t=\partial K_t\) at regular levels.
By the disk collapse and layer cake argument in
[Section 1 of the quadratic proof](quadratic.md), since the number
of curves is at most \(n\),
\[
 \int_{\Gamma_t}|p|\,ds\ \ge\ 4D_p(H)\ \ge\ 4\beta H^4
\]
for every monic cubic \(p\). The flux \(\int_{\Gamma_t}|\nabla g|\,ds\)
equals \(2\pi\). Cauchy–Schwarz and level differentiation now give
\[
 2\pi\frac{d}{dt}\int_{K_t}|p|^2\,dA \ \ge\ 16\beta^2 H^8.
\]
As in [Section 3](quadratic.md), integrate to \(t=1/8\), then
apply [Ransford's Theorem 1.1](https://arxiv.org/pdf/2610.24702#page=2)
with degree 4 and logarithmic capacity \(e^{1/8}\). This gives
\[
 \frac{\beta^2 H^8}{\pi}
  <\min_{p}\int_{K_{1/8}} |p|^2\,dA \le \frac{\pi e}{4}.
\]
This proves the theorem given (1), including strictness from the
initial area norm. The last decimal inequality follows by taking
eighth powers and using \(\pi<355/113\), \(e<2.718282\), obtained for
example by Machin's formula and the exponential series. The extension
to compact sets follows by monic Chebyshev approximation as in the
quadratic proof.

## 2. Two parameters and two tails

If all three roots coincide, \(h_p(s)=s^{1/3}\) and the coefficient
in (1) is \(1/4\). Otherwise send a farthest pair to \(-1,1\)
by a similarity and adjust the leading term back to one.
A length scale \(\ell\) contributes \(\ell^3\) to the scale of
levels and \(\ell^4\) to that of \(D_p\). Reflections preserve the
claim. We therefore need only
\[
 p(z)=(z^2-1)(z-b),\quad b=x+iy,\quad
 0\le x\le1,\quad 0\le y\le2,\quad (1+x)^2+y^2\le4 .
 \tag{2}
\]

We will use the equivalent inverse integral
\[
 D_p(T)=\int_0^T j_p(R)\,dR,\qquad
 j_p(R)=|\{s\ge0:h_p(s)<R\}|.
 \tag{3}
\]
This is Tonelli's theorem, and \(j_p\) is nondecreasing.
The lengths are finite because the sublevels eventually contain
every fixed disk. A certificate \(h_p(s')\le r\) for \(0<s'<s\)
gives \(j_p(R)\ge s\) for all \(R>r\). Strict inequality at the
knot itself is immaterial.

For \(T\le1/4\), at least one of \(|z\pm1|\) is at least one,
so the sublevel is contained in three disks of radius \(\sqrt s\)
at the roots. Thus \(j_p(R)\ge R^2/9\), giving
\(D_p(T)\ge T^3/27\ge\beta T^4\).

For \(R\ge3\), since \(|b|^2\le3\),
\[
 p(z+b/3)=z^3-(1+b^2/3)z+2b^3/27-2b/3
\]
has linear and constant coefficients of moduli at most 2.
A disk centered at \(b/3\) gives \(j_p(R)\ge R^3-2R-2\)
by taking radii tending up to \(R\). This is at least
\(4\beta R^3\) for \(R\ge3\). Hence validity at \(T=3\)
implies the rest of the upper tail by integration.

## 3. Certificates on boxes

The checker [cubic.cpp](cubic.cpp) covers the parameter domain (2)
by recursively bisecting both coordinates of a square box at once.
Start with \([0,1]\times[0,1]\) and \([0,1]\times[1,2]\).
Skip only boxes whose *lower left* corner already violates the last
constraint in (2). Accept a remaining box only after proving (1)
for \(1/4\le T\le3\) uniformly in **the entire box**. A failure
to resolve a box at depth 11 aborts the proof.

Each proposed cover has one to three rational disks. The checker
requires each fixed root to be strictly inside one of the disks.
It requires all four corners of the box of possible \(b\)'s to
be strictly inside a common disk. Hence all roots are covered, even
for repeated roots. Let \(r\) be the total radius. If the checker
certifies \(|p|\ge s>0\) on every proposed circle then \(h_p(s')\le r\)
for \(0<s'<s\). Indeed every component of the open sublevel at \(s\)
contains a zero, by the minimum principle. It cannot cross a circle
at which the modulus is at least \(s\). This argument allows overlaps.

Sort the certified \((r,s)\) by \(r\), inserting the two sentinels
\((1/4,0),(3,0)\). On each open interval of the resulting radius mesh
use the largest height from knots to its left, or zero if none.
This is a lower step function for \(j_p\). Integrate from zero
and compare to \(\beta T^4\) at **every knot** in \([1/4,3]\).
Between knots the integrated step function is affine and \(T^4\)
is convex, so this suffices. Individual radii have denominator
\(W=2^{17}\), heights have denominator \(W^3\), and integral
comparisons use denominator \(10000 W^4\). Square roots for the
heights are integer roots verified by squaring on both sides.

The routine `Proposal` samples cubic inverse branches at the box
center, follows them by a nearest permutation, groups them by
monodromy and tries enclosing circles. This entire calculation is
heuristic. Only the rounded disk centers and radii reach the certificate
check. No branch choice, floating-point comparison, continuity of
the roots, or floating-point root residual is a premise of (1).
The two modes below use the same proposal and step integral but
different proofs for the circle bounds. Their accepted box partitions
need not agree.

## 4. First circle bound by interpolation

Here all coordinates, including \(z,c,r,b,\pm1\), are expressed
in grid units, multiplying ordinary lengths by \(W\).
The polynomial becomes \((z^2-W^2)(z-b)\), scaled by \(W^3\).
On \(z=c+r e^{i\theta}\) its four coefficients in \(e^{i\theta}\) are
\[
 (c^2-W^2)(c-b),\quad r(3c^2-W^2-2cb),\quad
 r^2(3c-b),\quad r^3.
\]
Let \(m_j\) bound their absolute values uniformly over the box,
using absolute real part plus absolute imaginary part at corners.
For the first coefficient the two factors are bounded separately.
The second derivative of the squared modulus is bounded in absolute
value by \(2B\), where
\[
 B=\sum_{i<j}(j-i)^2m_i m_j .
\]
Indeed the diagonal terms are constant and each conjugate pair
produces the indicated frequency.

Sample on a quadrant with \(t=i/N,\ i=0,\ldots,N-1\) using
\[
 e^{i\theta}=(1-t^2+2it)/(1+t^2)
\]
and rotate through four quadrants. The maximum angular step is
at most \(2/N\) by differentiation. The rational offsets are truncated
towards zero on the grid. Subtracting one grid unit from each
coordinate distance to a root or its box, with floor at zero, gives
safe lower bounds on the absolute coordinate differences. Multiply
the three resulting squared distance lower bounds. If their least
product is \(U\), linear interpolation gives the uniform squared
modulus bound \(U-\lceil B/N^2\rceil\), since the interpolation
loss on a step of length \(h\) is at most \(2Bh^2/8\).
A nonpositive lower bound supplies only height zero.

## 5. Second circle bound by Bernstein coefficients

This mode treats every angle by a polynomial inequality. Use the
same grid units. Rotate the offset to one of \(R=r,ir,-r,-ir\).
On the \(j\)-th subarc of a quadrant put \(t=(j+u)/m\) with
\(0\le u\le1\), and \(z=c+R(1+it)/(1-it)\). For one root \(a\)
define
\[
 A=m(c-a+R)+ji(R-c+a),\quad B=A+i(R-c+a).
\]
Then
\[
 |z-a|^2=
 \frac{|(1-u)A+uB|^2}{m^2+(j+u)^2}.
\]
In the basis \(((1-u)^2,2u(1-u),u^2)\), the numerator coefficients
are \(|A|^2,\Re(A\bar B),|B|^2\) and the denominator coefficients
are
\[
 D_0=m^2+j^2,\quad D_1=m^2+j(j+1),\quad D_2=m^2+(j+1)^2 .
\]
For the moving root each numerator coefficient is
\(D_i |a|^2\) plus an affine function in the two coordinates.
On a box of side \(h\), bilinear interpolation has excess at most
\(D_i h^2/2\), by summing the two one-dimensional interpolation
errors. Therefore the least corner value minus that rounded-up
excess gives a lower bound for each coefficient. If any of these
lower bounds is nonpositive, the checker can discard the proposal.

Round the nonnegative numerator coefficients down after division by
\(Q=64m^2\). Incorporate the factor 2 into each middle coefficient
above and below, then convolve the three arrays on each side, obtaining
seven coefficients \(P_k,D'_k\) on the basis
\((1-u)^{6-k}u^k\). These basis functions are nonnegative and the
denominator coefficients are positive. A lower bound for the squared
modulus throughout the subarc is therefore
\[
 Q^3\min_{0\le k\le6}\lfloor P_k/D'_k\rfloor .
\]
Taking the minimum over all subarcs and rounding the square root
down certifies a height.

## 6. Arithmetic ranges and replay

The trusted checks use signed 64-bit and 128-bit integers.
All disk centers have both coordinates of modulus at most \(2W\)
and radii at most \(3W\). In the first method one may use
\(m_j\le219W^3\), so \(B\le20\cdot219^2 W^6<2^{123}\).
The three squared sample distances are bounded by
\(61W^2,61W^2,85W^2\) respectively. In the second method each
numerator coefficient has modulus at most \(162 m^2W^2\)
by Cauchy–Schwarz and \(|z-a|<9W\). Here \(m\le24\).
Products in the threefold convolution use 128 bits.
In particular \(P_k\le20(162 W^2/64)^3<2^{112}\),
\(m^6\le D'_k\le160m^6\), and
the restored quotient admits a sharper bound. In fact each numerator coefficient is at most
\(81 W^2\) times its corresponding denominator coefficient
by Cauchy–Schwarz on the endpoints and
\(|c|+|a|+r\le(2\sqrt2+\sqrt5+3)W<8.1W\).
For the middle coefficient use
\(\sqrt{D_0D_2}/D_1=\sqrt{1+m^2/D_1^2}\le\sqrt{1+1/64}\)
since \(m\ge8\). Thus the product is at most \(81^3 W^6<2^{122}\).
Heights are capped at \(32W^3\). The final integral times
10000 is at most \(960000 W^4\). All 128-bit products begin
with a promoted factor.

From this directory run the following with a C++17 compiler
supporting `__int128_t`.

~~~sh
c++ -std=c++17 -O3 cubic.cpp -o /tmp/atlas-cubic509
/tmp/atlas-cubic509
/tmp/atlas-cubic509 --bernstein
~~~

The controls check a root on the proposed boundary, a missed box
corner, a valid large disk and two artificial lists of knots.
In the negative list both end inequalities pass but an interior
one fails. A successful proof run ends with `PASS`, the mode name,
the box count and `beta = 1236/10000`. Counts may vary with proposal
arithmetic. An unresolved box is a failure to certify, never evidence
against the theorem.
