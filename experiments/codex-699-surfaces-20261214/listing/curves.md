# Listing lattice points by Taylor expansion and reduction

Let \(F(x,y)\) be an irreducible polynomial over the rationals, with
integer coefficients, bounded total degree \(D\) and \(m=\deg_y F\ge1\).
Given an integer \(W\ge1\), and a scale \(H\ge2\) such that both the
coefficient height \(C\) and \(W\) are \(H^{O(1)}\), one can list all
integral solutions with \(|x|\le W\) in deterministic
\[
          O_\eta\big(W^{1/m}H^\eta(\log H)^{O(1)}\big)
\]
bit operations for each fixed rational \(\eta>0\). Degrees, height
exponents and \(\eta\) may affect the constants. In particular no
factorization of integers is needed.

We give this variant of the [rectangular determinant argument](../adic.md)
to make its auxiliary polynomials computable. Use [lattice reduction,
factorization of polynomials and arithmetic with algebraic numbers](listing.md)
as in Section 1 there. The argument only uses the deterministic parts of
those conventions. As usual, if a rational polynomial system has
finitely many solutions and bounded degrees, the integer solutions can
be found by resultants and univariate polynomial factorization.

## 1. Disks of analyticity

Mark the real parts of all complex zeros of the product of the leading
coefficient in \(y\) with \(\operatorname{Res}_y(F,F_y)\), a nonzero
polynomial. Add \(-W,W\) to the marks. These are boundedly many
real algebraic numbers. For each mark add its floor and ceiling as
integer cuts, retaining only cuts in \([-W,W]\). Solve the fibers
at all integers within distance two of a cut separately. No fiber
vanishes identically, since \(F\) is irreducible and \(m\ge1\).

Between successive cuts split the remaining interval according to the
nearer endpoint and dyadic distance from that endpoint. Thus it is
covered by \(O(\log(2W))\) rational intervals of length at most \(h\),
with \(h\ge1\) a power of two, throughout which all marks are at
distance at least \(h\). Indeed the distances to the nearer endpoint
can be grouped in \([h,2h]\), and a gap with interior integers left to treat cannot contain
a mark strictly between its bounding cuts. Such a mark would force
the gap to have length one. Endpoints or repeated solutions may be retained
more than once.

For any center \(b\) in such an interval the closed complex disk of
radius \(h/2\) about \(b\) avoids the marked zeros. All \(m\) roots
are holomorphic branches in a neighborhood of the disk by simple-root
continuation and simple connectivity. The leading coefficient has
modulus at least \(2^{-D}\) there by factorization and its integral
leading term. Also \(|x|\le3W\), so every branch has modulus at most
\[
                   Y=1+2^D C(D+1)(3W)^D
\]
by the usual root bound.

## 2. A rational matrix for an unknown set of points

Choose a positive integer \(k\) as in Section 3 below, set \(N=km\),
and take the columns \(x^i y^j\) for \(0\le i<k,\ 0\le j<m\).
Use bounds \(M_{ij}=(3W)^i Y^j\). Divide each interval into
\(q=\lceil8W^{1/m}H^\eta\rceil\) equal parts. In one part take its
midpoint \(b\) and use \(x=b+(h/q)T\). Then \(|T|\le1\) throughout
the part. Work separately with every branch that is real at \(b\).
These account for all real points, since distinct branches never
meet in the disk and conjugation preserves the equation.

Set \(\rho=2/q\). For a column on this branch its Taylor coefficients
in \(T\) have modulus at most \(M_{ij}\rho^t\) at index \(t\) by
Cauchy's estimate. Compute the coefficients through index \(N-1\)
to absolute errors at most \(M_{ij}\rho^N\) each, using rational
approximations. This requires polynomially many operations in the bit
length for fixed \(k,D\). In fact the root at \(b\) is algebraic of
bounded degree. Expand \(F\) successively, dividing at each step by
the nonzero derivative \(F_y\). This exact arithmetic uses only
boundedly many algebraic operations with heights \(H^{O(1)}\), then
\(O(\log H)\) bits of absolute precision suffice.

Form the \(2N\)-by-\(N\) rational matrix \(C_*\) whose first \(N\)
rows are these coefficients and whose last \(N\) rows are diagonal
with entries \(M_{ij}\rho^N\). It has full column rank. At any
point of this part on the chosen branch, the vector of monomial
values is a row combination of \(C_*\). The first \(N\) coefficients
of the combination are \(1,T,\ldots,T^{N-1}\). The remaining ones
have modulus at most \(N+2\) by the rounding errors and the geometric
tail. So its Euclidean norm is below \(2\sqrt N(N+2)\).

Any nonzero integer vector \(w\) with
\[
         \|C_* w\|_2<\frac1{2\sqrt N(N+2)}
\]
gives a polynomial vanishing at all integral points on this part by
integrality. This polynomial has \(y\)-degree below \(m\), so is
coprime to \(F\). Solve the two equations and retain points satisfying
the original problem. This also works on empty parts.

## 3. Choosing the dimension

Every maximal minor has absolute value at most
\[
       N!2^N\rho^{N(N-1)/2}\prod_{i,j} M_{ij}.
\]
Indeed extract the column bounds and a power of \(\rho\) from each
row, using index \(N\) on the diagonal rows. The remaining entries
are at most two in modulus. By Cauchy–Binet the column lattice has
covolume at most \(2^N\) times this bound. LLL therefore ensures
a vector as above whenever
\[
  2^{(N-1)/4}
   \left(4^N N!\rho^{N(N-1)/2}(3W)^{N(k-1)/2}Y^{N(m-1)/2}\right)^{1/N}
               < \frac1{2\sqrt N(N+2)} .
\]
The powers of \(W\) outside \(Y\) cancel or improve the estimate
since \(\rho\le W^{-1/m} H^{-\eta}\). The resulting gain
\(H^{-\eta(N-1)/2}\) dominates \(Y^{(m-1)/2}\) for sufficiently
large fixed \(k\) and then sufficiently large \(H\).

Try increasing \(k\) up to \(\lfloor\log_2 H\rfloor\), testing the
display by raising to a common integer power. If none pass, simply
enumerate \(x\). This fallback is needed only for bounded \(H\), and
the selected \(k\) is uniformly bounded. The number of parts and
branches proves the stated complexity, including sorting the answers.
