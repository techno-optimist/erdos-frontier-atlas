# Averaging the cost of the residual curves

**Proposed theorem.** There is an exact Las Vegas listing of the pairs
\[
 8\le n\le X,\qquad 4\le j\le n/2,\qquad
 \gcd\left(\binom n3,\binom nj\right)\ \text{a power of two}
\]
in expected \(X^{199/1199+o(1)}\) bit operations. This saves \(5/7194\) in the exponent against \(1/6\). The same bound holds for the number of pairs. This neither decides whether a pair exists nor provides a practical new search range.

The main change to the [three-coordinate proof](prism.md) is how we spend time on the remaining curves. The two integers \(a,s\) lie in a very narrow strip with slowly varying slope. Near a simple rational slope the two reduced coordinates can be extremely unequal. We count those intervals instead of charging their cost everywhere.

## 1. A strip estimate

Let \(U,Q>0,\ 0<\rho<1\). Put
\[
       W=UQ\rho,\qquad D_0=UW,\qquad
       1\le D_0,\qquad \sqrt{D_0}\ll\min(U,UQ).
\]
Use intervals of length at most \(\rho\) with left endpoints \(t_0\) spaced at least \(\rho\) apart, all inside \([1/8,4]\). At each endpoint consider the lattice of coefficient pairs
\[
        (i,k)\longmapsto \Phi(i,k)
         =\big(U(i+kQt_0^3),\ kW\big),\qquad i,k\in\mathbb Z .
\]
It has determinant \(D_0\). For \(0<a\le2U,\ s/a=Qt^3\) on the interval,
\[
              |ia+ks|\le 2U|i+kQt_0^3|+96|k|W
                       \ll\|\Phi(i,k)\|_2 .                         \tag{1}
\]
Here \(t\) also lies in \([1/8,4]\). Write \(L=L(t_0)\) for the shortest nonzero length. A reduced basis has both lengths \(O(D_0/L)\), and \(L\ll\sqrt{D_0}\). Indeed a two-dimensional LLL basis with parameter \(3/4\) has its first length at most \(\sqrt2\) times the second orthogonalized length and the projection of the second on the first of length at most half the first length. Now use the product formula for the determinant and the lower bound \(L\) on the first length. These integer changes of basis are unimodular. For rational scales and endpoints with \(O(\log H)\) bits, clearing denominators and reducing takes polynomial time in \(\log H\). The two forms and their inverse have coefficients \(H^{O(1)}\).

For \(0<T\ll\sqrt{D_0}\) we claim
\[
         \#\{t_0:L(t_0)\le T\}
              \ll \rho^{-1} T^2/D_0.                              \tag{2}
\]
A nonzero vector with \(k=0\) or \(i=0\) requires \(T\ge U\) or \(T\ge UQ/512\), respectively. In either case the trivial interval count suffices. Otherwise after changing sign take \(1\le k\le T/W\). There are \(O(kQ)\) possible **nonzero** \(i\), since
\[
          |i|\le64kQ+T/U\ll kQ.
\]
For fixed \(i,k\), monotonicity and the derivative of the cube give \(O(1+T/(UkQ\rho))=O(T/(kW))\) choices of \(t_0\). Summing gives \(O(QT^2/W^2)\), proving (2).

Split the shortest lengths dyadically down from \(C\sqrt{D_0}\) for a sufficiently large absolute \(C\). By (2),
\[
       \sum_{t_0}(D_0/L(t_0))^{1/2}
             \ll \rho^{-1}D_0^{1/4}
                       \sum_{j\ge0}2^{-3j/2}
             \ll \rho^{-1}D_0^{1/4}.                              \tag{3}
\]
The same reasoning works for any differentiable slope \(Q\psi(t)\) on a fixed compact interval with \(|\psi|\) bounded above and away from zero and derivative bounded and bounded away from zero in absolute value.

A pointwise estimate by \(O(D_0^{1/4})\) for each summand is false. Take \(Q=1,\ \rho=1/U,\ t_0=1\) and integral \(U\to\infty\). The shortest vector comes from \((-1,1)\) and has length one. Every independent vector has length at least \(U\).

## 2. Changing the two integer coordinates

Use the variables and rational inverse (1) of [prism.md](prism.md). The [residual curve lemma](residual.md) works for any two integral unimodular forms \(l_1,l_2\) in \(a,s\) with coefficients \(H^{O(1)}\) and \(|l_j|\le Y\), provided \(Z/4\ge V\) in the box. Here \(1\le Y\le H^{O(1)}\).

For precision, rewrite the nonconstant relation \(R(a,s)=0\) of that lemma as \(R^*(l_1,l_2)=0\) of the same degree \(r\). Choose \(b\) among \(0,\ldots,r\) such that the leading homogeneous part of \(R^*\) is nonzero at \((-b,1)\). Put
\[
         f=l_1+b l_2,\qquad h=l_2,\qquad P(h,f)=R^*(f-bh,h).
\]
The coefficient of \(h^r\) is a nonzero constant. Each integer \(f\) thus gives finitely many candidates by a univariate equation, and \(|f|\le(r+1)Y\). Proceed with the five relations in \(f\) and \(a,s,A,B,v\) of the lemma. In the linear case enforce \(P(l_2,f)=0,\ f=l_1+b l_2\) in place of the original two coordinate identities. If all five rational functions are polynomials and all identities hold, the leading term in \(P\) forces \(\deg h\le1\) (including zero polynomials). Then \(a,s\) are affine as well. The original degree contradiction or constant-coordinate recovery applies verbatim. The expected cost on an interval is therefore \(O_\eta(Y^{1/2}H^{\eta+o(1)})\) for any fixed rational \(\eta>0\).

Use the basis from Section 1 and take \(Y\) to be one plus the ceiling of 100 times the larger length. Equation (1) makes this sufficient. It can be computed by rational comparisons of squared lengths. Since \(D_0\ge1\), the \(O(D_0/L)\) bound absorbs the rounding and the cost of reducing the basis.

## 3. Parameters for the cubic search

Use the boxes, notation and direct branches of [prism.md](prism.md), Sections 1–2, with
\[
        x_0=.199,\qquad \lambda=.19898,\qquad
        c=u+(x-x_0)/2,\qquad \xi=x-x_0.
\]
All displayed decimals are exact. Thus in particular \(x\ge x_0\) and \(US>H^\lambda\) in the remaining boxes. In this note \(c\) always denotes the adjusted multiplier exponent. It is not a binomial index.

| Range | Method | Expected exponent at fixed \(H\), up to \(o(1)\) |
|---|---|---:|
| \(c<.0838\) | [Fifth schedule of the variable strip](shape.md) | .19896 |
| \(.0838\le c\le.120\) | Three coordinates and (3) | .19891 |
| \(c>.120\) | [Two different degree bounds](wider.md) with new parameters | .19898 |

For the last range put \(x_*=.199,\ u_*=.120,\ p=.19898\) in [wider.md](wider.md), so \(L=.08402\) there. The degrees, column orders, region split and proof are unchanged. The same first-volume and projected-volume checks are given below.

For the middle range replace the old width exponent by the **constant**
\[
                              p=.15880.
\]
Use the same \(\rho=2^{-\lceil p\log_2 H\rceil}\), the dyadic partition starting at \(1/8\), and exactly the same \(q,A,z,Q,Z,R,\delta\) as in Section 2 of prism.md. For sufficiently large \(H\) the partition fits the endpoints exactly. We check volumes on the slightly larger range \(.0838\le c\le.124\), retaining
\[
    \Delta\ge-O(1/\log H),\qquad \xi\ge0,\qquad
    5\xi/2+3\Delta\le 1-3x_0-c-\lambda+O(1/\log H).
\]
Here \(b\le2x_0+c+\tfrac35(1-3x_0-c-\lambda)+O(1/\log H)<.58\) for sufficiently large \(H\). Hence \(Z/4\ge V\) except possibly for bounded \(H\), where direct search suffices.

In (1)–(3) above take \(U\) to be the lower endpoint of the multiplier interval. Since \(UQ=H^\sigma\), we have
\[
 \begin{aligned}
 D_0&\asymp H^{\beta-p},&
 \lambda-O(1/\log H)&\le\beta\le1-3x_0-c+O(1/\log H),\\
 W/U&\ll H^{1-3x_0-3c-p}\le H^{-.0072},&
 D_0/(UQ)^2&\ll H^{2c-\lambda-p}\le H^{-.10978}.
 \end{aligned}
\]
Thus Section 1 applies. Use the two coprime equations of Section 3 of prism.md, with the new volume checks in Section 4 below, and use Section 2 above for each of their boundedly many residual problems per interval. By (3) the total expected cost per box, including all interval overhead, is
\[
     \ll \rho^{-1}D_0^{1/4}H^{10^{-5}+o(1)}
     \ll H^{(3p+\beta)/4+10^{-5}+o(1)}
     \ll H^{.19891+o(1)}.
\]
In the last step \(\beta\le.3192+O(1/\log H)\). The cost for special factors in \(q\) alone is also covered. The proof of the final exact verification, direct cases and summation is unchanged from [prism.md, Section 5](prism.md#5-total-complexity). In particular \(x_0/(1+x_0)=199/1199\).

## 4. Finite checks

From this directory run

~~~sh
python3 -IB forms.py
python3 -IB shape.py
python3 -IB wider.py --mean
c++ -std=c++17 -O3 -DMEAN_STRIP prism.cpp -o mean
./mean
c++ -std=c++17 -O3 -DMEAN_STRIP alternate.cpp -o audit
./audit
~~~

* [forms.py](forms.py) compares the two-dimensional reduction to a direct search in 544 small intervals. It checks the endpoints, determinant and tail bound. For its range \(1\le t\le2\) and \(T\le\sqrt{D_0}\), there are at most \(18kQ\) nonzero choices of \(i\) and at most \(5T/(3kW)\) endpoints for each, giving the tested constant 30. The outlier from Section 1 rejects a uniform bound. These are diagnostics. Inequality (2) has a proof for the entire range.
* [shape.py](shape.py) gives the parameter margin \(>7225\cdot10^{-9}\). In [wider.py](wider.py) the largest first exponent is \(-1869/400\). Across all 1,026 triples in each piece the largest projected exponents are \(-25599/100000\) (ascending, \(M_O\)) and \(-3358217/100000\) (descending, \(M_O\)). Reusing the first degrees, using ascending at \(U\) or relaxing the factor support each fails a check as in the original experiment.
* For the [three-coordinate calculation](angles.md), use the six vertices at \(c=.0838,.124\) and the anchor \(c=.1039\). With a common scale of \(2\cdot120\,000\,000\) the largest full-volume upper exponent is \(-72888672000\) after scaling. The largest coarse projected value is \(-98496000\) on this scale. With the further factor 32 in the support check the largest value is \(-497664000\), at \((12,5,5)\). The integer bounds of [angles.md](angles.md) still fit signed 64-bit arithmetic with this scale. Dropping \(p\) by .01 makes the first upper bound positive.
* [prism.cpp](prism.cpp) and [alternate.cpp](alternate.cpp) agree on 1,973 coarse, 1,545 unsplit support and 57 split support cases, totaling 3,575. The latter checks the middle vertices directly and uses a different prime. Omitting `-DMEAN_STRIP` replays the earlier parameters. Neither program implements the full listing algorithm.
