# The integer rates of degree three and higher

Use [the common reduction](README.md). In particular, arbitrarily long agreement gives arbitrarily long blocks with the same primitive polynomial. Every fixed residue class occurs with all needed neighbors in these blocks.

## A real-root exclusion without irreducibility of P

Write $B=B_k$. At any algebraic root r of $P=mB+b$,
$$
 P(r-1)=kb/(r+k-1),\qquad P(r+1)=-kb/r.
$$
The endpoint denominators are nonzero. In particular there cannot be a real root r in $(1-k,0)$. Otherwise $H(r)=-P(r-1)P(r+1)=k^2/[r(r+k-1)]<0$. In a Galois closure of $\mathbb Q(r,\sqrt{H(r)})$, complex conjugation fixes r and negates the nonzero square root. Chebotarev provides infinitely many rational primes with this Frobenius conjugacy class, and for each one we may choose a prime above it realizing complex conjugation itself. Exclude 2 and the finitely many bad reductions, including denominators and zero reduction of the square root. In the residue field r is then Frobenius-fixed, hence gives a root of P in the prime field, while its two square roots of H are interchanged, violating the previous test. Multiplicity of r is immaterial. One can also apply Cook's Lemma 2.7 to the minimal polynomial of r.

At −1/2 we have
$$
 B(-1/2)=-\binom{2k-2}{k-1}/(2k 4^{k-1}),\qquad
 B(-3/2)/B(-1/2)=-3/(2k-3).
$$
Both test points lie strictly inside the interval for k ≥ 3. The central binomial coefficient dominates the average, so the first magnitude exceeds $1/(4k^2)$, the second exceeds $3/(8k^3)$. Since $P(0)=b$, use −1/2 for b = +1 and −3/2 for b = −1. A zero or a sign reversal would give a forbidden real root. In particular $m<3 k^3$.

## A product of forced primes

For every prime $2k/3<p\le k-2$, put $s=k-p$, so $2\le s<p/2$. For $1\le t\le p-s$ and $0\le a\le p-2$, Lucas gives
$$
 B(ap+t)\equiv(a+1)\binom{t+s-1}{s}\pmod p.
$$
The last factor is nonzero. If p does not divide m, choose a to make P vanish for any such t. The neighbor identities still apply modulo p by the exact cleared identities
$n B(n+1)=(n+k)B(n)$ and $(n+k-1)B(n-1)=(n-1)B(n)$.
They force $t(t+s-1)$ to be a square. But among all residues exactly $(p-1)/2$ give nonsquares, since $t\mapsto(t+s-1)/t$ bijects nonzero residues to all residues except 1 and multiplication by $t^2$ does not change square class. The omitted s residues include 0 and s < p/2. Hence some t in the allowed range gives a nonsquare. This proves $p\mid m$.

For k ≥ 4913 apply [Dusart, Theorem 9](https://citeseerx.ist.psu.edu/document?doi=35d6df8f67afd4508d42a41988ae8c21677f167c&repid=rep1&type=pdf#page=16) four times starting at x = 2k/3 ≥ 3275. Each successive prime lies strictly above the preceding input and at most 1.1 times it, since the theorem gives a factor $1+1/(2\log^2 x)$. All four fit below k−2 and their product exceeds $(2k/3)^4>3k^3$. This contradicts the real bound.

## Finite remainder

Run `python3 -B check_rates.py` in this directory. For k = 3 through 4912 form all signed candidates z = b m divisible by the product above, $0<|z|<3k^3$. Only 43 degrees survive this stage, largest 48. For each p through 101 use the period $p^e>k$ of B modulo p, taking the least such power. Indeed in $\mathbb F_p[X]$, multiplication by $(1+X)^{p^e}=1+X^{p^e}$ preserves the coefficient of $X^k$ in $(1+X)^{n+k-1}$.

At any position i with nonzero h = B(i) mod p, the signed coefficient z = −1/h forces a root. Since $m$ is invertible modulo $p$, divide both primitive coordinates by it. The local numerator block after division is
$(x,y,0,w)=(B(i-2)-h,B(i-1)-h,0,B(i+1)-h)$.
Both y,w must be nonzero, and the two backward equations require
$$
 v^2=-y w,\qquad u(u+y)=x v.
$$
The checker tries every pair in the prime field. If a test fails it excludes z modulo p. All 53,890 signed candidates are excluded. This step relies on a finite computation.

## Priority and limits

[Will Cook, September 2026, §2](https://wcook04.github.io/practical-formal-verification/papers/erdos243-reciprocal-tail-reasoning-surface.pdf) proves the cubic and nonintegral rates, including cubic positive lower density, gcd stabilization, square specialization, and a four-term test modulo 7. This argument uses those ideas. The contributions proposed here are the root-sign bound, the Lucas interval product and a uniform finite residue check. [Cook's project page](https://wcook04.github.io/practical-formal-verification/maths/problems/erdos_243.html) also discusses the distinct recurrence criteria. [Jongsma's December 11 abstract](https://delphi.science/r/palomar/PALOMAR-2026-12-11-000039) describes a harmonic criterion with a prefix-LCM overlap condition. No overlap assumption enters this argument. These limited searches do not settle priority. The unrestricted problem remains open. This proof has no formal verification.

### A second finite replay and negative controls

Run `python3 -B replay.py`. A sieve of Eratosthenes verifies at least four interval primes for every k = 49 through 4912. For k = 3 through 48 this pass does not use the product filter at all. It evaluates both half-integer bounds with exact rational arithmetic, forms B by k successive prefix sums of ones beginning at n = 1, and checks the block for $P/b=1+zB$ directly. When x is nonzero, put $t=u/y$ in the four-term equations to obtain
$$
 -x^2 w/y^3=(t(t+1))^2.
$$
When x vanishes only the first square and the neighbor test are needed. All 530,489 candidates of this version are excluded. Independently comparing the two sets of excluded residues gave equality on all 1,196 pairs of k = 3 through 48 and prime p ≤ 101.

Omitting the second backward equation leaves nine candidates (including both cubic signs for m = 12). Omitting primes at most k in this second replay leaves 46,745. These are controls for the finite argument only. None is claimed to generate a valid infinite sequence. The cubic control also detected an off-by-one prefix-sum bug while developing the second replay.
