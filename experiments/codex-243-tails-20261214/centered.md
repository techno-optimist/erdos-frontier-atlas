# Centering the double-logarithmic obstruction at the linear rate

This is a variant of [Cook, Theorem 7.3 and Corollary 7.13](https://wcook04.github.io/practical-formal-verification/papers/erdos243-reciprocal-tail-reasoning-surface.pdf). Cook bounds the growth of the running maximum of C from below on the scale of a double logarithm. After Corollary 7.13 he singles out the scalar drift $1/n+1/(n\log n)$ as an example where the bounded-increment estimate fails. Here the increment is measured **after subtracting C/n**, a potentially much larger quantity than that double logarithm.

Use positive integral tails
$$
 C_{n+1}=a_n C_n-D_n,\quad D_{n+1}=a_nD_n,\quad
 G_n=\gcd(C_n,D_n),\quad V_n=D_n/G_n.
$$
Assume $a_n\ge2$ eventually and $\log D_n=O(2^n)$, as for the tails in #243. In fact $a_{n+1}\le 2a_n^2$ eventually gives $\log a_n=O(2^n)$, and summing gives the D bound.

Write
$$
 L_n=C_n/n,\quad E_n=C_{n+1}-C_n-L_n,\qquad
 \ell(x)=\log_2\log_2\max(4,x).
$$
Here E is a new centered quantity, with a different sign convention from Cook's uncentered defect. Define $\Theta=\limsup E_n/\ell(L_n)$.

**Claim.** If C is unbounded, then L is unbounded whenever $\Theta<\infty$. If L is unbounded, then

* unbounded G implies $\Theta=+\infty$,
* if G stabilizes at g, then $\Theta\ge g V_T/\varphi(V_T)$ for every sufficiently late T.

In particular unbounded C forces $\Theta>1$. The proof only needs an upper bound on the centered increments.

## Bounded upward increments

We recall the elementary bounded case. Write $d_n=C_{n+1}-C_n$. Then $G_n\mid G_{n+1}$, hence $G_n$ divides all subsequent d. If C is unbounded and d bounded above, the infinitely many positive d bound G, which must stabilize. On dividing by the stable gcd, the primitive denominator V multiplies at each step by $a_n$, which is coprime to $V_n$, since a common prime would raise G. Thus V acquires infinitely many distinct primes. The primitive numerator always avoids those primes once acquired. Taking as many persistent primes as an upper bound for the positive primitive steps, CRT produces arbitrarily late blocks of that many consecutive forbidden values. A first upward crossing is impossible. This proves the assertion when L is bounded and $\Theta<\infty$, because d is then bounded above.

## Preliminary bounds for the centered argument

Suppose L is unbounded and $E_n\le K\ell(L_n)$ eventually, with fixed K > 0. We have the identities
$$
 L_{n+1}-L_n=E_n/(n+1),\qquad L_{n+1}=(nL_n+d_n)/(n+1).
$$
As $\ell(x)\ll \sqrt{1+x}$, the positive increments of $\sqrt{1+L_n}$ are $O(1/n)$. Hence $L_n=O(\log^2 n)$.

For any late e let $H=G_e\lceil L_e/G_e\rceil$. If $G_e>K\ell(H)$, then whenever $j\ge e$ and $L_j\le H$, we have $d_j\le H+K\ell(H)<H+G_e$, so divisibility gives $d_j\le H$. Convex averaging traps L at or below H forever. Consequently
$$
 G_e\le K\ell(H)\le K\ell(L_e+G_e)=O_K(\ell(L_e)).
$$
For the last bound, if $G_e>L_e$, use $G_e\le K\ell(2G_e)$, which bounds $G_e$ absolutely in terms of K.

As $h_j=G_{j+1}/G_j$ satisfies $V_{j+1}=a_jV_j/h_j$, a step with $h_j=1$ adds at least one distinct prime to V. A step with $h_j>1$ loses at most $\log_2 h_j$ distinct primes. Since there are at most $\log_2G_N$ of the latter steps up to N,
$$
 \omega(D_N)\ge\omega(V_N)\ge N-O(1)-2\log_2 G_N.
$$

## The crossing at slope D_N

First prove that $\Theta\ge1$ without assuming stable gcd. Otherwise choose $\Theta<K<1$ with K positive. Take a large N and $M=D_N$, so $\ell(M+2)\le N+O(1)$. Let e be the first index reaching $L_e\ge M+1$, and s the last previous index with $L_s\le M-1$. Since $L_{s+1}>M-1$ and $L_j=O(\log^2 j)$, we have $e>s\gg M$, indeed $s/M\to\infty$. The upward bound on E shows $L_e<M+2$. Thus $G_N\le G_e=O(N)$.

Of the distinct primes of M, at least $N-O(\log N)$ do not divide $G_e$. Each divides $D_j$ for $s\le j\le e$ but cannot divide $C_j$, since $G_j\mid G_e$. Therefore the integer path
$$
 B_j=C_j-Mj
$$
also avoids zero modulo each of them. It starts at $B_s\le-s$, ends at $B_e\ge e$, and throughout this crossing has upward steps bounded by
$$
 B_{j+1}-B_j=d_j-M\le 1+K\ell(M+1)\le K N+O(1)\quad (s\le j<e).
$$
Choose $r=\lceil1+K\ell(M+1)\rceil$ distinct such primes and solve $b+i\equiv0\pmod{p_i}$ for $0\le i<r$. The CRT gives a forbidden block starting at some $0\le b<M$, since the modulus divides M. The path must cross this block but every upward jump is at most r. This contradiction proves $\Theta\ge1$.

If G were unbounded and $\Theta$ finite, fix $g_0=G_t>\Theta$ and divide C and D from t onward by $g_0$, preserving the original indices. The centered defect is divided by $g_0$. Care is needed if L returns to bounded values. In the reduced proof only the crossing is used, where $M-1<L_j<M+1$ except for the initial s. For that initial step $L_s>M-2$ as well by the preceding upward bound. Thus all slopes in the reduced crossing tend to infinity. More directly, the reduced upper bound is $(K/g_0)\ell(g_0 L)$ with $\Theta<K<g_0$. This still gives the preliminary bounds with constants depending on $g_0$, and the crossing step bound is $1+(K/g_0)\ell(g_0(M+1))\le (K/g_0) N+O(1)$, strictly less than the prime count. This is impossible.

## Stable gcd and the sharper constant

In the stable case divide by g and repeat the crossing on the primitive tail, with $M=V_N$ and a fixed sufficiently late T. Now each of the $N-T$ steps contributes at least one permanent new prime coprime to $V_T$. For a prospective block of r consecutive forbidden values first impose $b\equiv0\pmod{V_T}$. All offsets not coprime to $V_T$ are forbidden. There remain at most $r\varphi(V_T)/V_T+O_T(1)$ offsets, which the extra primes can cover whenever $r/N$ stays strictly below $V_T/\varphi(V_T)$. The combined modulus divides M. Choosing $\Theta<K<gV_T/\varphi(V_T)$ if possible gives exactly this contradiction, with $r\le (K/g)N+O(1)$. Eventually $V_T>1$, giving the strict threshold.

## Consequences in the original rate

For a rational sum with denominator q let $D_n=q\prod_{i<n}a_i$ and $C_n=D_n\sum_{j\ge n}1/a_j$. Under the square-growth limit the geometric tail estimate gives
$$
 C_{n+1}/C_n=R_n+O(1/a_n),\qquad R_n=a_n^2/a_{n+1}.
$$
Hence a rational sum with
$$
 R_n\le1+1/n+1/(n\log n)+O(1/(n\log^{1+\delta} n)),\quad \delta>0
$$
forces eventual Sylvester recurrence. Indeed multiplication gives $C_n=O(n\log n)$, then $E_n=O(1)$ from above. If L is unbounded repeat the crossing proof with bounded steps (which clearly fit), or use the next paragraph. If L is bounded the uncentered case applies. Bounded positive integral C under $C_{n+1}/C_n\to1$ is eventually constant. Then $D_n=(a_n-1)C_n$ yields $a_{n+1}=a_n^2-a_n+1$. In particular the sum is irrational if additionally $R_n-1\sim1/n$.

A stronger one-sided upper envelope also works and contains the preceding bound, for example with β = 1/2. For any fixed $0\le\beta<1$ it suffices eventually to have
$$
 R_n\le1+1/n+1/(n\log n)
       +\beta/(n\log n\log\log n\log\log\log n).
$$
Here logarithms in the rate are natural. Summing logarithms yields $L_n=O(\log n\,(\log\log\log n)^\beta)$, hence $E_n\ll L_n/\log n$ from above. If $L_n\le\sqrt{\log n}$, the upper bound tends to zero. Otherwise $\ell(L_n)\gg\log\log\log n$, so again $\limsup E_n/\ell(L_n)\le0$. The claim applies.

The general $1+1/n+o(1/n)$ problem remains. It permits much larger fluctuations. This note neither proves that case nor rules out other prior work. The recurrence, double-log scale, and fixed-modulus CRT density improvement are all in Cook's work. The change here is crossing at slopes that are themselves earlier denominators.

## Irregular integer clocks

More generally let $F_n$ be positive integral with arbitrary increments $h_n=F_{n+1}-F_n$ satisfying $1\le h_n\le H_0$ for a fixed constant. Replace L and E by
$$
 L_n=C_n/F_n,\qquad E_n=d_n-h_n L_n.
$$
The same claim holds. Now $L_{n+1}-L_n=E_n/F_{n+1}$ and $F_n\asymp n$. In the preliminary gcd barrier, if $L_j\le H$ then $d_j<h_j H+G_e$, whence $d_j\le h_j H$ since $h_j$ is an integer and H is a multiple of $G_e$. This again traps L. For the crossing use $B_j=C_j-MF_j$, which retains all residue exclusions and has upward steps at most $H_0+K\ell(M+1)$ before normalization. Its endpoint magnitudes dominate M since $F_s\asymp s$. All prime-count and scaling arguments are unchanged.

In the preceding rate envelopes one can therefore replace the summand $1/n$ by $h_n/F_n$, leaving each logarithmic correction untouched. Indeed $1+h_n/F_n=F_{n+1}/F_n$ telescopes exactly. A concrete choice is $F_n=\lfloor3n/2\rfloor$. The normalized leading rate $n h_n/F_n$ then oscillates between two distinct limits, 2/3 and 4/3. A matching sequence of positive integers can be formed by rounding $a_n^2/(1+h_n/F_n+1/(n\log n))$ upward from a sufficiently large seed at any n ≥ 3. Its reciprocal sum is irrational since rounding changes the ratio by $O(a_n^{-2})$ and a Sylvester tail would require $R_n-1=O(1/a_n)$.
