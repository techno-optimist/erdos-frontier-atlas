# The same exponent for pairs

For any fixed $\theta>1/6$, a bound $O(X^\theta)$ for bad cubic rows implies $O(X^\theta)$ for bad cubic pairs. This applies to $1/5$, $7/36$ and $15/79$.

Discard the bounded cases $n\le28$. Write $n=2^hgv$, $g\in\{1,3\}$, $h\ge2$ as in the cubic note, and let
$$
D=\frac{n-1}{\gcd(3,n-1)},\qquad M=\frac{n-2}{2}.
$$
The integers $D,M,v$ are pairwise coprime. Every surviving column $j$ is a multiple of $v$, gives one of at most two residues modulo each full prime-power component of $D$, and gives one of at most three residues modulo each such component of $M$.

Suppose a row has $k\ge2$ surviving columns. For two of them define their agreement weight to be the sum of $\log Q$ over components $Q$ of $D$ and $M$ on which they agree. The product of those components times $v$ divides their nonzero difference, so the agreement weight is at most $\log(n/v)$.

A component with at most $r$ possible residues partitions the $k$ columns into classes of sizes $b_1,\ldots,b_r$. Among ordered pairs of distinct columns the fraction agreeing is at least
$$
\frac{\sum b_i^2-k}{k(k-1)}\ge\frac{k/r-1}{k-1}.
$$
Averaging and summing over components gives
$$
\log(n/v)\ge\left(\frac12-\frac1{2(k-1)}\right)\log D
+\left(\frac13-\frac2{3(k-1)}\right)\log M
=\left(\frac56-\frac7{6(k-1)}\right)\log n+O(1),
$$
uniformly in $k$, since $D,M$ are each comparable to $n$. Thus for fixed $\delta>1/6$ and $v\ge n^\delta$ there are $O_\delta(1)$ columns per row. Reflecting each column to $n-j$ is optional and does not change the exponent.

Choose $\delta=(\theta+1/6)/2$. The remaining rows have $v<X^\delta$, hence number $O(X^\delta\log X)$ by enumerating $h,g,v$. Each gives $O(2^{\omega(D)})=O_\epsilon(X^\epsilon)$ possible columns by the Chinese remainder theorem, as $D\gg n$. Taking $0<\epsilon<\theta-\delta$ bounds their total by $O(X^\theta)$ as well.

The argument counts even the columns passing only these three necessary congruence tests. It makes no claim about the time needed to find the columns. With $\theta=1/6$ the same reasoning yields $O_\epsilon(X^{1/6+\epsilon})$.
