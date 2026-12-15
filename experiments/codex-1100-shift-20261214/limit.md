# The exponential growth rate exists

Write $g(k)$ for the maximum number of coprime consecutive divisor
pairs of a squarefree integer with $k$ prime factors. Equivalently
give $k$ atoms positive integer weights, require distinct subset sums,
and maximize the number of disjoint consecutive subset pairs in
increasing sum order. A pair is disjoint if the two subsets have
empty intersection.

**Claim.** With
$$
 P(k)=(4k-1)\left(1+\left\lfloor(1+k/2)\log_2 k\right\rfloor\right)
$$
one has
$$
 g(tk+1)\ \ge\ \left(\frac{g(k)}{P(k)}\right)^t
 \qquad(k,t\ge1).
$$
Thus $g(k)^{1/k}$ has a limit $\gamma$, and $g(k)\le P(k)\gamma^k$.
The argument also characterizes $\gamma$ as a supremum of finite
constructions with a single prescribed translation.

## 1. Small integer representatives of any order

For any ordering of the $2^k$ subsets induced by real weights
with distinct subset sums, require the difference of each successive
pair of sums in that order to be at least 1. The actual weights can
be scaled into this polyhedron since there are finitely many strict
inequalities. For positive weights the empty set comes first, hence
every coordinate in this polyhedron is at least 1. Minimizing the
sum of the coordinates gives a nonempty compact optimal face. Take
a vertex, for instance by minimizing the coordinates successively
on that face. Its active constraints span $\mathbb R^k$, as otherwise
a short segment through it would lie in the polyhedron.

Use $k$ independent active constraints as equations with right-hand
side 1. Cramer's rule and multiplication by the absolute determinant
give positive integer weights $w_i$ inducing the same order. Each is
at most $k^{k/2}$ by Hadamard's determinant inequality, since all
entries in all numerator matrices have modulus at most one.

This proves that prime logarithms can be replaced by small integers.
Conversely any positive integer weights $w_i$ with distinct subset
sums give the same order as prime logarithms by choosing distinct
primes $2^{kw_i}<p_i<2^{kw_i+1}$ using Bertrand's postulate.
The error of any subset sum of the base-two logarithms relative
to $k\sum w_i$ lies in $[0,k)$, preserving all comparisons.
Also $g$ is nondecreasing by adjoining a prime larger than the full
previous product.

**Elementary alternative.** If only the order $P(k)=O(k^2\log(k+1))$
is wanted, no polyhedron is needed. A sufficiently large dilation
and rounding gives some positive integer representative because the
list of strict comparisons is finite. Of the occupied dyadic gap
intervals in Section 2 take those with even index, choosing one
gap from each. Successive chosen gaps increase by a factor greater
than two, so each exceeds the sum of its predecessors. The $2^s$
subset sums of this list of $s$ gaps are distinct. But each gap is
a signed sum of the $k$ atom weights with coefficients in
$\{-1,0,1\}$, hence $2^s\le(2s+1)^k$. Consequently
$s=O(k\log(k+1))$, for instance $s<8k\log_2(2k)$ by substitution
and monotonicity of $\log(2s+1)/s$. Repeat for the odd indices.
Thus Section 2 can use $16k\log_2(2k)$ in place of the second
factor of $P(k)$.

## 2. Rounding many gaps to a common translation

Take such small integer weights for an extremal order. For any
vector $w$ put $w(X)=\sum_{i\in X}w_i$. The $g(k)$ positive gaps
$w(Y)-w(X)$ of disjoint adjacent pairs $(X,Y)$ lie between 1 and
$k^{1+k/2}$. Choose one dyadic interval $[h,2h)$ with $h=2^j$,
$j\ge0$, containing at least $g(k)$ divided by the second factor of
$P(k)$ of these gaps.

Perform Euclidean division
$$
                2k w_i=h a_i+b_i,\qquad 0\le b_i<h .
$$
In each fiber $a(Z)=u$, distinct subsets have distinct values
$b(Z)$ and their original sums differ by less than $h/2$. For
each chosen pair $(X,Y)$ this means that $X$ uniquely maximizes
$b$ in its fiber. Any larger sum in that fiber would lie strictly
between the adjacent sums. Likewise $Y$ uniquely minimizes $b$
in its own fiber. Furthermore
$$
                  k<a(Y)-a(X)<5k
$$
by $0\le b(Z)<kh$. Retain a common value $T$ of this integer
difference. There are at least $g(k)/P(k)$ pairs left, all with
distinct values $a(X)$ by uniqueness of the maximizing subset and
of its successor.

## 3. Product construction

The following uses only nonnegative integer vectors $a,b$ for
which $Z\mapsto(a(Z),b(Z))$ is injective, and $T$ a positive
integer. Let $m$ be the number of values $u$ such that both fibers
$u,u+T$ of $a$ occur and the $b$-maximizer at $u$ and $b$-minimizer
at $u+T$ are disjoint. Assume $m\ge1$. The rounding step gives
$m\ge g(k)/P(k)$ in its application.

Let
$$
 R=1+\sum_i a_i,\quad S=\max(2,1+\sum_i b_i),\quad
 Q=S^t,\quad D=T\sum_{j=0}^{t-1}R^j.
$$
Here $R\ge2$. Give the $tk$ ordinary atoms and a single special
atom the respective positive integer weights
$$
       2Q R^j a_i+ S^j b_i\quad(0\le j<t),\qquad 2QD-Q .
$$
Positivity follows from injectivity for the empty set and each
singleton. Ordinary sums have form $2QA+B$ with $0\le B<Q$.
The base-$R$ digits of $A$ are the individual $a$ sums of the
chosen subsets in each copy and the base-$S$ digits of $B$ are
the respective $b$ sums. This encodes each ordinary subset uniquely.
At any leading value $L$, ordinary sums lie in
$[2QL,2QL+Q-1]$ and sums using the special atom lie in
$[2QL-Q,2QL-1]$. These blocks are disjoint and ordered.

Choose in each copy one of the $m$ successful values $u_j$ and
put $A=\sum_j u_j R^j$. Then $L=A+D$ has digits $u_j+T$ without
carries. The last shifted sum in block $L$ and first ordinary sum
there are adjacent. They use respectively the maximizing subsets
at the $u_j$ and minimizing subsets at the $u_j+T$, by independent
optimization of each $b$ digit. They are thus disjoint. The special
atom occurs only on the first side. The $m^t$ choices give distinct
blocks. This proves $g(tk+1)\ge m^t$ and the claim.

## 4. Passing to the limit

Fix $k$ and take $t=\lfloor(n-1)/k\rfloor$. Monotonicity gives
$$
 \liminf_{n\to\infty}g(n)^{1/n}
   \ge m^{1/k}\ge (g(k)/P(k))^{1/k}
$$
for the rounded data. Since $P(k)^{1/k}\to1$, taking the limsup
in $k$ proves existence. The limit equals the supremum of $m^{1/k}$
over all finite data in Section 3 by the same two inequalities.
The estimate $g(k)\le P(k)\gamma^k$ follows for every $k$.

This argument gives no analogous control when bounding the integer
itself by $x$. For fixed finite data, the special atom already has
weight at least $S^t$, and Bertrand's realization above makes the
logarithm of the integer exponential in $t$. The construction gives
only exponentially many pairs in $t$, so it is too sparse to reach
a positive multiple of $\log x/\log\log x$ in their logarithm.
