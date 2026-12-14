# The intrinsic distance between two polynomial roots

For the degree-16 polynomial **E16** of [the finite example](evenpaths.md)
put \(\Omega=\{z:|f(z)|<1\}\). There is just one pair of distinct
roots that can be joined inside \(\Omega\). Let \(d_*\) be the
infimum of the lengths of paths joining that pair there. Then
\[
 \boxed{2.0007657729450\ \le d_* \le\ 2.0007657734343.}
\]
In particular \(d_*\) rounds to **2.000765773**. We make no claim
about maximizing this quantity over polynomials. The endpoints of
the displayed interval are rounded outwards. The infimum over
one-dimensional Hausdorff measures of connected sets joining the
roots in \(\Omega\) is the same, by the open-cover argument in
[the finite example](evenpaths.md), Section 3, and the elementary
bound on the measure of a rectifiable path by its length.

The proof uses 582 forbidden points on two different boundary arcs
and an explicit polygonal route of 583 segments. It also gives a
way to certify intrinsic distances in other plane domains. The
calculation needs only Python 3.9+ and the standard library.

~~~sh
python3 -IB evenpaths.py
python3 -IB corridor.py
~~~

## 1. Why every path must visit the crossings in order

Work first in any bounded open plane domain \(U\) in which a closed
path has winding number zero about every point of the complement.
This holds for every component of a polynomial sublevel domain
\(\{|f|<1\}\). A point with nonzero winding would be in a bounded
component of the complement of the path. The maximum principle
puts the closure of that component in the sublevel domain since
the boundary lies in the compact path. The closure meets the path,
so belongs to the same component. Similarities preserve the property.

Take a reference path from \(P\) to \(Q\) strictly increasing in
height. At distinct intermediate heights \(y_j\), in increasing
order, mark points \(b_j=(x_j,y_j)\) outside \(U\). Record on
which side of each point the reference path crosses the horizontal
line, taking \(\sigma_j=1\) for right and \(-1\) for left.

**Crossing lemma.** Every path from \(P\) to \(Q\) in \(U\) visits
the half-rays \(b_j+\sigma_j[0,\infty)\) in the indicated order.
Here real numbers designate horizontal displacements. Extra visits
and reversals are allowed.

To see this, let \(I_j\) be the open interval of \(U\) on that
horizontal line containing the reference crossing, taking its full
connected component there. It lies in the required half-ray, and
both its endpoints are outside \(U\). Any competing path must meet
\(I_j\). Otherwise following it and returning along the reference
path would give a loop crossing the interval exactly once, with
opposite sides just before and after the crossing. Its winding
numbers at the endpoints would differ by one in absolute value.
For example, for endpoints \(a,b\) use the argument of
\((z-a)/(z-b)\), which crosses the negative real axis just once.
This contradicts the domain property.

For \(i<j\) the competing path must meet \(I_i\) before its first
visit to \(I_j\). Otherwise follow it to that visit, move within
\(I_j\) to the reference crossing and finish along the reference
path. The result would miss \(I_i\). First visits exist since
each \(I_j\) is relatively closed in \(U\). This proves the lemma
including the order assertion.

## 2. A lower bound made of linear inequalities

Adjoin \(b_0=P\), \(b_{m+1}=Q\) to the \(m\) marked points. Choose
vectors \(v_0,\ldots,v_m\) such that
\[
 |v_j|\le1,\qquad
        \sigma_j (v_{j-1,x}-v_{j,x})\ge0\quad(1\le j\le m).
\]
For a competing path, take the successive crossing points \(p_j\)
of Section 1, adjoining its endpoints. Its length is at least
\[
 \sum_{j=0}^m v_j\cdot(p_{j+1}-p_j)
 \ \ge\ \sum_{j=0}^m v_j\cdot(b_{j+1}-b_j).
\]
The first inequality follows on each subpath. In the second, collect
terms at \(p_j-b_j\), which has the required horizontal sign. No
optimization theorem or geodesic regularity is needed.

## 3. Coordinates and endpoints

Keep the notation \(s=.006,\ \rho=1-10^{-49},\ \omega^{16}=i\)
and \(Q_s\) of **E16**. In coordinates \(z=\rho\omega s T\) the
domain condition is
\[
               |-1+s^{16}Q_s(T)|<\rho^{-16}.
\]
For readability of the implementation let \(D=10^{12}\) and use
integer pairs \((X,Y)\) for \(T=(X+iY)/D\). The nominal endpoints
in this coordinate grid are
\[
 (-16336190054927,-165864121112033),\qquad
 (-105732214027274,128835075560456).
\]
Write \(\delta=10^{-13}\). The exact test `endpoints` shows that
\(|\,|sT|-1|<\delta\) at these points. On the \(\delta\)-circle
about \(\omega sT\), the linear term in \(z^{16}-1\) dominates
the constant, higher terms and the \(10^{-18}\) bound on the
perturbation in \(F\) from [the finite example](evenpaths.md).
Thus each nominal point lies within \(\delta/s\) in \(T\)
coordinates of a true root, and can be joined to it by the short
straight segment there. Indeed the same expansion bounds \(|F|\)
by less than one throughout each small disc. The discs are disjoint.
The path below places both in the same component, identifying the
pair by the critical-value calculation.

For the lower bound work with nominal endpoints and subtract
\(2\rho\delta\) after converting back to original length. This
is valid by appending the short joining segments at the two ends
of any competing path. For the upper bound we allow the true roots
as the actual endpoints of the polygon, with the corresponding
length allowance added.

## 4. How the certificate is recovered

[The program](corridor.py) reads only the coefficient table from
[evenpaths.py](evenpaths.py) and reconstructs \(Q_s\). An integer
\(M>0\) clears all denominators so that the coefficients of
\(M Q_s((X+iY)/D)\) are Gaussian integers in the variable \(X+iY\).

* **Exterior points.** Take 102 evenly spaced heights in
  \([-1.195,-1.12]\) and 510 in \([-.122,-.051]\), rounding to
  the nearest grid value. On each horizontal line bisect to find
  a point with \(\Re Q_s<-1/D\), next to one not satisfying this
  test. The inequality makes the first point exterior since
  \(1+s^{16}/D>\rho^{-16}\). Only this one-sided test is needed.
  For the first group use left rays, for the second right rays.
* **Proposals.** The routine `string` intersects the intervals of
  permitted slopes from a current vertex and starts a new segment
  when the intersection empties. Applied to the exterior points it
  selects 582 of them. Applied to points offset horizontally toward
  the intended side by a multiple of the squared mesh spacing it
  proposes an interior polygon. The particular offsets, the bisection
  and the choice of active vertices are only ways to find the data.
  The proof uses the explicit checks that follow.
* **Order.** The proposed reference polygon on the nominal endpoints
  increases strictly in height. At each retained exterior point's
  height an integer determinant tests the horizontal side of the
  polygon. The signs are all strict. The chosen points belong to
  the original list in increasing height order.
* **Dual test.** Use the direction of each successive displacement
  between the retained points including the nominal endpoints.
  Round the horizontal component toward zero to a multiple of
  \(10^{-20}\). Take the largest nonnegative multiple of that mesh
  for the vertical component giving norm at most one. Integer square
  roots suffice. Check every norm and turn inequality in Section 2.
  Also sum the lengths of the interior polygon's segments rounded
  up using integer square roots, before allowing endpoint errors.

## 5. Checking the entire route

For each edge \(a+t h\) in grid coordinates, \(0\le t\le1\), expand
\(M Q_s((a+t h)/D)=\sum c_jt^j\) by Horner's rule. Use the sufficient
inequality
\[
                    2\Re Q_s-s^{16}|Q_s|^2>0 .
\]
On each end edge orient \(h\) toward the nominal endpoint and allow
the endpoint to vary by at most 17 grid units in modulus. This
covers the true root since \(D\delta/s<17\). With
\(L=\max(|\Re h|,|\Im h|)>1700\) and
\(N_j=|\Re c_j|+|\Im c_j|\), the change in \(c_j\) has modulus at
most
\[
               R_j=\left\lceil 34jN_j/L\right\rceil .
\]
Indeed only the factor \(h^j\) varies, and
\((1+17/L)^j-1\le34j/L\) for \(0\le j\le16\) by the binomial
expansion. Elsewhere take \(R_j=0\).

For a coefficientwise lower bound subtract \(R_j\) from each
\(\Re c_j\), and add \(R_i R_j+R_i N_j+R_j N_i\) to each
\(\Re(c_i\bar c_j)\) in the squared modulus. These changes are
conservative since \(t\ge0\). After clearing positive denominators,
the resulting degree-32 polynomial is checked by the Bernstein
subdivision test of [the finite example](evenpaths.md). All 583
edges pass in a total of 613 subintervals. This includes the nominal
route used for the crossings.

The output gives outward length bounds in units of \(10^{-13}\)
after scaling and allowing for both endpoints. The program also
rejects a reversed half-ray, an incorrect dual turn and an edge
through an exterior point. The proof is a finite mathematical
argument with exact arithmetic checks, subject to independent review.

## 6. A second arithmetic check

Run `python3 -IB corridor_alt.py`. It uses the same coefficient
table and the same two proposed vertex lists. It reconstructs
the scaled polynomial separately, checks each exterior point by
the original contraction factor and tests the crossings by rational
interpolation. The horizontal components of the exact unit directions
are increasing functions of the slopes measured from the vertical.
Thus slope comparisons give the dual turns directly. Integer square
roots give the corresponding lower and upper length bounds.

For each edge this check independently expands around the midpoint
on the parameter interval \([-1,1]\). It bounds the real and imaginary
parts separately by the sum of absolute nonconstant coefficients,
bisecting if necessary. The test uses 1,095 pieces. It checks the
nominal route with short joins to the two roots and recovers the
same displayed enclosure. The stronger statement about moving the
actual endpoints of the polygon uses the first implementation.
Both calculations rely on the same crossing lemma and the root
estimates of **E16**.
