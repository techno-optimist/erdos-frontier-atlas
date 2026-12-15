# Which k incomparable exponents give the smallest LCM?

An extremal problem suggested by [Erdős #1060](https://www.erdosproblems.com/1060). A set of positive integers is **primitive** if no member divides a different member. For an integer \(q\ge2\), put
\[
 L_q(B)=\operatorname{lcm}_{b\in B}(q^b-1),\qquad
 W(B)=\sum_{d\mid b\ \mathrm{for\ some}\ b\in B}\varphi(d).
\]
The second quantity counts the distinct complex roots of unity whose orders divide at least one member of B. It is also the degree of the polynomial LCM. The following proposed result gives exact minima over **all primitive sets of size k**, for both questions. It is separate from determining which sets occur in the inverse problem.

## The construction

Index a list of positive integers by \(m\ge1\) coprime to 6 and \(i\ge1\). In the integer LCM problem use
\[
 R_{m,i}(q)=\prod_{a+b=i-1,\ a,b\ge0}\Phi_{m2^a3^b}(q)
\]
with \(\Phi_d\) the d-th cyclotomic polynomial. In the degree problem use
\[
 D_{m,i}=\varphi(m)d_i,\qquad
 d_1=1,\quad d_i=4\cdot3^{i-2}-2^{i-2}\quad(i\ge2).
\]
In either list take the k smallest entries with multiplicity, breaking ties arbitrarily. Let \(r_m\) count the selected entries with label m.

**Theorem.** For the integer list, their product is the minimum of \(L_q\). For the degree list, their sum is the minimum of W. In each case an optimizer is
\[
 \boxed{\quad B=\bigcup_{m:r_m>0}
 \{m2^a3^b:\ a+b=r_m-1,\ a,b\ge0\}.\quad} \tag{1}
\]
In fact these are all optimizers. For example in base two the first five factors are 1, 21, 31, 127 and 1095. The fourth step gives \(\{2,3,5,7\}\). At the fifth step both 2 and 3 leave, replaced by 4, 6 and 9. The new minimum is \(90{,}531{,}315\).

## Why the layers fit

Use additive weights \(w(d)=\log_q\Phi_d(q)\) or \(w(d)=\varphi(d)\). For the former the objective is \(\log_q L_q(B)\). In both cases the objective is the sum of w over the divisor closure of B. Indeed
\(\gcd(q^a-1,q^b-1)=q^{\gcd(a,b)}-1\).
Use inclusion-exclusion for the LCM, valid at each prime valuation because the maximum is the inclusion-exclusion sum of minima. Expanding each gcd by cyclotomic factorization counts each d in the union once. This familiar strong-divisibility argument does not assume that cyclotomic values are coprime. See also [Akiyama on the inclusion-exclusion identity](https://math.tsukuba.ac.jp/~akiyama/papers/Strong_priv.pdf).

Within each m, record \(m2^a3^b\) by its lattice point \((a,b)\). A primitive set with r points in this slice has distinct first coordinates and distinct second coordinates. In increasing order of a the b's strictly decrease. Thus the points dominate \((j,r-1-j)\) coordinatewise, for \(0\le j<r\). Their divisors in the slice already fill the staircase \(a+b<r\). Any excess point has positive cost, even though \(w(1)=0\) at \(q=2\).

The cost of layer i is \(\ell_{m,i}=\log_q R_{m,i}\) or \(D_{m,i}\) respectively. The degree formula follows by summing \(\varphi(2^a)\varphi(3^b)\) on a diagonal. Equivalently its generating series indexed from 0 is
\[
 \frac{(1-z)^2}{(1-2z)(1-3z)}.
\]
Thus every set pays at least the k smallest costs. It remains to show they can all be taken simultaneously. The two inequalities that do this are
\[
 \ell_{m,i}<\ell_{m,i+1},\qquad
 \ell_{m,i+1}<\ell_{n,i}\quad(m\mid n,\ n>m,\ (n,6)=1). \tag{2}
\]
For degree, consecutive ratios \(d_{i+1}/d_i\) lie between 3 and \(10/3\), while \(\varphi(n)/\varphi(m)\ge4\). For integer values see below.

The first inequality means the selected layers in each slice are an initial interval. The second gives \(r_m>r_n\) whenever \(m\mid n\) properly and \(r_n>0\). Therefore (1) is primitive. Every divisor in another slice lands inside its selected staircase, so no further cost is incurred. This also proves the optimizer characterization, since any excess beyond the prescribed staircase within a nonempty slice strictly increases cost.

## Checking (2) at integer bases

Möbius inversion gives
\[
 \left|\log_q\Phi_d(q)-\varphi(d)\right|
 \le-\log_q\prod_{h\ge1}(1-q^{-h})<2 .
\]
At \(q=2\) the product is at least \((1-1/2)(1-1/4)(1-\sum_{h\ge3}2^{-h})=9/32\). At \(q\ge5\) the error is less than \(1/4\) by the product bound \(1-1/(q-1)\). In particular the lists are locally finite. For instance \(\varphi(m)\ge\sqrt{m/2}\), by the prime-power formula.

The error for comparing layers i and \(i+1\) is less than \(2(2i+1)\), or \((2i+1)/4\) for \(q\ge5\). In the first comparison the degree gap is \(\varphi(m)(d_{i+1}-d_i)\). In the second it is at least \(\varphi(m)(4d_i-d_{i+1})\). These two sequences of lower bounds at \(m=1\) start
\[
 2,7,22,68,\ldots\qquad\text{and}\qquad 1,2,8,28,\ldots
\]
and at least double from the second term. So the quarter-error bound suffices for all i, and the larger error bound suffices from \(i=4\).

For clarity, here is the full exception list where the degree gap is below \(2(2i+1)\), at bases 2 through 4.

| Comparison | m | n | i |
|---|---:|---:|---|
| Same slice | 1 |  | 1, 2 |
| Different slices | 1 | 5 | 1, 2, 3 |
| Different slices | 1 | 7 | 1, 2 |

Indeed \(\varphi(m)\ge6\) suffices to clear all comparisons. The other m coprime to 6 are 1 and 5, and a proper multiple of 5 coprime to 6 has totient at least 20. For \(m=1\) in the second comparison the necessary totient is below 9 at \(i=1\), below \(20/3\) at \(i=2\), and below \(46/10\) at \(i=3\). These give exactly the table. All 21 comparisons follow by direct multiplication. For example at \(q=2\) the first two cross checks for 5 are \(21<31\) and \(1095<1661\). The script below verifies each strict inequality with integers.

## The common asymptotic

Let
\[
 H=\frac{4}{21}\frac{\zeta(2)\zeta(3)}{\zeta(6)}
     \left(1+\sum_{j\ge0}\frac1{4\cdot3^j-2^j}\right)
   =0.54769370\ldots .
\]
Then, uniformly in integer \(q\ge2\),
\[
 \min W(B)\sim\min\log_q L_q(B)\sim \frac{k^2}{2H}.
\]
Here is a proof of the counting input, a restricted form of the [classical totient distribution estimate](https://www.cambridge.org/core/journals/compositio-mathematica/article/sur-la-repartition-des-valeurs-de-la-fonction-deuler/67E5FBE62E30BD4C570D548E06ACF442).

Put \(g(m)=m/\varphi(m)\). Replacing it by the product \(g_Y\) over primes at most Y makes it periodic. Both g and \(g^2\) have bounded partial means by expanding their Euler factors as nonnegative divisor sums. Indeed for the square the sum of coefficients divided by the divisor is at most
\(\prod_p(1+((1-1/p)^{-2}-1)/p)<\infty\).
The mean difference \(g-g_Y\) is uniformly small as Y grows by the same tail estimate. For \(m>KX\), the number satisfying \(m\le Xg(m)\) is \(O(X/K)\) by the second moment on dyadic intervals. Up to KX, at most \(o_Y(1)KX/\epsilon\) indices have \(g-g_Y>\epsilon\). For the others use \(g_Y\) and \(g_Y+\epsilon\) to sandwich the cutoffs. For each fixed Y the count with \(m\le Xg_Y(m)\), \((m,6)=1\), divided by X tends to the periodic mean of \(g_Y\mathbf1_{(m,6)=1}\), by summing residue classes. Adding \(\epsilon\) changes this limit by at most \(\epsilon\). Taking X and then Y large, then \(\epsilon\) small and K large, gives
\[
 \#\{m:(m,6)=1,\ \varphi(m)\le X\}
 \sim X\,\tfrac13\prod_{p>3}(1+1/(p(p-1)))
 =X\,\tfrac4{21}\frac{\zeta(2)\zeta(3)}{\zeta(6)} .
\]
The dyadic argument also gives an \(O(X)\) bound. Sum with \(X/d_i\) in place of X, using \(\sum1/d_i<\infty\), to obtain \(HX+o(X)\) layer costs at most X in the degree list. Replacing those costs by the log list makes errors below \(2i\) each. For fixed i this has no effect on the limiting count divided by X, and the remaining tail after index J is \(O(X\sum_{i>J}1/d_i+\sum_{i>J} i/d_i)\). Thus the k-th cost in both lists is asymptotic to \(k/H\), proving the formula by summation.

The prime decomposition is related to the divisibility lattices in [Liu, Pach and Palincza](https://arxiv.org/abs/1805.06341) on counting primitive sets. The objective here is the cost of a divisor closure. Run `python3 -IB staircase.py` for the small comparisons, independent exhaustive minima, constant enclosure and omitted-hypothesis tests. See [the application to inverse divisor sums](cliques.md). This argument is for review. No priority claim.
