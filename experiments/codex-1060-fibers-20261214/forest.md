# Counting along a forest of prime successors

For \(f(n)=\#\{k\ge1:k\sigma(k)=n\}\), the coefficient in the [chain bound](P1060.md) can be taken as
\[
 \log(5459/5000)-\tfrac12\log(709/1000)=0.2597775865\ldots .
\]
In other words, \(\log(1+f(n))\le (0.259778+o(1))\log n/\log\log n\). The [previous refinement](refinement.md) gives \(0.260511\) by processing one prime at a time. The point here is a way to use **all** the odd exponents that compete for one prime, even when the number of competitors is unbounded. This is an informal upper bound for review. The little-o question in [Erdős #1060](https://www.erdosproblems.com/1060) stays open here.

## The forest

Retain the notation and argument of Sections 1 and 2 of the chain bound. Write \(z=\log n/\log\log n,\ M=\log n/\log z,\ a_p=v_p(n)\). Fix the exponents of k on primes up to z. On the remaining primes dividing n we want to cover exponent vectors e with total weight at most \(\lambda^M\), each vector receiving at least \(t^{\sum e_p}\). A cover consists of products of chains with nonnegative weights. A chain at p means that the values \(1+e_p\) are ordered by divisibility. Because each product contains at most one vector from the fiber, and \(\sum e_p\le M/2\), this suffices. Set
\[
 t=709/1000,\qquad \lambda=5459/5000,\qquad u=906/1000,\qquad x=9384/10000.
\]

Use vertices \(z<p<z^2-1\) among the primes dividing n. A vertex p has at most one prime divisor of \(p+1\) above z. Make that divisor its parent if it occurs in n. It is smaller than p and hence also a vertex. When the divisor does not occur in n, \(e_p\) cannot be odd. Thus at every root with odd exponent, \(p+1\) is supported on primes at most z. At each vertex q with children p,
\[
 e_q+\#\{p\text{ child of }q:e_p\text{ odd}\}\le a_q . \tag{1}
\]
Indeed \(p+1\mid\sigma(p^{e_p})\) for every odd exponent. It is enough to use this one unit from each child.

Let \(S=\sum_{p\le z}a_p\log p/\log z\). The number of roots with odd exponent is at most S, since the product of their successors divides the small-prime part of n. We will cover each tree with its **root** odd weights multiplied by x. Undo this modification at cost \(x^{-S}\le\lambda^S\).

For primes \(p\ge z^2-1\) ignore all links. A single prime with capacity c has an ordinary cover with
\[
 Z_c(t)=t+\sum_{i=1}^{\lfloor c/2\rfloor}t^{2i},\qquad
 \text{cost } \max(1,Z_c(t)).
\]
Use the chains of positive j grouped by the odd part of \(j+1\), adding zero to every chain. The least positive elements are 1 and the positive even numbers up to c. Give each chain the weight of its least positive element, padding to 1 when necessary. For \(c=0\) use zero alone. The cost is at most \(\lambda^{3c/2}\) for \(c=1,2,3,4\) by substitution, and for \(c\ge5\) by \(t+t^2/(1-t^2)<\lambda^{15/2}\). Each such prime has \(\log p/\log z\ge3/2\) for large n. Thus all costs fit within \(\lambda^M\) if each tree costs at most \(\lambda^{\sum a_p}\) over its vertices.

## Two versions of a tree cover

We prove the following two statements simultaneously for each rooted subtree, writing \(A=\sum a_p\) over that subtree. Its vectors are constrained by (1) inside the subtree and by the individual capacities.

1. Cover at the original weights. Some products may be marked. In a marked product the subtree root has only odd exponents. If the total unmarked and marked weights are U and V then
\[
 U+uV\le\lambda^A,\qquad V\le D U,\qquad D=Z_4(t)-1.
\]
2. Cover with the subtree root's odd weights multiplied by x. The ordinary cost is at most \(\lambda^A\).

Marks are only a way of keeping track of a guaranteed unit in (1). They give a discount in the accounting, not in the weight a vector actually receives.

For a single coordinate with residual capacity d define
\[
 T_d=\begin{cases}
  1&d\le1,\\
  1+u(Z_d(t)-1)&2\le d\le5,\\
  Z_d(t)&d\ge6 .
 \end{cases}
\]
Both local costs, the first counted with the discount and the second directly, are at most \(T_d\). Indeed for \(2\le d\le5\) take \(\delta=Z_d(t)-1\in(0,D]\), with \(D<t\). For the first version transfer weight \(\delta\) from the chain containing 1 to a copy omitting 0, and mark that copy. Its other entries are odd. This gives \(U=1,V=\delta\). For the second version reduce the weight of the chain containing 1 from t to \(tx\), padding the total to 1 if needed. The cost is at most \(T_d\) since \(t(1-x)\ge(1-u)D\). All other d use the ordinary cover without marks.

## Combining the children

Let c be the capacity at the subtree root q. Assume the two assertions for every child subtree. This also covers leaves by the empty product.

**For \(c\le15\)** take the first version for every child. Multiply their covers, keeping track of the number j of marked children in a product. Discard products with \(j>c\). Otherwise the coordinate at q can be covered with residual capacity \(c-j\), by (1). For either version at q use the corresponding local cover above. The child marks now have no further role. Only a mark placed at q itself is passed on. The new \(V\le DU\) follows by addition.

The resulting cost for either version, with the discount on the first, is bounded by
\[
 \sum_{j=0}^c [X^j]\prod_i(U_i+X V_i)\,T_{c-j}
 =\prod_i(U_i+u V_i)\ \mathbb E[g_c(J)],
 \quad g_c(j)=\mathbf1_{j\le c}\,u^{-j}T_{c-j}.
\]
Here \(g_c(j)=0\) beyond c and J is a sum of independent Bernoulli variables with parameters \(uV_i/(U_i+uV_i)\in[0,P]\), \(P=uD/(1+uD)\). This sum is simply a polynomial identity. The expectation is affine in each parameter separately, so the maximum for a fixed number of children occurs with each parameter 0 or P. Hence only \(J\sim\mathrm{Bin}(k,P)\) needs checking. For \(k\ge\lceil c/P\rceil\) each of its point probabilities at \(0\le j\le c\) decreases on increasing k, since the ratio is \((1-P)(k+1)/(k+1-j)\). It follows by a finite rational check that
\[
 \max_{0\le k\le\lceil c/P\rceil}\sum_{j=0}^{\min(k,c)}
  \binom kj P^j(1-P)^{k-j}u^{-j}T_{c-j}\le\lambda^c
 \qquad (1\le c\le15).
\]
The maximizing k in increasing order of c are 1, 0, 3, 0, 7, 9, 12, 14, 17, 20, 23, 26, 29, 32 and 35. This proves the induction in the first range.

**For \(c\ge16\)** use the second version for every child. For q use the ordinary unmarked cover with t replaced by \(t x\), multiplying its weights by \(x^{-c}\). For a vector with h odd children, the combined extra factor is \(x^{e_q+h-c}\ge1\) by (1). Therefore both versions are covered, at cost within the desired budget since
\[
 tx+(tx)^2/(1-(tx)^2)<(\lambda x)^{16},\qquad \lambda x>1.
\]
This proves both assertions. Use the second one at the actual tree roots, then restore their weights as above.

Run `python3 -IB forest.py` to verify the rational comparisons and the finite reduction. The program also tests actual products of chains and a failure if the large-capacity alternative is omitted. No priority or formal verification claim.
