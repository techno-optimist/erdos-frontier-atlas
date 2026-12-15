# The volume calculation in three variables

Use equations (2)–(3) of the [three-coordinate argument](prism.md). This note proves both small-covolume assertions used there. In particular the second estimate is uniform over irreducible factors. The finite inequalities are reproducible with [prism.cpp](prism.cpp).

## 1. Separate the scales

Write \(m,i,k\) for the three degree bounds, \(n=(m+1)(i+1)(k+1)\). Extract from the column \(q^h A^j z^l\) of \({\cal L}_{m,i,k}\) the scale
\[
       U^m K^k Q^h Z^j R^l
             =H^{mu+kx+\omega(h,j,k-l)},\qquad
       \omega(h,j,e)=h(\beta-2u)+j\alpha+e(b-x).
\]
Its product over the columns has exponent
\[
       C(m,i,k)=\tfrac n2(m\beta+i\alpha+k\gamma).
\]
The remaining substitution on formal variables \(P,Y,W\) is
\[
  (P,Y,W)\longmapsto (t^3,t+\delta E,t+\delta F),\qquad
                   t=t_0+\rho T.
\]
For the coefficient row \(T^a E^s F^r\) the scale is
\(\rho^a\delta^{s+r}\asymp H^{-w(a,s,r)}\) with
\[
                    w(a,s,r)=pa+\chi(s+r).
\]
After extraction of these scales the entry is
\[
 \binom js\binom lr\binom{3h+j+l-s-r}a\,
                 t_0^{3h+j+l-s-r-a}.                            \tag{1}
\]
Use zero for invalid binomial indices. The powers of \(t_0\) split into row and column factors bounded above and away from zero. Thus nonsingular minors of the integer binomial matrix have uniformly bounded inverses after including those powers. All coefficient norms are Euclidean.

## 2. Splitting off a difference

Here the equal scales of \(E,F\) give a saving. For \(a_1,a_2\ge0,\ d_1=a_1+a_2\), let \(\Pi_{a_1,a_2}\) send \(X^j,\ j\le d_1\), to
\[
   \binom{d_1}j^{-1}
   \sum_{p_1+p_2=j}\binom{a_1}{p_1}\binom{a_2}{p_2}Y^{p_1}W^{p_2}.
\]
This is the symmetric polynomial affine in each of \(d_1\) slots with diagonal \(X^j\), evaluated with \(a_1\) slots at \(Y\) and \(a_2\) at \(W\). The description follows by averaging products of subsets of slots. Uniqueness follows by comparing the diagonal coefficients in the elementary symmetric basis. In particular the polarization commutes with a common affine substitution in all slots, also over polynomial coefficient rings containing \(\mathbb Q\).

Decompose the entire rectangular space of bidegree at most \((i,k)\) in \(Y,W\) as
\[
  \bigoplus_{\nu=0}^{\min(i,k)}
     (Y-W)^\nu\,\Pi_{i-\nu,k-\nu}
                     \{L(X):\deg L\le d_\nu\},\qquad d_\nu=i+k-2\nu.
                                                               \tag{2}
\]
Indeed the diagonal restriction splits by \(\Pi\), and its kernel is divisible by \(Y-W\), reducing both degree bounds by one. Repeat. The decomposition is a fixed invertible linear map, also with coefficients in bounded degree polynomials in \(P\).

Under substitution, the \(\nu\)-th summand becomes
\[
   \delta^\nu (E-F)^\nu
           \Pi_{i-\nu,k-\nu}^{E,F}
           \big[L(t^3,t+\delta D')\big],
\]
where \(D'\) is the single error variable and the superscript polarizes it in \(E,F\). In the output the same decomposition (2), applied coefficient by coefficient in \(T\), is again a fixed isomorphism. We may pad coefficient spaces by zeros. Thus up to fixed changes of basis the unscaled-column substitution is a direct sum of two-variable substitutions with degree pairs \((m,d_\nu)\) and extra scalar \(\delta^\nu\) on each block. The fixed maps and their inverses have bounded norms, uniformly in \(t_0,H\). Consequently full column volumes are comparable to the products of block volumes, and the smallest singular value is comparable to the minimum among the blocks. This argument takes place **after** extracting the column scales. It never changes the integer lattice by a nonintegral basis operation.

## 3. Full and multiplier volumes

For degree pair \((m,d')\) write \(n'=(m+1)(d'+1)\). In the two-variable block the rows are \((a,s)\) with
\(0\le s\le d',\ 0\le a\le3m+d'-s\). Its binomial entries on columns \((h,j)\) are
\(\binom js\binom{3h+j-s}a\). Take the following three quantities.

* \(L(m,d')\) is the sum of the \(n'\) smallest row costs \(pa+\chi s\).
* \(T(m,d')\) is the sum on a fixed set of \(n'\) rows giving a nonsingular minor. \(W(m,d')\) is the maximum cost on that set. The row choices are specified in Section 6.

For each triple let \(\mathcal L,\mathcal T,\mathcal W\) denote their block combinations. For the sums add the block values plus \(n'\nu\chi\) for each \(\nu\), using \(d'=d_\nu\). For the maximum take the largest \(W(m,d_\nu)+\nu\chi\). The calligraphic cost \(\mathcal L\) has no subscripts here to distinguish it from the substitution map.

Write \(\operatorname{vol}(m,i,k)\) for the covolume of the column lattice of the substitution with original scales. We have
\[
 H^{C(m,i,k)-\mathcal T(m,i,k)}
       \ll \operatorname{vol}(m,i,k)
       \ll H^{C(m,i,k)-\mathcal L(m,i,k)}.                     \tag{3}
\]
The upper bound follows by expanding all maximal minors in each block and using Cauchy–Binet. The lower uses the selected minor in each block. Also the substitution with the column scales removed has least singular value \(\gg H^{-\mathcal W(m,i,k)}\) by the bounded inverses in Section 1. These estimates require no assumption that the cheapest rows are independent.

## 4. Lower norm of an unknown factor

Let \(G\) have exact degrees \(m,i,k\) and be an integral irreducible factor to be considered. In particular \(i+k>0\) and \(G\) is not divisible by \(z\). Its support contains a column with \(h=m\), a column with \(j=i\), a column with \(l=k\) and a column with \(l=0\), possibly coinciding. The following two methods give functions \(B_*(m,i,k)\) with
\[
                     \|{\cal L}_{m,i,k}G\|\gg H^{B_*}.        \tag{4}
\]
We specify the functions rather than relying on knowledge of \(G\).

**Coarse method.** At \(c=.098,\ \xi=\Delta=0\), choose the largest of \(\omega(m,0,0),\omega(0,i,0),\omega(0,0,k)\), in that order on ties. Keep that axis throughout (2) of the main argument. In case one put \(b_*=\omega(m,0,0)\). In the other two cases take the chosen expression evaluated at the actual parameters, plus \(\min(0,m(\beta-2u))\). Since \(\alpha,b-x>0\), an occurring column has weight at least \(mu+kx+b_*\). Its coefficient is a nonzero integer. The least singular value just proved yields (4) with
\[
                         B_*=mu+kx+b_*-\mathcal W(m,i,k).
\]
The fixed choice of axis makes this a concave lower bound.

**Support method.** Fix a subinterval of the \(c\) range. Use its midpoint with \(\xi=\Delta=0\) as anchor. Order the columns of (1) by increasing \(\omega(h,j,k-l)\) at the anchor, breaking ties lexicographically in \(h,j,l\). Use the fixed pivot procedure of Section 6 on the three-variable matrix. For every prefix of columns it supplies an equal number of rows giving a nonsingular minor on that prefix.

Suppose the last occurring column has index \(e\). Its prefix must meet all four support conditions. Its scaled coefficient before substitution has modulus at least \(H^{mu+kx+\omega_e}\). The inverse of the prefix minor after row scaling gives (4) with
\[
     B_*=\min_{e}
       \left(mu+kx+\omega_e-\max_{t\le e} w_{\pi(t)}\right),
\]
where \(\pi(t)\) is the pivot row of column \(t\), and the minimum uses the prefixes meeting those conditions. Indeed later columns have zero coefficient. The order and pivots are held fixed while evaluating these expressions at the actual parameters. This again gives a concave lower bound. The degree of \(G\) in \(q\) may be zero in either method.

## 5. Projection

Use \((D,I,J)=(24,11,11)\) as in the main argument and let
\[
 V=C(D,I,J)-\mathcal L(D,I,J).
\]
For the given factor put \(d=D-m,\ e=I-i,\ f=J-k,\ n_*=(d+1)(e+1)(f+1)\). The projected covolume in the main argument is
\[
           \ll H^{V_G},\qquad
 V_G=V-C(d,e,f)+\mathcal T(d,e,f)-n_* B_* .                   \tag{5}
\]
Indeed the lattice of multiples is the product of the multiplier lattice and the fixed polynomial \({\cal L}_{m,i,k}G\), in the substituted variables. The powers of \(U,K\) add correctly. Multiplication has least singular value bounded below by a positive constant times the norm of that polynomial. This follows by compactness on the two coefficient unit spheres and the absence of zero divisors. Apply the lower bound of (3) to the multiplier, then (4) in all \(n_*\) independent directions. Divide the original volume bound by the resulting lower bound using saturation as in the [two-variable proof](unified.md).

## 6. The finite verification

Run from this directory with a C++17 compiler.

~~~sh
c++ -std=c++17 -O3 prism.cpp -o prism
./prism
~~~

Ignore \(O(1/\log H)\) in (2) of the main argument for these checks. All functions have bounded slopes and strict margins, so this affects volumes by at most fixed factors. At either endpoint \(c=.082,.114\) use three vertices in this order, with \(L_0=1-3x_0-c-\lambda\),
\[
       (\xi,\Delta)=(0,0),\quad(2L_0/5,0),\quad (0,L_0/3).
\]
Their convex hull is the entire region. This follows by linear interpolation of the triangular sections. For the two-variable pivot sets use the anchor \(c=.098,\ \xi=\Delta=0\). In Section 4 the support method uses the specified interval anchor. Order rows by increasing anchor cost, then lexicographically in their indices. Use modular elimination at \(65521\), checked prime. In each incoming row eliminate prior pivots from left to right until finding its first new pivot or obtaining zero. The rows recorded for the first \(e\) columns have nonsingular restriction to those columns. Indeed pivot operations involving a later pivot column cannot change the prefix. Nonvanishing modulo the prime proves nonvanishing over \(\mathbb Q\).

The first exponent \(V\) is convex since the sum of the cheapest costs is a minimum of affine functions. The six upper bounds on \(2\cdot30\,000\,000\,V\) are, in order,
\[
 -21019887600,\ -279519601200,\ -272570659200,\
 -15534351000,\ -202770746400,\ -200007299200.
\]
For the \(25(12^2-1)=3575\) factor triples apply (5). The exponent is convex with each fixed certificate of Section 4. In particular **a single certificate** must work throughout the region on which it is used. The coarse calculation gives a negative result on all six vertices for 1,931 triples. Use the support method for the remaining 1,644 triples. For 101 of them the test requires splitting the interval in half and selecting new pivot orders in each half. On a subinterval, linearly interpolate the original vertex bounds on \(V-C+\mathcal T\) along the three matching edges. This is valid by convexity. Then subtract \(n_* B_*\) computed with the new fixed certificate. The largest coarse value after scaling by \(2\cdot30\,000\,000\) is \(-23646600\). With a further factor 32 in the support test the largest value is \(-194265600\), at \((m,i,k)=(11,3,6)\). All inequalities are strict.

The finite verification uses only integers. Unscaled inputs in `Box` are encoded in units \(1/30\,000\,000\), with `H` in the program denoting this common denominator. `A,B,C` there denote \(\alpha,\beta,\gamma\). Products of two reduced field elements plus a third fit unsigned 32-bit arithmetic since \(65520^2+65520<2^{32}\). Products of three binomial entries use signed 64-bit arithmetic. For the exponents there are at most 3,600 columns at costs below 150 units each, followed by a factor of at most 64 for the interpolation. All intermediate cost arithmetic is within signed 64-bit range. The finite verification concerns exponent inequalities only. It never assumes that numerical samples of the desired points exhibit full rank.

### Independent arithmetic checks

The main program rejects lowering the partition exponent by 0.01. The upper bound on the full volume then loses its power saving already at the first vertex. The separate program [alternate.cpp](alternate.cpp) uses column elimination modulo 8191, a different common denominator and direct evaluation of all three middle vertices. It agrees on 1,931 coarse bounds, 1,543 support bounds without subdivision and 101 with subdivision. It counts the last group as 202 children. Build with assertions enabled.

~~~sh
c++ -std=c++17 -O3 alternate.cpp -o alternate
./alternate
python3 -IB polar.py
~~~

The [small rational tests](polar.py) compare the entire list of greedy pivot costs on the original matrix to the combined costs on the blocks. These are checks of the splitting argument in small degrees only. They also detect the damage caused by deleting the difference blocks or treating two different error scales as identical.
