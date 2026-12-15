# Three coordinates for the cubic case

**Proposed theorem.** A Las Vegas algorithm outputs all pairs
\[
 8\le n\le X,\quad 4\le j\le n/2,\quad
 \gcd\left(\binom n3,\binom nj\right)\ \text{a power of two}
\]
in expected \(X^{19999/119999+o(1)}\) bit operations. In particular both this complexity and the number of pairs are \(O(X^{1/6})\). This is a theoretical algorithm with very large constants. It leaves open whether there is even one such pair.

## 1. Where the third coordinate enters

Use the [first listing argument](listing.md), Sections 1–2, for the reductions, box filters, computational model and recovery from \(a,s\). We use the reduced convention throughout. The dyadic lower endpoints of \(v,a,B,s\) are \(V,U,K,S\). Write
\[
\begin{aligned}
 x&=\log_H V,& u&=\log_H U,& b&=\log_H K,&
 \Delta&=b-2x-u,\\
 \alpha&=1+x-b,& \sigma&=1-3x-2u-3\Delta,&
 \beta&=\sigma+u,& \chi&=1+x-\Delta.
\end{aligned}
\]
In particular \(S\asymp H^\sigma,\ Z=HV/K=H^\alpha,\ Z/4\le A\le 2Z\). Recall
\[
 AB=Hv-1,\qquad aAv^2=d+B^2s,\qquad
 aA^3=d\ell^2+H^2s,\qquad (a,s)=1 .
\]
The two-variable method uses \(q=s/a\) and \(A\). Retain also
\[
                      z=v/B .
\]
These two fractions are in lowest terms by primitivity and \(AB=Hv-1\). The identity \(Hz-A=1/B\) has two uses. First, \(A\) and \(Hz\) track the same cube root to high precision. Second, the three coordinates distinguish all the points at fixed \(H,d\), with an inverse given by rational functions
\[
 B=\frac1{Hz-A},\quad v=zB,\quad
 a=\frac{d(Hz-A)^2}{Az^2-q},\quad s=qa .                         \tag{1}
\]
Both denominators are nonzero at every desired point.

Set
\[
 x_0=.19999,\quad \lambda=.19998,\quad
 c=u+(x-x_0)/2.
\]
When \(X/(2H)\le H^{x_0}\) use all \(1\le v\le X/(2H)\). Otherwise list directly the smaller shells \(V<H^{x_0}\). In the remaining cells enumerate \(a,s\) directly if \(SU\le H^\lambda\). For larger products use the following schedule.

| Range | Argument |
|---|---|
| \(c<.082\) | [Variable strip width](shape.md) with fixed multiplier and degree eighteen |
| \(.082\le c\le.114\) | Sections 2–5 below |
| \(c>.114\) | [Larger bivariate lattices](wider.md) |

The overlap of the auxiliary estimates is deliberate. There is no rounding of \(c\) in the algorithm. Comparisons use integer powers after clearing rational denominators.

## 2. The middle range

Throughout this range put
\[
     p=.19994-c/2,\qquad \gamma=b+x .
\]
The box filters and the lower bound for \(SU\) give
\[
\begin{split}
 .082\le c\le.114,\quad \xi=x-x_0\ge0,\quad
 \Delta\ge -O(1/\log H),\\
                5\xi/2+3\Delta\le1-3x_0-c-\lambda+O(1/\log H).
                                                               \tag{2}
\end{split}
\]
In fact \(\beta=1-3x_0-c-5\xi/2-3\Delta\). All weights used for partitions are bounded away from zero here.

Put \(Q=Z^3/H^2\), \(R=V/K=Z/H\), \(\delta=16/(UZV^2)=16H^{-\chi}\). We have a parameterization
\[
 q=Q t^3,\qquad A=Z(t+\delta E),\qquad z=R(t+\delta F),
       \qquad 1/8\le t\le4,\quad 0\le E,F\le1.                \tag{3}
\]
Indeed \(0\le A-(H^2q)^{1/3}\le12/(UV^2)\) by the first listing argument. Also \(1/B\le4/(UV^2)\) by the filter \(4K\ge UV^2\). Use a direct search if \(\delta>1/8\), possible only for bounded \(H\).

Partition \(t\) into \(O(H^p)\) intervals of length at most \(\rho=2^{-\lceil p\log_2 H\rceil}\). On each write \(t=t_0+\rho T,\ 0\le T\le1\), with dyadic left endpoint \(t_0\). We will exhibit two coprime polynomial equations for each relevant part of the solution set on the interval. They cut the three-dimensional search down to curves. A rotation of the two small integer coordinates \(s,a\) makes these curves affordable.

## 3. Two equations

For nonnegative \((m,i,k)\) use every monomial in \(q,A,z\) of degrees at most \(m,i,k\) separately. Define \({\cal L}_{m,i,k}P\) to be the real coefficient vector in \(T,E,F\) obtained by the substitution (3) in
\[
                              U^m K^k P(q,A,z).
\]
All matrices are rational and have full column rank, by algebraic independence of the three substituted coordinates. Use the coefficients of \(T^r E^s F^t\) with \(0\le s\le i,\ 0\le t\le k,\ 0\le r\le 3m+i+k-s-t\). In a row index only, \(s,t\) denote exponents. Use
\[
        (D,I,J)=(24,11,11),\qquad
        N=(D+1)(I+1)(J+1)=3600,\qquad
        \Lambda={\cal L}_{D,I,J}\mathbb Z^N.
\]
Write \(M\) for the number of coefficient rows. At a desired point, evaluation of a lattice vector multiplied by \((a/U)^D(B/K)^J\) is integral. Since all three substituted arguments lie in \([0,1]\) in the variables \(T,E,F\), norm below \(2^{-D-J}/\sqrt M\) forces vanishing there.

The [volume calculation](angles.md) shows \(\operatorname{covol}\Lambda\ll H^{-\epsilon_0}\) for some absolute positive \(\epsilon_0\), in the real span. Thus lattice reduction gives a nonzero integral polynomial vanishing at every desired point in the interval. Factor over \(\mathbb Q\). As in the first listing argument the bounded-degree substitution by distinct powers of one variable and exact testing of subproducts work with three variables too. Factors in \(q\) alone give finitely many positive rational \(q\), fixing \(s,a\) by primitivity. Ignore the factors \(A,z\) themselves since neither vanishes.

For each remaining primitive irreducible factor \(G\), consider the lattice of multiples of \(G\) inside \(\Lambda\). If the degrees are \(m,i,k\), its basis consists of the images of the products of \(G\) with all monomials of degrees at most \(D-m,I-i,J-k\). This lattice is saturated by Gauss's lemma. The [same calculation](angles.md) proves that the orthogonal projection of \(\Lambda\) away from the span of these multiples has covolume \(\ll H^{-\epsilon_0}\), uniformly in the factor. A nonzero short vector in the projection lifts to an integral polynomial \(G_1\) not divisible by \(G\). At points of \(G=0\) its evaluation is unchanged by projection. The same smallness test forces \(G_1=0\) at the desired points on \(G=0\). This gives the coprime pair promised above.

The saturation, volume factorization, rational projection and lifting arguments are exactly those in Sections 3–4 of the [two-variable projection](unified.md), with one extra degree index. The dimension, while large, is fixed. These operations cost \((\log H)^{O(1)}\) bit operations with heights \(H^{O(1)}\). Test both shortness conditions directly and use direct search on failure. Uniform strict margins ensure only bounded \(H\) can need that fallback.

## 4. Cost on the curves

For every desired point put \(b_0\) equal to the nearest integer to the interval's \(Q t_0^3\). The two integers
\[
          a,\quad s-b_0a
\]
are \(O(H^c)\). Indeed \(u\le c\), and \(s-b_0a\ll U+UQ\rho\) in absolute value. Here \(UQ=H^\sigma\) and
\[
  \sigma-p\le 1-3x_0-.19994-3c/2+O(1/\log H)
        \le c+O(1/\log H)
\]
since \(c\ge.082\). This is the gain from keeping the interval information.

Use the [residual curve lemma](residual.md) with the rational inverse (1) and height \(Y\asymp H^c\). It lists candidate rows for the two equations in expected
\[
                    O(H^{c/2+10^{-5}+o(1)})
\]
bit operations per interval. The degree-one case uses integer factorization. Thus at fixed \(H\) the expected cost of the middle range is
\[
                   H^{p+c/2+10^{-5}+o(1)}
                       =H^{.19995+o(1)}
\]
per cell. This part of the proof uses no assertion that the first and second equations intersect transversally.

## 5. Total complexity

The two outer ranges likewise fit within \(H^{x_0+o(1)}\) per shell. At the end use the [exact row verification](listing.md#8-exact-output-and-total-complexity), including the no-carry test and deduplication. Factorizations cost expected subpower time as stated there. Summing over the two geometric sequences of \(H\) gives
\[
 X^{o(1)}\sum_H O(\min(H^{x_0},X/H))
       \ll X^{x_0/(1+x_0)+o(1)}
       = X^{19999/119999+o(1)}.
\]
This is strictly below the sixth-root exponent for large enough \(X\). The output size gives the same bound on the number of pairs. We have used expected time for exact enumeration. The [earlier deterministic bound](unified.md) for a superset of rows is unaffected.
