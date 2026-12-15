# Deterministic candidate rows and exact expected listing for the cubic problem

**Theorem.** For \(X\ge8\), a deterministic algorithm lists a superset of all bad rows through \(X\) in \(O(X^{9/52})\) bit operations. A Las Vegas algorithm lists all bad pairs through \(X\) in expected \(O(X^{9/52})\) bit operations.

Use the boxes and elementary reductions in Sections 1–2 of the [first listing argument](listing.md). For the smaller multiplier ranges use the [shifted strip](shift.md) and the [degree-fifteen lemma](fifteen.md), together with [deterministic rectangular curve listing](curves.md). Specifically use Sections 3–4 of the first listing argument with the indicated strip and shift in place of the original monomials and class exponent. Apply [Section 2 of the deterministic projection](shortlist.md) with the threshold twelve replaced by fifteen. Thus the power on the maximum there changes from \(1/4\) to \(1/5\). This uses only the last projection test, with its original parameter ranges, and allows a bounded number of exceptional rows on each curve. In particular no fixed integer divisor has to be factored. For the larger multipliers the argument below gives, for each irreducible factor of positive degree in A, a second equation coprime to that factor. This avoids factoring any fixed integer in the construction of the superset. Randomness is needed only in the final row verification.

## 1. Schedule

Take
\[
     x_*=0.209,\qquad u_*=0.0923,\qquad p=0.2089.
\]
At fixed \(H\) use the direct branches for \(X/(2H)\le H^{x_*}\) and dyadic shells \(V<H^{x_*}\). In all remaining cells where \(u+(x-x_*)/2\le u_*\), the exponent of the shifted congruence argument with degree fifteen is bounded up to rounding by
\[
 u-2\tau+\frac{1-13x/8-1141u/480+91\tau/240}{59/10}
              +\frac15\max(x,1-3x-2u).
\]
Both branches increase in \(u\) and decrease in \(x\) and \(\tau\). Thus the maximum is at \(x=x_*,u=u_*,\tau=0\), where it is \(5914369/28320000<0.20885\). This leaves room for the exponent \(10^{-5}\) in the rectangular curve listing. As usual \((H/K)^{1/3}\ll V\) since \(K\ge UV^2/4\) and \(x\ge1/5\). If \(SU\le H^p\) we may simply enumerate \(s,a\) and recover the row by the cubic identities.

For all other cells write
\[
\begin{aligned}
 \alpha&=1-x-u-\Delta,\qquad & \chi&=1+x-\Delta,\\
 \sigma&=1-3x-2u-3\Delta,& \beta&=\sigma+u ,
\end{aligned}
\]
with \(\Delta=b-2x-u\). Here \(Z=HV/K=H^\alpha\), \(Q_0=Z^3/H^2=H^{\sigma-u}\), and the box filters ensure \(S\asymp H^\sigma,\ U=H^u\) even in empty boxes. We have
\[
 x\ge x_*,\qquad u\ge u_*-(x-x_*)/2,\qquad
 \Delta\ge-O(1/\log H),\qquad \beta\ge p-O(1/\log H).
                                                               \tag{1}
\]
In particular \(\chi\) is bounded away from zero, since \(3\Delta\le1-3x-u-p+O(1/\log H)\).

As in the polynomial parameterization of the varying-denominator determinant, write
\[
 q=s/a=Q_0 t^3,\qquad A=Z(t+\delta E),\qquad
            \delta=\frac{12}{UZV^2}=12H^{-\chi},\qquad 0\le E\le1 .
\]
Indeed \(0\le A-(H^2s/a)^{1/3}\le12/(UV^2)\) by \(aA^3=d\ell^2+sH^2\) and \(\ell/A\le2/V\). Thus \(Z/4\le A\le2Z\) allows \(1/8\le t\le4\) once \(\delta\le1/8\). Use direct search if that test fails. Divide this interval for \(t\) into \(O(H^p)\) parts of length at most \(\rho=2^{-\lceil p\log_2 H\rceil}\). On one part write \(t=t_0+\rho T\), with \(0\le T\le1\).

## 2. A coefficient lattice

For bidegree at most \((d_1,i_1)\) in \(q,A\), define \(C_{d_1,i_1}P\) to be the coefficient vector in \(T,E\) of the polynomial
\[
        U^{d_1}P\big(Q_0 t^3,Z(t+\delta E)\big).
\]
Use the rows \(T^jE^k\) with \(0\le k\le i_1,\ 0\le j\le3d_1+i_1-k\). The matrix has full column rank, since the two substituted polynomials are algebraically independent over \(\mathbb Q\). In fact \(t\) is nonconstant in \(T\) and the second coordinate is linear in \(E\) with nonzero slope.

Use
\[
         D=10,\qquad I=4,\qquad N=(D+1)(I+1)=55
\]
for the full lattice \(\Lambda=C_{D,I}\mathbb Z^N\) and denote the number of coefficient rows by \(M=165\). At any desired point in the part, evaluation of \(C_{D,I}P\) times \((a/U)^D\) equals the integer \(a^DP(q,A)\) for every integral \(P\). Since \(|T|,|E|\le1\), every vector of coefficient norm below
\[
                      \varepsilon=2^{-D}/\sqrt M
\]
in this lattice vanishes at every such point.

Use the following scales for column \(q^b A^i\) and row \(T^jE^k\), respectively,
\[
             U^{d_1}Q_0^b Z^i t_0^{3b+i},
                      \qquad \rho^j\delta^k t_0^{-j-k}.
\]
After extracting them the matrix entries are the fixed integers
\[
                        \binom ik\binom{3b+i-k}{j},           \tag{2}
\]
taken as zero when \(i<k\). All powers of \(t_0\) here and their reciprocals are bounded. The exponent costs of the rows are
\[
                           w(j,k)=pj+\chi k .
\]
Thus with \(\Omega\) the sum of the \(N\) smallest costs among the \(M\) full rows, counting each row separately,
\[
 \operatorname{covol}(\Lambda)\ll H^{V_0},\qquad
                V_0=\frac N2(D\beta+I\alpha)-\Omega.         \tag{3}
\]
This follows by extracting scales in every maximal minor and applying Cauchy–Binet. We use covolumes in the real spans of the lattices.

Section 5 shows \(V_0\) is negative with a uniform margin. Lattice reduction in fixed dimension therefore gives a nonzero integral polynomial of bidegree at most \((D,I)\) vanishing throughout the desired set in the part. Factor it over \(\mathbb Q\). A factor depending only on \(q\) gives boundedly many rational values, each fixing \(s,a\) by primitivity, and these are handled directly. All factors of positive degree in \(A\) are treated below, including those independent of \(q\).

## 3. Lower volume bound for multiples of a factor

Let \(F\in\mathbb Z[q,A]\) be a primitive irreducible factor, with \(m=\deg_q F,\ J=\deg_A F\ge1\), and let \(h\) be the \(q\)-degree of the coefficient of \(A^J\). Inside \(\Lambda\), the vectors belonging to multiples of \(F\) have basis
\[
      C_{D,I}(q^b A^i F)\qquad(0\le b\le d'=D-m,\quad
                                      0\le i\le i'=I-J).
\]
Their rank is \(n=(d'+1)(i'+1)\). This sublattice \(\Lambda_F\) is saturated. Indeed a real multiple of \(F\) representing an integral polynomial has rational polynomial quotient by linear algebra, then integral quotient by primitivity and Gauss's lemma. Degrees add in each variable.

For any \((m,J,h)\) let \(\mathcal B(m,J,h)\) be a fixed set of rows of (2) giving a square nonsingular minor on the columns
\[
        0\le b\le m,\ 0\le i\le J,\qquad b\le h\text{ if }i=J .
\]
These are all columns that can occur in the factor. Section 5 specifies the row sets, also allowing \(J=0,h=m\) when needed for the multiplier space. Write
\[
\begin{aligned}
 W_F &=\max_{(j,k)\in\mathcal B(m,J,h)} w(j,k),\\
 L_F &=J\alpha+(m-h)u+h\sigma-W_F,\\
 L'  &=\frac n2(d'\beta+i'\alpha)
            -\sum_{(j,k)\in\mathcal B(d',i',d')} w(j,k).
\end{aligned}
\]
The scaled coefficient of \(q^h A^J\) in \(C_{m,J}F\) before applying the integer matrix has magnitude \(\gg H^{J\alpha+(m-h)u+h\sigma}\), since the original coefficient is a nonzero integer. The minor of (2) has bounded inverse. Each selected row scale is \(\gg H^{-W_F}\), so
\[
                    \|C_{m,J}F\|\gg H^{L_F}.
\]
The indicated minor of \(C_{d',i'}\) likewise gives a lower bound \(\gg H^{L'}\) on the covolume of its column lattice.

The basis of \(\Lambda_F\) is obtained by multiplying the polynomials in this last column basis by the single polynomial \(C_{m,J}F\). The scaling powers of \(U\) add correctly since \(d'+m=D\). In the fixed bounded degree spaces, multiplication by a nonzero polynomial has least singular value at least a constant times its coefficient norm. Indeed the product norm has a positive minimum on the two unit spheres by compactness and the absence of zero divisors. Hence
\[
                    \operatorname{covol}(\Lambda_F)
                                    \gg H^{nL_F+L'}.          \tag{4}
\]

## 4. The second equation

Let \(\pi\) denote orthogonal projection away from the real span of \(\Lambda_F\). By saturation the basis of \(\Lambda_F\) extends to a basis of \(\Lambda\). Factoring the volume using these basis vectors first gives
\[
   \operatorname{covol}(\pi\Lambda)
       =\frac{\operatorname{covol}(\Lambda)}
               {\operatorname{covol}(\Lambda_F)}
       \ll H^{V_F},\qquad
               V_F=V_0-n L_F-L'.
\]
The projected rank is \(N-n>0\). By Section 5 the exponent \(V_F\) is negative with a uniform margin, so reduction gives a nonzero projected vector \(\pi C_{D,I}G\) of norm below \(\varepsilon\), lifted from an integral polynomial \(G\).

At a desired point of \(F=0\), evaluation of this vector equals evaluation of \(C_{D,I}G\). Indeed the difference is a real linear combination of the substituted multiples of \(F\). After multiplication by \((a/U)^D\) the result is an integer of modulus below one, hence zero. Since the projected vector is nonzero, \(F\) does not divide \(G\). Irreducibility now gives a coprime pair of equations. Solve by resultants and rational polynomial factorization to find all rational \(q\) and integer \(A\) in the part. A positive \(q\) determines \(s,a\) by reduction, and the other quantities are recovered by the cubic identities.

All these steps take polynomial time in \(\log H\) per part and factor. The projection is rational by the Gram matrix formula. Compute a basis of the projected column lattice with lifts using integer column operations after clearing denominators. One may use extended gcd on the pivots, with a bounded number of such operations in the fixed dimensions. Recover the coordinates of a reduced vector in this basis by a nonsingular minor, then use the lifts. After the fixed number of extended gcd operations, a basis and its lifts have heights \(H^{O(1)}\). A nonzero pivot minor then has magnitude at least \(H^{-O(1)}\). By Cramer’s rule the integer coordinates of a short vector have height \(H^{O(1)}\), and so does the lifted \(G\). Test both short-vector inequalities directly and list the shell naively on failure. Only bounded \(H\) can require this fallback.

## 5. Exact verification of the exponents

Use [unified.py](unified.py) for the finite calculation. Fix the order on rows by increasing
\[
              pj+(1+x_*)k
\]
with ties broken by increasing \(j\), then \(k\). In each matrix (2) on the specified columns, take successive independent rows modulo the prime \(65537\) in this order, stopping at full rank. The script checks that this succeeds, which certifies nonsingularity over the rationals. These choices are held fixed throughout the parameter region. The sum \(\Omega\) in (3) instead uses the actual costs \(w\) at each point, with no independence requirement.

Both \(V_0\) and \(V_F\) are convex piecewise affine functions of \(x,u,\Delta\). Indeed \(\Omega\) is a minimum of affine sums, \(W_F\) is a maximum of finitely many affine functions, and the other terms are affine. All slopes are uniformly bounded. Up to \(O(1/\log H)\) in these functions, (1) is contained in the tetrahedron
\[
    X_1=x-x_*\ge0,\quad U_1=u-u_*+X_1/2\ge0,\quad
    \Delta\ge0,\qquad
           5X_1/2+U_1+3\Delta\le 1-3x_*-u_*-p .
\]
Thus we check the four vertices. The exponent maxima over \(V_0\) and all \(264\) choices of \(0\le m\le10,\ 1\le J\le4,\ 0\le h\le m\) are as follows.

| Vertex | Maximum | \((m,J,h)\) attaining it |
|---|---|---|
| origin | \(-3121/5000\) | \((7,2,0)\) |
| \(X_1\)-axis | \(-113741/12500\) | \((3,1,2)\) |
| \(U_1\)-axis | \(-1713/625\) | \((3,1,3)\) |
| \(\Delta\)-axis | \(-41077/6000\) | \((2,1,2)\) |

All margins are strict. The script uses exact rational arithmetic and modular elimination, recomputes all \(275\) chosen minors over the integers by fraction-free elimination, and rejects the smaller partition exponent \(0.205\). The \(275\) include the \(264\) positive-\(J\) choices and the eleven pure-\(q\) matrices for the multiplier spaces. The largest absolute determinant has \(399\) bits.

## 6. Total complexity

At fixed \(H\) the small-multiplier branch and the \(O(H^p)\) parts of the present branch, including the algorithms on each curve, fit within \(O(H^{x_*}(\log H)^{O(1)})\) deterministic bit operations. This also covers direct enumeration of the smaller shells. In the complementary range of \(H\) we simply take all \(v\le X/(2H)\). Sum over the two geometric progressions of \(H\), obtaining
\[
      O(X^{209/1209}(\log X)^{O(1)})=O(X^{9/52})
\]
for a deterministic superset of rows. Applying the expected exact row verification using integer factorization and the [no-carry test](listing.md#8-exact-output-and-total-complexity) only introduces an \(X^{o(1)}\) factor, absorbed by the strict inequality \(209/1209<9/52\). This also bounds the number of bad pairs.
