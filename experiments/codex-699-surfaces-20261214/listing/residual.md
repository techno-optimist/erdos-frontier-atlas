# Recovering the rows on a space curve

This step uses linear algebra, polynomial factorization and the [plane curve routine](curves.md). In particular it needs no algorithm for decomposing a space curve into geometric components.

**Lemma.** Use the middle range and inverse (1) of the [three-coordinate theorem](prism.md). Let \(G,G_1\in\mathbb Q[q,A,z]\) be coprime of bounded degrees and heights \(H^{O(1)}\). Consider desired points where both polynomials vanish. Suppose
\[
      |a|,\ |s-b_0a|\le Y,\qquad
      b_0\in\mathbb Z,\qquad 1\le Y,\quad Y+|b_0|=H^{O(1)}.
\]
For any fixed positive rational \(\eta\) one can list a superset of the corresponding rows in expected
\[
                O_\eta\big(Y^{1/2} H^{\eta+o(1)}\big)
\]
bit operations.

## 1. Every pair of rational functions admits an equation

We may take \(G,G_1\) nonconstant of degrees \(g,h\). Put \(N(L)=\binom{L+3}3\) for \(L\ge0\) and zero otherwise. In the polynomials of degree at most \(L\) subtract the span of all multiples of the two input equations within this degree. The resulting quotient has dimension
\[
      N(L)-N(L-g)-N(L-h)+N(L-g-h)=O_{g,h}(L+1).
\]
Indeed the intersection of the two spaces consists exactly of the multiples of \(GG_1\) within the degree bound. No assertion about the full ideal or its radical is required.

Given any two rational functions \(f_1,f_2\) of bounded degrees and polynomial height, take the monomials \(f_1^i f_2^j,\ i+j\le r\) with a common denominator cleared. Their degrees in the original coordinates are \(O(r)\). The quotient just described therefore supplies a dependence for bounded \(r\), since the number of monomials grows quadratically. Find one by linear algebra. This produces a nonzero polynomial relation of bounded degree and polynomial height holding at all the points where both functions are defined. Polynomial height here and below means \(H^{O(1)}\) for numerators and denominators. With cleared denominators the fixed-size systems give this by minors. Polynomial factors have the same kind of height, for example by the univariate encoding in the listing argument and the elementary coefficient bound from the roots.

## 2. A tilt with finite fibers

Apply Section 1 to \(a,s\) from the inverse formulas. Write \(R(a,s)\) for the relation, with total degree \(r\). A nonzero constant ends the search. For the degree-\(r\) homogeneous part \(R_r\), choose \(b\in\{0,\ldots,r\}\) with \(R_r(1,b_0-b)\ne0\). Such a choice exists by the univariate root bound. Put
\[
                f=s+(b-b_0)a,\qquad P(a,f)=R(a,f+(b_0-b)a).
\]
Then \(|f|\le(r+1)Y\), and \(P\) has **constant nonzero** coefficient at \(a^r\) and total degree \(r\). Each candidate integer \(f\) therefore gives boundedly many \(a,s\) by a univariate equation. Recover the possible rows as in [Section 2 of the first listing algorithm](listing.md). Here and below all candidate values may be checked against the box.

Apply Section 1 again to each pair
\[
             (f,y),\qquad y\in\{a,s,A,B,v\}.
\]
Factor the five resulting equations over \(\mathbb Q\). Any factor involving \(f\) alone supplies boundedly many \(f\) by univariate factorization. For each factor of degree at least two in \(y\), apply the plane curve routine on \(|f|\le (r+1)Y\). Since \(f,y\) are integers, this finds all the relevant first coordinates in the asserted time. Use the finite fibers to recover the rows.

## 3. When every remaining relation is linear

Every uncovered point chooses one factor linear in \(y\) for each of the five equations. Its coefficient at \(y\) is nonzero at the point, since the two coefficients are coprime as polynomials in \(f\). Enumerate all tuples of these choices. Each tuple gives five rational functions of \(f\) with rational coefficients. Discard a tuple if a required positive quantity is identically zero. Substitute into
\[
 P(a,f)=0,\qquad s=f+(b_0-b)a,\qquad
 AB=Hv-1,\qquad aAv^2=d+sB^2 .
\]
If any cleared identity fails as a polynomial, the finitely many roots of its numerator suffice. We need not check that every tuple is realized on the original intersection. Extra rows are allowed.

If a rational function \(N(f)/D(f)\) in a tuple in lowest terms has a nonconstant denominator, take integral coefficients by a common scaling. For integer \(f\) with integral value, \(D(f)\) is a nonzero signed divisor of the nonzero integer \(\operatorname{Res}(N,D)\). This follows from the integral Bézout identity for the resultant. Enumerate the divisors and solve the resulting univariate equations for \(f\). All operand sizes are \(O(\log H)\) bits, so this costs expected \(H^{o(1)}\) time by [the factorization bound](listing.md). This is where the present lemma uses randomness.

It remains to consider polynomial tuples satisfying every identity. The polynomial \(a(f)\) has degree at most one. Otherwise the term with \(a^r\) in \(P\) has strictly greater degree after substitution than every other term, by total degree and the nonzero constant leading coefficient. Thus \(s\) also has degree at most one. If \(v\) is constant, take its row. If \(A\) is constant, first discard a value outside \(Z/4\le A\le 2Z\). A positive integral value forces \(Hv\equiv1\pmod A\). There are boundedly many candidates since \(A\gg H^\alpha\) and \(V=H^x\) with \(\alpha>x\) uniformly in (2) of the three-coordinate theorem. Indeed \(b\le 2x_0+c+\tfrac35(1-3x_0-c-\lambda)+O(1/\log H)<.58\) for large enough \(H\), so \(\alpha-x=1-b>.42\). One may use direct search on failure of the box test \(Z/4\ge V\), which can occur only for bounded \(H\).

Finally if \(A,v\) are both nonconstant, the first product identity gives
\(\deg v=\deg A+\deg B\). The second gives
\[
              \deg s=\deg a+3\deg A\ge3,
\]
since its left side has positive degree. This contradicts the degree bound on \(s\). This exhausts the tuples and proves the lemma.
