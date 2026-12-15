# A deterministic divisor search on the residual curves

**Proposed theorem.** A deterministic algorithm produces a superset of the bad cubic rows through \(X\) in \(O(X^{101/601}(\log X)^{O(1)})\) bit operations. A bad row is an \(n\) for which some \(4\le j\le n/2\) makes the gcd of \(\binom n3,\binom nj\) a power of two. The [faster algorithm for exact pairs](mean.md) uses randomness. Here it is essential that we can stop before checking every candidate row for a bad pair.

The new ingredient works for any fixed-degree polynomial. It makes the cost of the rational-function exception in the [residual curve lemma](residual.md) comparable to the cost of the nonlinear branches.

## 1. Divisor values in an interval

**Lemma.** For \(H\ge2\), let \(I\) be an interval of \(K\ge1\) consecutive integers. Let \(P\in\mathbb Z[x]\) be primitive of fixed positive degree \(d\), and \(N\) a positive integer. Suppose the endpoints, coefficients and \(N\) have \(O(\log H)\) bits. We can deterministically list every \(x\in I\) with \(P(x)\ne0\) and \(P(x)\mid N\) in
\[
                  K^{1/2} H^{o(1)}
\]
bit operations.

**Product test.** For any interval of length \(k\le K\) and any \(1<R\le N\), test for a value sharing a prime with \(R\). Use the block construction of Pollard and Strassen, as in [Costa and Harvey, Section 1](https://arxiv.org/pdf/1201.2116#page=2). Take \(w=\lfloor\sqrt k\rfloor\). Over \(\mathbb Z/R\mathbb Z\) form
\[
                       F(X)=\prod_{i=0}^{w-1} P(X+i).
\]
Evaluate at the starting points of the \(\lfloor k/w\rfloor\) full blocks. Take gcds with \(R\), handling the last incomplete block directly. A zero value of \(P\) counts here. The test costs \(O_d(\sqrt k(\log H)^{O(1)})\) bits of work. For clarity, a product tree and a remainder tree with monic node polynomials suffice. No distinctness of the evaluation points modulo a prime is needed. Polynomial multiplication in degree \(t\) costs \(O(t(\log H)^{O(1)})\) by packing coefficients with room for carries and using fast integer multiplication. Division by a monic polynomial uses series inversion of its reversal starting with 1, doubling precision by \(g\mapsto g(2-fg)\). Thus the same bound applies per tree level with \(t=O_d(\sqrt k)\).

**Small primes.** Extract all prime powers of \(N\) whose **prime** is at most \(K\). For \(K\ge2\) apply the product test with \(P(X)=X\) on \([2,K]\), starting at \(R=N\) and stopping if \(R=1\) or the test fails. When the test succeeds, bisect to find the first hit. This integer is prime, since any proper prime factor shared with \(R\) would be an earlier hit. Remove its full power and repeat. There are \(O(\log H)\) iterations. Now solve \(P(x)=\pm e\) by deterministic univariate factorization for each positive divisor \(e\) of the extracted part, including 1. This handles every divisor value supported on small primes, by the usual \(H^{o(1)}\) divisor bound.

**Large primes.** Unless the remainder \(R=1\), use the product test on \(I\) with this modulus and the original \(P\), bisecting only positive tests. At singletons test the requested divisibility exactly. Every prime \(p\mid R\) exceeds \(K\), so the inputs are distinct modulo \(p\). Primitivity bounds hits by \(d\) per prime, counting roots without multiplicity. Thus each depth has \(O(1+d\log H)\) active nodes, even when \(P\) has multiple roots or zeros. We never have to factor \(R\). This proves the lemma.

If \(N_1(x)/D_1(x)\) is a rational function in lowest terms with integral coefficients and nonconstant denominator, apply the lemma to the primitive part of \(D_1\) and \(N=|\operatorname{Res}(N_1,D_1)|\). Every nonzero denominator at an integral input with integral output divides this integer by the integral resultant identity. Filter the listed inputs directly. The remaining operations in [residual.md](residual.md) and its [change of coordinates](mean.md) are deterministic, using [Taylor expansion](curves.md) for degree at least two. This gives the same \(O_\eta(Y^{1/2}H^{\eta+o(1)})\) bound for a superset of rows, deterministically.

## 2. The modified schedule

Use the reduced [boxes and direct cases](prism.md) with
\[
   x_0=.202,\qquad \lambda=.20198,\qquad c=u+(x-x_0)/2 .
\]
We need treat only \(x\ge x_0,\ US>H^\lambda\). In every branch output \(2Hv\) for each possible \(v\) retained, without exact pair verification.

**Small multipliers, \(c<.0742\).** Use [shape.md](shape.md) with \(x_*=.202,\ u_*=.0742,\ p=.20198\). In (2) there replace \(1/6\) by \(1/5\). Indeed the [degree-fifteen lemma](fifteen.md) and [deterministic projection](shortlist.md) give a cost per class bounded by
\[
 H^{10^{-5}+o(1)}\max\{V,S,(H/(K2^t))^{1/3}\}^{1/5}
\]
using only the last projection test, with threshold fifteen. Here \(K\) again denotes the dyadic endpoint for \(B\).

The determinant proof still applies with the modified \(r\). We have
\[
 .04<p-u_*-\max(x_*+2u_*,1-3x_*)/5
      \le r\le p-x_*/5+O(1/\log H)<.17 .
\]
For the lower bound one may first set \(\tau=0\) and maximize \(u\) at a given \(x\). Then \(r\) increases along \(u=u_*-(x-x_*)/2\) with slopes \(3/10\) and \(9/10\). The worst \(u\)-slope of \(r\) at fixed \(x\) for the monotonicity argument is now \(-3/5\). Since \(g'(r)>.109\) and \((3/5)\cdot.109>49159/1277952\), the margin is still minimized at the same corner, up to the vanishing box perturbations. It is greater there than \(19501\cdot10^{-9}\). Thus the total cost in this range is \(H^{.20199+o(1)}\).

**Transition, \(.0742\le c\le.086\).** Use Sections 1–3 of [prism.md](prism.md) with the new \(x_0,\lambda,c\), constant \(p=.15780\), and the new volume checks below. Use the elementary integer coordinates \(a,s-b_0a\) from its Section 4. They have sizes
\[
 \ll U+UQ\rho\ll H^{\max\{.086,\ 1-3x_0-2\cdot.0742-p\}}
        = H^{.0878}.
\]
Indeed \(\sigma=1-3x_0-2c-2(x-x_0)-3\Delta\). The bound \(b<.58\) used for recovery follows from the same computation as [mean.md](mean.md) with these parameters. Section 1 above and the residual curve lemma now cost a total of
\[
             H^{.1578+.0878/2+.00001+o(1)}
                     = H^{.20171+o(1)}
\]
per cell.

**Larger multipliers, \(c>.086\).** In [mean.md](mean.md) the adjusted exponent is \(u+(x-.199)/2=c+.0015>.0838\). Thus the middle or large case there applies with all its hypotheses, including the lower bound on \(US\). By Section 1 above the middle case can output its superset deterministically. The large case was already deterministic. Both costs are \(O(H^{.199})\) for large \(H\).

All costs for the nondirect cells have strict power slack from \(H^{.202}\). Summing the direct and remaining cases as in [prism.md](prism.md) and allowing polynomial logarithmic overhead gives the claimed exponent \(.202/(1+.202)=101/601\).

## 3. Replay

~~~sh
python3 -IB batch.py
python3 -IB shape.py
c++ -std=c++17 -O3 -DLOW_STRIP prism.cpp -o low
./low
c++ -std=c++17 -O3 -DLOW_STRIP alternate.cpp -o cross
./cross
~~~

For the transition calculation use the conventions of [angles.md](angles.md), now with endpoints .0742 and .086 and midpoint .0801. As in [mean.md](mean.md) the scale is \(2\cdot120\,000\,000\). The largest full bound after scaling is \(-33067872000\). The coarse method passes 1,574 triples, with largest scaled bound \(-20640000\). All 2,001 remaining support checks succeed without a split. With a further factor 32 the largest result is \(-163310592000\) at \((13,4,5)\). Dropping the width exponent by .01 fails.

The [block replay](batch.py) checks all 662 hits in 256 small linear and quadratic examples against exhaustive evaluation. It uses ordinary small polynomial arithmetic to check the search, including repeated roots, signed values, a final incomplete block and the need for the small-prime case. This tests the logic of the lemma. No end-to-end implementation of the asymptotic algorithm is provided.
