# Listing all cubic exceptions in expected time \(O(X^{14/79})\)

**Proposition.** On input an integer \(X\ge 8\), a Las Vegas algorithm outputs all pairs
\[
 n\le X,\qquad 4\le j\le n/2,\qquad
 \gcd\left(\binom n3,\binom nj\right)\ \text{a power of two}
\]
in expected \(O(X^{14/79})\) bit operations. The expectation is over the algorithm's random bits for each input. The enumeration is exact. This is a complexity result, with large constants. It gives no new finite exclusion.

We use the [two determinants and their notation](../README.md), including the [mixed projection](../weighted.md). We explain how to compute the auxiliary equations without knowing any of the sought points. The two-adic determinant uses a dual lattice. For the twelve-column determinant a change of parameter makes the approximation polynomial, so another small lattice suffices.

## 1. Computational conventions

Within a cell, integer heights \(H^{O(1)}\), and rational heights with this bound on numerator and denominator, give \(O(\log H)\) bits. Degrees, matrix sizes and constants in such bounds can be large but will be bounded independently of the input. A subpower cost means expected \(H^{o(1)}\) bit operations, uniformly for operands of these sizes. Use fresh independent bits on each invocation.

* For integer factorization we use [Lenstra and Pomerance, Algorithm 10.4, Theorems 10.3 and 10.5, and §12](https://www.cs.umd.edu/~gasarch/TOPICS/factoring/rigorous.pdf). They give complete prime factorization of \(m\) in expected time \(\exp((1+o(1))\sqrt{\log m\log\log m})\). The threshold in Theorem 10.3 is effective. Algorithm 10.4 uses a primality test and repeats the search for a nontrivial split until successful. Thus complete factorization and listing all divisors cost subpower time, using the usual divisor bound. Likewise \(C^{\omega(m)}=H^{o(1)}\) for any fixed \(C\).
* We use [Lenstra, Lenstra and Lovász, §§1–3, especially (1.9)](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Lovasz/LovaszLenstraLenstrafactor.pdf) for polynomial-time lattice reduction and factoring univariate polynomials over the rationals. On a rational rank-\(N\) lattice of covolume \(D\) in its span, reduction finds a nonzero vector of norm at most \(2^{(N-1)/4}D^{1/N}\), by clearing denominators first. We track the basis operations to recover its integer coordinates in the original basis. The usual Gram–Schmidt proof works in an ambient space of any dimension at least \(N\). Integer lattice bases, intersections defined by linear congruences, and dual bases in full rank use Hermite form or repeated extended gcd and rational linear algebra.
* In bounded degree we can factor a bivariate polynomial over \(\mathbb Q\) by substituting \(Y=X^{d+1}\) for total degree \(d\), factoring in one variable and trying all subproducts, up to scalar. Every genuine factor is recoverable from its distinct encoded monomials, and we check exact divisibility after decoding. We solve coprime plane equations by resultants and univariate factorization, keeping only the integer solutions in the box. In particular at least one specialized equation is nonzero on each candidate fiber. All these operations cost \((\log H)^{O(1)}\) bits of work. In bounded degree this also applies to isolating real roots, using squarefree parts, Sturm counts and bisection. The separation bound \(H^{-O(1)}\) follows from the nonzero integer discriminant and the polynomial root bound. One can approximate complex roots to \(O(\log H)\) bits by isolating their real and imaginary coordinates. For instance the two real polynomial equations obtained by setting real and imaginary parts to zero have finitely many solutions even over \(\mathbb C\), since after changing variables they constrain a root and its conjugate separately. Use resultants and pair the coordinates by exact algebraic arithmetic in bounded degree.
* Roots modulo a prime \(p\) of a nonzero polynomial of bounded degree cost expected \((\log p)^{O(1)}\) operations. Intersect with \(T^p-T\) by gcd and modular powering. For odd \(p\), split a product of distinct linear factors \(g\) using \(\gcd(g,h^{(p-1)/2}-1)\) for uniform random \(h\bmod g\). Values of \(h\) at the roots are independent uniform residues by CRT, so any chosen two roots separate with probability at least \(4/9\). Recurse, handling \(p=2\) directly.

## 2. An effective schedule

For an odd row or \(2\parallel n\) use the elementary exclusions in the cubic reduction, with a constant brute-force check. The remaining finitely many small valuations \(h<5\) have bounded \(n\) by \(v^3<27H\) in that reduction. For \(h\ge5\) take the reduced convention and the dyadic boxes of the counting proof. In particular \(H=g2^{h-1}\), \(g,d\in\{1,3\}\), \(n=2Hv\), \(v,a,B,s\) have respective dyadic lower endpoints \(V,U,K,S\), and \(Z=HV/K\). The scale exponents are
\[
 x=\log_H V,\qquad u=\log_H U,\qquad b=\log_H K,\qquad
 \alpha=1+x-b,\qquad \Delta=b-2x-u .
\]
The explicit identities used below are
\[
 AB=Hv-1,\quad L=H-j/v=B\ell,\quad
 aAv^2=d+B^2s,\quad aA^3=d\ell^2+sH^2,
 \quad dH^2=dB^2\ell^2+aA(2AB+1).
\]

Use constants
\[
         x_* = 0.2151,\qquad u_* = 0.0925,\qquad r=0.215,
         \qquad \eta=10^{-5}.
\]
The slight decrease of the first cutoff compared with \(14/65\) reserves room for subpower running times. At a given \(H\), if \(X/(2H)\le H^{x_*}\), simply list all \(v\) in that range. Otherwise directly list all shells with \(V<H^{x_*}\). For the others try all necessary dyadic boxes, of which there are \((\log H)^{O(1)}\). We can restrict the endpoints to \([1,8H^2]\) and require
\[
 4K\ge UV^2,\qquad U^2 S V^3\le 8H,\qquad
 \frac{UHV^3}{128K^3}\le S\le\frac{16UHV^3}{K^3}.
\]
These follow from \(av^2<2B,\ a^2sv^3<8H,\ Z/4\le A\le2Z\) and \(sB^2\le aAv^2\le4sB^2\). The filters enforce the scale estimates even for empty boxes. Decisions comparing the scale exponents use only rational linear inequalities in logarithms, hence integer power comparisons after clearing denominators.

If \(u+(x-x_*)/2\le u_*\), use the two-adic construction in §§3–5. Its exponent before the two lattice margins is
\[
 u+\alpha/8+\max(x,1-3x-2u)/6\le0.2149+O(1/\log H).
\]
Indeed the two linear branches increase in \(u\) and decrease in \(x\) after substituting the boundary value for \(u\), as in the counting proof.

Otherwise use §§6–7. If \(SU\le H^r\), simply enumerate \(s,a\). In all uses of a specified \(s,a\), the value of \(A\) is within \(12/(UV^2)\) above \((H^2s/a)^{1/3}\). Indeed \(\ell/A=L/(Hv-1)\le2/V\), so the difference of cubes is at most \(12A^2/(UV^2)\). Try the bounded number of integers in this interval by rational cube tests. Recover \(\ell\ge0\) by its square, \(B\) as the positive root of the last displayed surface equation with \(A,\ell\) fixed, and then \(v,j\). Retain integral values satisfying the box and original relations.

For \(SU>H^r\) the same estimates as the [varying-denominator argument](../rational.md) give
\[
 u\le0.1397+O(1/\log H),\qquad
 S\ll H^{0.1697},\qquad
 -4x+5u-2\Delta\le-0.1619+O(1/\log H).
\]
The seven determinant exponents
\[
 36-96x-36u-i(1+x)-(96-i)\Delta-r(66-12i+i^2),\quad 0\le i\le6
\]
are maximized up to \(O(1/\log H)\) at \((x_*,u_*,0)\), because the lower bound on \(u\) decreases no faster than half the increase in \(x\). There the maximum is \(-0.0099\) at \(i=3\).

## 3. An equation from a lattice of possible rows

Suppose every sought integral row \(\mathbf z\) of \(N\) monomials lies in a known full-rank lattice \(\Lambda\subseteq\mathbb Z^N\), and \(|z_i|\le M_i\) for explicit positive rational \(M_i\). Work in the scaled dual
\[
 \Gamma=\operatorname{diag}(M_i)\Lambda^*,\qquad
 \operatorname{covol}(\Gamma)=\frac{\prod_i M_i}{[\mathbb Z^N:\Lambda]} .
\]
If this ratio is below \(2^{-N^2}N^{-N}\), reduction gives a nonzero \(\operatorname{diag}(M_i)\mathbf w\) of norm below \(1/\sqrt N\). Then \(\mathbf w\cdot\mathbf z\) is an integer of modulus less than one. Clearing denominators gives an auxiliary polynomial valid simultaneously for all these rows. No witness row is needed.

We construct \(\Lambda\) using truncated local expansions. If the variables of the expansion are divisible by \(p^{e_1},\ldots,p^{e_j}\), with positive \(e_i\), the multi-index \(I\) has weight \(w_I=\sum e_i I_i\). Take an integer precision \(P\) greater than the \(N\)-th smallest weight, counting multi-indices separately. Include as generators
\[
        p^{w_I}\mathbf c_I\quad(w_I<P),\qquad p^P\mathbb Z^N ,
\]
where \(\mathbf c_I\) is the coefficient vector of the unscaled expansion, reduced modulo \(p^P\). This contains every evaluation row by reduction modulo \(p^P\). All maximal minors of the generator array are divisible by \(p^J\), where \(J\) is the sum of the \(N\) smallest weights. Thus the index is at least \(p^J\) by the gcd-of-minors formula. In the applications below the number of retained terms is bounded for fixed \(N\).

### Listing a plane curve in a rectangle

Let \(F(x,y)\) be irreducible over \(\mathbb Q\), integral of bounded degree and height \(H^{O(1)}\), and let \(m=\deg_y F\ge1\). With integer bounds \(1\le W,Y\le H^{O(1)}\) we can list all integral points with \(|x|\le W,\ |y|\le Y\) in expected
\[
                      O\big(W^{1/m}H^\eta(\log H)^{O(1)}\big)
\]
bit operations, with constants allowed to depend on the fixed degree and height exponents and \(\eta\).

First solve \(F=F_y=0\), a coprime pair. Starting above \(P_0=\lceil W^{1/m}H^\eta\rceil\), take distinct primes until their product exceeds an explicit bound for \(|F_y|\) on the box, using the sum of absolute monomial bounds. Thus each remaining point is nonsingular in \(y\) for at least one prime. Boundedly many primes suffice since \(P_0\ge H^\eta\). Search successive doubled intervals by sieving, at total cost \(P_0(\log H)^{O(1)}\) by Bertrand's postulate. Even sequentially one can list and sort all proper multiples up to each bound for this cost.

For each \(x_0\bmod p\), enumerate all roots \(y_0\bmod p\) with \(F_y(x_0,y_0)\ne0\bmod p\). If the specialized polynomial is zero modulo \(p\), there are no such roots. Lift at \(x=x_0\) by Hensel, and expand \(y\) in \(x-x_0\). The unit derivative determines each next coefficient by linear division in the residue ring. This gives all needed evaluations on the class since a root in the prescribed residue class is unique at every precision.

Use \(x^i y^j\) for \(0\le i<k,\ 0\le j<m\), \(N=km\), with \(M_{ij}=W^iY^j\). The one-variable construction with precision \(N\) gives \(J=N(N-1)/2\). Its ratio is at most
\[
            W^{N(k-1)/2}Y^{N(m-1)/2}p^{-N(N-1)/2}.
\]
Since \(p\ge W^{1/m}H^\eta\), the \(W\)-power cancels or improves the estimate, and taking \(k\) sufficiently large makes the ratio small enough. The constructed equation has \(y\)-degree less than \(m\), hence is coprime to \(F\). Solve the pair by resultants. There are boundedly many points per class.

To avoid relying on an unspecified threshold, test the ratio with \(P_0\) in place of \(p\) for \(k=1,2,\ldots,\lfloor\log_2 H\rfloor\). If none work, enumerate \(x\) in the box and solve the fibers. The preceding inequality proves a uniform constant upper bound on the chosen \(k\) and rules out this fallback for all sufficiently large \(H\).

## 4. Constructing the two-adic auxiliary surface

For each \(a\) in the box skip odd \(\nu_2(a)\), and take \(t=\nu_2(a)/2,\ a'=a/2^{2t},\ l=\ell/2^t,\ H'=H/2^t\) as in the [congruence surface argument](../adic.md). We require even integral \(H'\) and odd \(A,B,l\), as proved there. Put \(c_0=1-b-\log_H(2^t)\), and
\[
              m=\left\lceil\log_2(Z^{1/8}H^\eta)\right\rceil .
\]
For each odd \(l_0\bmod 2^m\) use coordinates \(l-l_0,z\), with \(z=AB+1=Hv\). At the center \((l,z)=(l_0,0)\) the equation
\[
        dB^3l^2+a'(z-1)(2z-1)-d(H')^2 B=0
\]
has the simple odd root \(B=1\bmod 2\). This works in every class, even an empty one. Lift at the center and compute the truncated series for \(B\) by total degree in the two coordinates using the odd derivative, then \(A=(z-1)/B\). After evaluation the series gives the actual odd root at each requested precision, by uniqueness modulo successive powers of two.

For a trial positive integer \(T\), take the columns
\[
       A^i B^j l^k,\qquad \alpha i+bj+c_0 k\le T,\qquad j<2\ \text{or}\ k<2.
\]
Use the monomial bounds from \(2Z,2K,H/(K2^t)\) respectively. For \(N\) columns the multi-index weights in §3 are \(mi+(h-1)j\). Compute their \(N\) smallest values, for instance in \(0\le i,j<N\), and take precision \(P=1+N(m+h)\). The number of series terms is bounded for bounded \(T\), because \(m,h-1\asymp\log H\). Test the ratio in §3 with index lower bound \(2^J\). As before try \(T\) through \(\lfloor\log_2 H\rfloor\) and enumerate the shell directly if none succeed or a weight is nonpositive.

For clarity, the successful \(T\) is uniformly bounded. By §2 the weights are bounded above and bounded away from zero for sufficiently large \(H\). With \(D_0=2(b+c_0)/(\alpha b c_0)\) the layer counts in the congruence proof give
\[
 N=D_0 T^2/2+O(T),\qquad
 \log_H\prod M_i=\tfrac{2\sqrt{2/D_0}}3N^{3/2}+O(N).
\]
For any small fixed \(\eta_0>0\) and sufficiently large \(H\),
\[
 J\log_H2\ \ge\
 \tfrac23\sqrt{2(\alpha/8+\eta)(1-\eta_0)}\,N^{3/2}-O_\eta(N).
\]
The leading coefficient separates uniformly because \(1/D_0\le\alpha/8\) and we may take \(\eta_0\) sufficiently small. Fixing a large enough \(T\) first makes the ratio a negative power of \(H\), then the stricter test in §3 holds eventually. All tests are exact rational or integer comparisons. Neither the eventual threshold nor an asymptotic constant is needed as algorithm input.

The resulting nonzero polynomial \(G(A,B,l)\) does not vanish identically on the irreducible surface, by the leading monomial \(B^2l^2\) with \(l\) first. Obtain a nonzero plane equation by clearing denominators after the substitutions
\[
       A=\frac{d(H^2-L^2)}{a(2Hv-1)},\qquad B=\frac{Hv-1}{A},
       \qquad l=\frac{L}{2^tB}.
\]
These substitutions are birational on the surface, with inverse \(v=(AB+1)/H,\ L=2^t B l\). The denominators do not vanish at a desired point. Thus we have boundedly many rationally irreducible plane curves after factoring, each of bounded degree and height \(H^{O(1)}\).

## 5. Effective use of the mixed projection

Here are explicit instructions for finding the points on the preceding curves. No normalization of an algebraic curve needs to be computed. We only use the proof of the [mixed projection proposition](../weighted.md) to guarantee that the following finite list of tests is exhaustive.

A vertical component gives boundedly many possible \(v\) by univariate factorization. For a nonvertical irreducible \(F(v,L)\in\mathbb Q[v,L]\), solve \(F=F_L=0\) first. If \(F\) is geometrically reducible, every rational point is in this list, since the conjugate factors are transitive and must all vanish there. Thus for completeness on the remaining points we may assume absolute irreducibility. Write \(d_F\) for the total degree.

* Check the three substitutions \(v=1/H,\ L=0,H,-H\) and the two substitutions \(v=1/(2H),\ L=H,-H\). If any gives a nonzero value, use the fixed integer from the [three-divisor argument](../three.md) or §1 of the mixed projection. For integral \(F\) we may multiply by \(H^{d_F}\) or \((2H)^{d_F}\) respectively. Factor this nonzero integer, enumerate its positive divisors \(b'\ge V/12\) for the first group or \(b'\ge V^2/9\) for the second, and solve \(Hv\equiv1\bmod b'\) or \(2Hv\equiv1\bmod b'\). Each compatible progression gives boundedly many \(v\). This includes vertical degree one or two.
* Compute the image relation for \((s,Hv)\) using \(s=(aAv^2-d)A^2/(Hv-1)^2\). If \(s\) is constant, try this \(s\). If the relation gives \(Hv=P_1(s)/P_2(s)\) with coprime integral polynomials and nonconstant denominator, enumerate the signed divisors of their nonzero resultant. Solve \(P_2(s)\) equal to each divisor. In either case each integral \(s\) recovers candidates as in §2.
* For both \(J=v(H-L)\) and \(J=v(H+L)\) test whether
  \(q_0(J-1)=B(q_1Hv+q_2)\) holds identically for some rational coefficients with \(q_0\ne0\). This is linear algebra modulo \(F\) after clearing denominators. With integral coefficients of polynomial height, enumerate divisors of \(q_1+2q_2\) if nonzero and of \(2q_0\) otherwise, using the second progression of the first test. This handles the terminal trace case in the mixed projection proof.
* For the remaining mixed projection try
  \[
       f=v^3+t_1s^3+t_1^2 l,\qquad Y_1=v+b_1 L,\qquad
       0\le t_1\le 60d_F,\quad 0\le b_1\le\binom{30d_F}{2}.
  \]
  Use integer parameters. Compute the plane relation for each \((f,Y_1)\) and take one of degree at least eighteen in \(Y_1\), if available. Apply §3 with bounds \(O(\max(V^3,S^3,H/(K2^t)))\) and \(O(H^{4/3})\), using the actual coefficients and the factor two for dyadic lower endpoints. Recover the original points by solving \(F=0\) and \(f=f_*\) for each returned first coordinate, clearing denominators. These two polynomials are coprime because \(f\) is nonconstant.

In all these instructions any rational function used is defined at the desired points. A denominator identically zero on the component excludes those points. If no case applies, there are no remaining desired points. Indeed \(A\) has numerator and denominator degrees at most two, \(s\) at most eight, and \(l\) at most three. The degrees of the corresponding maps on the smooth curve are bounded by these numbers times \(d_F\), by a generic fiber and Bézout. Therefore the maximal pole degree of the mixed projection is at most \(30d_F\). Each pole excludes at most two \(t_1\), and each pair of embeddings excludes at most one \(b_1\), as proved there. The only exceptions to degree at least eighteen were exactly the preceding tests.

For the image relations, enumerate monomials of increasing total degree in the proposed two coordinates, substitute the rational functions, clear denominators and reduce modulo \(F\). Find the first dependence by linear algebra. The kernel ideal of the substitution is prime and is generated by the irreducible image equation if at least one coordinate is nonconstant. Such a relation has bounded degree by the generic-line argument, and coefficients of polynomial height by the bounded linear systems. Two constant coordinates can simply be skipped in the last test. Constancy itself is checked by linear algebra. These procedures remain well defined for rationally irreducible input, regardless of geometric irreducibility.

The number of classes for a given \(a\) is \(O(Z^{1/8}H^\eta)\). Per class the expected cost is
\[
      H^{\eta+o(1)}\max(V,S,(H/K)^{1/3})^{1/6}.
\]
Here \((H/K)^{1/3}\ll V\) since \(K\ge UV^2/4\) and \(x>1/5\). Including \(O(U)\) choices of \(a\) gives expected cell cost \(H^{0.2149+2\eta+o(1)}\).

## 6. Constructing the twelve-column equation

For the other determinant use the rational scales
\[
          Q_0=Z^3/H^2,\qquad
          \delta=\frac{12}{U Z V^2},\qquad
          \rho=2^{-\lceil r\log_2 H\rceil}.
\]
The box filters give \(S/U\asymp Q_0\). Parameterize by
\[
       s/a=Q_0 t^3,\qquad A=Z(t+e),\qquad
       1/8\le t\le4,\qquad 0\le e\le\delta
\]
using §2. Partition the indicated range of \(t\) into \(O(H^r)\) intervals of length at most \(\rho\). This implies the required \(O(\rho)\) width in \((s/a)/(S/U)\) in the varying-denominator argument.

In an interval with left endpoint \(t_0\), set \(t=t_0+\rho T,\ e=\delta E\), where \(0\le T,E\le1\). The row
\[
           \big(s^i a^{5-i},\ A s^i a^{5-i}\big)_{0\le i\le5}
\]
is \((a/U)^5\) times the vector polynomial
\[
           \big(U^5Q_0^i t^{3i},\ U^5Q_0^i Z(t+\delta E)t^{3i}\big)_{0\le i\le5}.
\]
Form its rational coefficient matrix \(C\), with 12 columns and the 33 rows indexed by \(T^j,\ 0\le j\le16\) and \(ET^j,\ 0\le j\le15\). Its rank is twelve already in the first group, by distinct powers \(3i,3i+1\) of \(t\).

For each maximal minor using \(i\) rows of the second group, \(i\le6\) or the minor vanishes. Extract the column scales \(U^5Q_0^j Z^b\) for \(0\le j\le5,0\le b\le1\). Extract also \(\rho^j\) from each row of index \(j\), and \(\delta\) from the rows involving \(E\). The remaining entries are bounded absolutely. The minor is therefore
\[
       \ll (US)^{30}Z^6\,\delta^i
                    \rho^{\binom{12-i}2+\binom i2}.
\]
This is the same estimate as the original determinant, now for a matrix known without the points. By §2 every such bound is \(O(H^{-0.0099})\). By Cauchy–Binet the column lattice of \(C\) has covolume \(O(H^{-0.0099})\).

Compute a short vector \(C\mathbf w\), \(0\ne\mathbf w\in\mathbb Z^{12}\), by reduction. Eventually it has norm less than \(1/(32\sqrt{33})\). Test this directly and list the shell naively on failure. Since \((a/U)^5\le32\), its evaluation against the original monomial row is an integer of modulus less than one. We obtain
\[
                         A D(s,a)=P(s,a)
\]
for integral binary forms of degree five and height \(H^{O(1)}\). The height follows also by inverting a nonsingular minor of \(C\). This construction works for every interval, including those with fewer than twelve points.

### Extracting the solutions

If one form is zero, solve for the rational ratios \(s/a\) given by the other. A ratio specifies at most one primitive positive pair. Otherwise discard the finitely many rational zeros of the common factor in the same way, trying their candidates, then cancel it. Retain the notation \(P,D\) for the coprime homogeneous forms of common degree \(k\le5\).

If \(k=0\), \(A\) is fixed. Recover the unique possible reduced fraction \(s/a\) near \(A^3/H^2\) with denominator below \(2U\). Indeed the error is at most \(48 Z^2/(H^2 U V^2)\) by §2, and this times \(U^2\) is \(O(H^{-4x-u-2\Delta})=o(1)\). Once below \(1/(8U^2)\) the desired fraction must occur among the continued fraction convergents by Legendre's criterion, and all convergents can simply be tried. On failure of this explicit smallness test use brute force. The test applies after rejecting \(A\) outside the box.

For \(k>0\), \(D(s,a)\) divides the nonzero homogeneous resultant \(R_0\). Indeed the resultant times each of two sufficiently high pure powers of the variables lies in the integral ideal generated by \(D,P\), by the Sylvester matrix identity. Now use \(\gcd(s,a)=1\). Factor \(D\) over the rationals into primitive integral factors and an integer content. Every factor value divides \(R_0\).

* If a factor has degree at least two, apply §7 to that irreducible factor.
* If two rational linear factors are independent, enumerate their signed divisor values and solve the two linear equations.
* In the remaining case \(D\) is a scalar times a power of one primitive integral form \(\alpha_0 s+\beta_0 a\). Enumerate each nonzero signed divisor \(h_0\) of \(R_0\) as its value.

In the last case, if \(a\) is fixed on the resulting line, the interval for \(s\) has length \(O(S\rho)=o(1)\). Compute its integer points directly. Otherwise \(s=\lambda a+\mu\) with \(\mu\ne0\), and \(A=P/D\) is a rational polynomial in \(a\) of degree at most five since the denominator is constant on the line. Impose the box, the interval for \(t\), and
\[
     \left(A-\frac{12}{UV^2}\right)^3
               \le H^2s/a\le A^3.
\]
These are polynomial inequalities of bounded degree after cubing the positive parameter endpoints and clearing known denominator signs. Isolate their real endpoints and list the integers \(a\) on the necessary progression \(\beta_0 a\equiv h_0\bmod|\alpha_0|\). This costs polynomial time in \(\log H\) plus the cost per returned integer.

There are at most six such integers for sufficiently large \(H\), even before requiring \(A\) integral. To recall the argument, in \(z=a/U\in[1,2]\) write \((s/a)/(S/U)=C_1+E_1/z\). Two different integers on the progression give distinct ratios because \(\mu\ne0\). Their normalized separation is \(\gg1/(SU)\) since \(s,a\) are integral. The interval restriction and the \(1/U\) spacing of the inputs give
\[
           1/(SU)\ll |E_1|\ll U\rho=o(1).
\]
With \(C_1\) in a fixed compact positive range the sixth derivative of \((C_1+E_1/z)^{1/3}\) has modulus \(\gg|E_1|\) throughout by the linear term in \(E_1\). At seven distinct inputs the sixth divided difference cannot be zero after an \(O(\delta)\) perturbation at each input, since the divided-difference error is \(O(\delta U^6)\) and \(\delta S U^7\ll H^{-0.1619}\). But the polynomial \(A/(H^2 S/U)^{1/3}\) would do exactly this. Thus the enumeration costs subpower time per line and per interval.

## 7. Listing primitive inputs to a binary factor

This step replaces counting generators of ideals by an explicit rank-two lattice search. Suppose \(F(s,a)\in\mathbb Z[s,a]\) is irreducible over \(\mathbb Q\), homogeneous of fixed degree \(d'\ge2\) and height \(H^{O(1)}\). We need primitive positive pairs in the dyadic box with \(F(s,a)\mid R_0\). For each positive \(m\mid R_0\) we list the possibilities with \(|F(s,a)|=m\).

### Congruences, including multiple roots

For each \(p^e\parallel m\), split into the two charts where \(a\) or \(s\) is a unit modulo \(p\). In the first take \(f(T)=F(T,1)\) and the ratio \(s/a\), in the second \(f(T)=F(1,T)\) and \(a/s\). In a chart, start with the ball \(t_0+p^k\mathbb Z_p=\mathbb Z_p\) and compute the least coefficient valuation \(b\) of \(f(t_0+p^k T)\).

* If \(b\ge e\), keep the ball.
* Otherwise divide this polynomial by \(p^b\). For every root \(r_0\bmod p\) of the resulting nonzero reduction recurse on \(t_0+p^k r_0+p^{k+1}\mathbb Z_p\).

This covers all solutions. The valuation \(b\) increases by at least one at every descent. The degree of the normalized reduction at a child is at most the multiplicity \(j\) of its parent root. In fact on substituting \(r_0+pT\), the coefficient at degree \(j\) has valuation \(j\) and all higher ones have larger valuation, before removing the new content. Consequently each chart has at most \(d'\) terminal solution balls, by assigning each child its parent's root multiplicity as a degree budget. The work uses \(O_{d'}(e+1)\) nodes.

In the first chart a kept ball gives \(s\equiv t_0a\bmod p^k\), in the other the reversed congruence. Every lattice vector satisfying this linear congruence has \(p^e\mid F(s,a)\), even without the unit condition. This follows by homogenizing the substituted polynomial, all of whose coefficients are divisible by \(p^e\). Choose one congruence per prime and intersect. We obtain at most \((2d')^{\omega(m)}=H^{o(1)}\) rank-two lattices, on each of which \(m\) divides the value at **every** vector. For \(m=1\) take the whole lattice.

### Archimedean boxes

Write \(F(s,a)=c\prod_{i=1}^{d'}(s-\theta_i a)\), with \(c\ne0\) an integer. The moduli of all factors for a desired vector lie between \(H^{-O(1)}\) and \(H^{O(1)}\) by the polynomial root bound and the nonzero product. Explicitly let
\[
         M=2S+2U(1+\max|\operatorname{coeff}(F)|).
\]
Each modulus is at most \(M\) and at least \(1/(|c|M^{d'-1})\). Enumerate powers of two \(Y_i\) rounding these possible moduli upward within a factor two, retaining
\[
                    |c|\prod_i Y_i\le 2^{d'}m .
\]
There are only \((\log H)^{O(1)}\) choices. For each choice approximate each root by a rational complex number \(\tilde\theta_i\) within \(Y_i/(16U)\).

On each lattice use the rational linear embedding with coordinates
\[
       s/(2S),\quad a/(2U),\quad
       (s-\tilde\theta_i a)/Y_i\quad (1\le i\le d'),
\]
splitting complex coordinates into real and imaginary parts. Desired vectors in this box have norm at most \(2\sqrt{d'+2}\). Every nonzero lattice vector has norm at least \(1/4\). Otherwise \(|a|<U/2\) and every true factor has modulus \(<Y_i/2\), giving \(|F(s,a)|<m\). This is impossible since the value is a multiple of \(m\) and irreducibility of degree at least two precludes any nonzero rational zero.

Reduce the embedded rank-two lattice and enumerate the bounded ball. This takes polynomial time in the bit length. For example the two reduced basis vectors have product of lengths at most \(\sqrt2\) times their area by (1.8) in the LLL paper. Thus the sine of the angle is at least \(1/\sqrt2\). Projecting orthogonally to either basis vector, the lower length bound \(1/4\) bounds both integral coefficients of every vector in the ball by \(8\sqrt{2(d'+2)}\). Test all returned vectors in the original exact conditions. This proves the uniform subpower bound for the binary-factor branch, without needing to compute a fundamental unit or assume squarefree resultants.

## 8. Exact output and total complexity

Whenever a routine supplies a possible \(v\), consider the row \(n=2Hv\) if in range. We can verify the entire row in expected \(X^{o(1)}\) time. Factor \(n(n-1)(n-2)\). For a bad pair every full prime power of \((n-1)/\gcd(3,n-1)\) divides either \(j\) or \(j-1\) by the digit condition at \(n-1\). Try all \(2^{\omega(n-1)}\) or fewer choices by CRT and the bounded number of representatives of each in \([4,n/2]\). At the odd primes with positive valuation in \(n(n-1)(n-2)/6\), apply the no-carry test to \(j+(n-j)=n\). This verifies precisely the desired gcd condition, without building either binomial coefficient. Sort and deduplicate the final output or the candidate rows.

The two-adic procedure uses \(H^{0.2149+2\eta+o(1)}\) expected work per eligible cell. The varying-denominator procedure uses \(H^{0.215+o(1)}\). These estimates include enumeration of possible rows before verification, with only subpower overhead from the explicitly described divisor searches. In the region \(X/(2H)>H^{x_*}\) the direct smaller shells cost \(O(H^{x_*})\) iterations, and there are polylogarithmically many other cells. In the complementary region simply iterate \(O(X/H)\) rows. Thus summing over the two geometric progressions for \(H\) gives expected bit complexity
\[
     X^{o(1)}\sum_H O\left(\min\{H^{x_*},X/H\}\right)
       \ll X^{2151/12151+o(1)}=O(X^{14/79}).
\]
All randomness is used in procedures with exact output and finite expected time. The rank and smallness tests allow direct search as a fallback at small sizes. The proof specifies a uniform algorithm without relying on any unproved estimate for practical integer factorization methods.

## 9. Small exact arithmetic checks

Run [verify.py](verify.py) and [binary.py](binary.py) with Python 3.10 or later. Both use only the standard library. These checks exercise the arithmetic of selected steps, without implementing the full asymptotic listing algorithm.

* The first checks the rational schedule margins, an exact scaled dual reduction in rank four, a two-variable implicit expansion modulo \(2^{34}\), the 33 by 12 coefficient matrix, and both ratio charts on 155,826 residue pairs. It tests failures from a shortened interval exponent, a transposed dual, an omitted error term and an omitted chart.
* The second replays §7 from a resultant through extraction of all primitive pairs and the final numerator divisibility check. It uses trial division and directly tests roots over small prime fields. It certifies rational approximations to the real and complex roots, joins congruences, reduces exact integral Gram forms and enumerates the balls. It compares the answer to exhaustive traversal of the dyadic boxes. In the four examples, \(s^2-17a^2\), its square, \(2s^2+sa+a^2\), and \(s^5-2a^5\), the counts of primitive pairs after the numerator test are \(6,6,1,1\) respectively. The repeated quadratic also exercises the argument with repeated roots in characteristic zero, where the same lower bound on lattice lengths holds since there are no nonzero rational zeros. The quintic has a root of multiplicity five modulo five. Removing the reversed chart loses the pair \((23,22)\) in the complex quadratic example and triggers a rejection.
