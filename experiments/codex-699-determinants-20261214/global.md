# Eight columns for the cubic case

**Proposition.** The number of bad cubic rows through $X$ is $O(X^{15/79})$. The same holds for pairs by [the agreement bound](pairs.md). This estimate concerns counts only. The listing algorithm retains its original exponent $1/5$.

Take $H,g,n,v,A,B,a,s$ and the complementary approximation from [interpolation](interpolation.md), with
$$
 V\le v<2V,\quad S\le s<2S,\quad
 a^2 S<27H/V^3,\quad |A-F(s)|\le E=\frac{9}{aV^2},\quad
 F(s)=(H^2s/a)^{1/3}.
$$
All dyadic subdivision below uses powers of two. Each fixed $H,V,a,s$ contributes $O(1)$ rows. Put $Y=H^{1/64}$. Pay $O(Y^{15})$ for all $v$ below $Y^{15}$ and its straddling interval. We henceforth have $V\ge Y^{15}$. The finitely many small $H$ can be absorbed in implied constants. Assume $Y$ large, so every $s$ in a fixed cell has at most one integer $A$.

## 1. A local rational curve

Write $Z=F(S)$, $\delta=E/Z$, $T=S^{13}Z^3$. Form the integer matrix of evaluations at our points $(s,A)$ with columns
$$
 1,s,s^2,s^3,s^4,A,sA,s^2A.
$$
On a subinterval of length $SR$, $0<R\le1$, every eight-row determinant is
$$
 \ll T\big(R^{28}+\delta R^{21}+\delta^2R^{16}+\delta^3 R^{13}\big).
$$
Indeed, scale to $t=s/S$, $A/Z=t^{1/3}+\epsilon_s$, $|\epsilon_s|\le\delta$. Expand by rows into smooth and error parts. With $i$ error rows, a Laplace expansion in those rows gives minors of order $i$ from the last three columns, bounded by $O(\delta^i R^{\binom i2})$ by their polynomial Vandermonde factor. Each complementary minor is $O(R^{\binom{8-i}2})$ since its functions have uniformly bounded derivatives through order seven on $[1,2]$. To see this, replace successive rows by divided differences on initial segments, dividing the determinant by the product of pairwise differences. The resulting entries are bounded by the mean value theorem. More than three error rows contribute zero.

Consequently we can partition into
$$
 O\left(1+T^{1/28}+(T\delta)^{1/21}+(T\delta^2)^{1/16}
                    +(T\delta^3)^{1/13}\right) \tag{1}
$$
intervals, on each of which every such determinant has magnitude below one, hence vanishes. On each interval with at least eight inputs there is a common relation
$$
 Q(s) A=P(s), \qquad \deg Q\le2,\quad \deg P\le4,\quad Q\ne0.
$$
The coefficients may be chosen integral of size $H^{O(1)}$, by taking signed maximal minors on independent columns and one extra column. If $Q$ vanished identically a nonzero quartic would vanish at eight points. Cancel the polynomial gcd over the rationals, discarding at most two input roots. The resulting integer coefficients can still be taken of polynomial height in $H$, for instance by the Euclidean algorithm in bounded degree, clearing denominators. In the case $P=0$ the same conclusion holds with $Q=1$.

## 2. Away from the critical scales

If reduced $Q$ is nonconstant, then $Q(s)$ divides a fixed nonzero integer of magnitude $H^{O(1)}$ by the integer Bézout identity for the resultant of $P,Q$. There are $O_\epsilon(Y^\epsilon)$ signed divisors, each arising at at most two inputs. Here and below an arbitrarily small fixed $\epsilon>0$ is allowed by the standard elementary divisor bound.

If $Q$ is constant, $A$ is a polynomial of degree at most four on this set. Since
$$
 E/(Z/S^4)\ll H^3/(a^8V^{13})\ll Y^{-3},
$$
every fourth divided difference on distinct inputs is nonzero and $O(Z/S^4)$, as in [interpolation](interpolation.md). Thus five inputs force the degree to be exactly four. For $a>Y^2$ we have $S\le 27Y^{15}$. Now $E S^5/Z \ll Y^{-3} a^{-8} S \ll Y^{-4}$, so the fifth divided difference is also nonzero on any six distinct inputs. This excludes quartics with six inputs.

For $a\le Y^2$, refine the partition by a further $O(1+Z^{1/4})$ equally spaced cuts. On an interval of length $W\le c S/Z^{1/4}$ containing five distinct integers on a quartic, its leading coefficient $\ell$ has $0<|\ell|W^4\le Cc^4<1/2$. To see that only $O(\log Y)$ such points are possible, evaluate the columns $s^i A^j$ for $0\le i<4$, $0\le j\le r$ at $m=4(r+1)$ points. The resulting determinant has absolute value
$$
 |\ell|^{2r(r+1)}\prod_{u<v}|s_u-s_v|
 \le (|\ell|W^4)^{2r(r+1)} W^{6(r+1)}.
$$
This follows by the distinct degrees $i+4j$. The determinant is a nonzero integer, whereas the displayed upper bound falls below one for $r$ a sufficiently large constant times $\log Y$, since $W\le 27Y^{19}$. Thus $O_\epsilon(Y^\epsilon)$ per interval holds in the polynomial case too.

## 3. The sums

Put $D=V/Y^{15}\ge1$ and $S_*=27Y^{19}D^{-3} a^{-2}$. Then $S\le S_*$, $Z\ll Y^{49}D^{-1}a^{-1}$ and
$$
 T\delta^i \ll Y^{394-79i} D^{-42-i} a^{-29}
          (S/S_*)^{14-i/3},\qquad i=0,1,2,3.
$$
Indeed $T\delta^i=S^{13}Z^{3-i}E^i$. Sum the respective roots with denominators $28,21,16,13$ over dyadic $S,V$ and over all positive integers $a$. Each sum is geometric in $S,V$ and the exponent of $a$ is strictly less than $-1$. The four resulting powers of $Y$ are
$$
 394/28,\quad 315/21=15,\quad 236/16,\quad 157/13.
$$
The initial $1$ of (1) is absorbed by $T^{1/28}$. The extra cuts for $a\le Y^2$ likewise have summable $S,V$ factors and total
$$
 \ll Y^{49/4}\sum_{a\le Y^2}a^{-1/4}\ll Y^{55/4}.
$$

The only potential loss from $Y^\epsilon$ is in the second term. Let $\eta=10^{-4}$. Call a cell critical if
$$
 D\le Y^\eta,\qquad a\le Y^\eta,\qquad S/S_*\ge Y^{-\eta}.
$$
Outside these cells at least one of the three sums saves a fixed positive power in the second term, by summing the corresponding tail. For instance the $a$-tail saves $Y^{-8\eta/21}$, the $D$-tail saves $Y^{-43\eta/21}$ and the $S$-tail saves $Y^{-(14-1/3)\eta/21}$. Choose $\epsilon<8\eta/21$.

In a critical cell, for sufficiently large $Y$ the scales $S,Z,E$ lie within $0.001$ in base-$Y$ exponent of $19,49,-30$ respectively. Refine the partition from (1) so intervals have length at most $Y^{4.01}$, at an additional cost $O(1+S/Y^{4.01})$ per cell. Summed over the critical cells this additional term is $O(Y^{14.99})$ by the $S_*$ bound, with $1$ absorbed as before. The [local lemma](local.md) gives $O(1)$ points on each such interval, without the $Y^\epsilon$ factor. Thus the cost for all $v$ for this $H$ is $O(Y^{15})$.

Finally sum $\min(H^{15/64},X/H)$ over the two geometric progressions of $H$, splitting at $X^{64/79}$. This gives $O(X^{15/79})$.
