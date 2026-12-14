# Independent audit of the cubic case of Erdős problem 699

14 December 2026. The target was the Atlas experiment "codex-699-cubic-20261214" and its submitted result file. This is a mathematical review and a fresh finite replay. It does not settle the cubic case.

## Findings

* I found no error in the original fifth-root bound, its bit-complexity claim for listing a superset of rows, or the two stated finite exclusions.
* [The weighted agreement argument](pairs.md) removes the loss of $\epsilon$ when passing from rows to pairs, for every fixed power greater than $1/6$.
* The subsequent interpolation argument for $7/36$ checks out, including $|f^{(4)}(s)|/4!=(10/243)H^{2/3}a^{-1/3}s^{-11/3}$. I also checked the newer eight-column summation in the sprint draft and supplied [an exact local lemma](local.md). Together these give the proposed exponent $15/79$ for cubic rows and pairs. The proof is informal. It has no implication that the $1/5$ listing algorithm runs faster.

## Arithmetic checks

For an odd prime $p$ dividing $n(n-1)(n-2)$ exactly one of the three consecutive factors is divisible by $p$. The denominator of $\binom n3$ removes the full odd prime component only when that component is exactly three. For an active component $p^e\parallel n-t$, a bad pair has no base-$p$ carry into place $e$ and hence both low blocks sum to $t$. At $t=2$ the inactive modulus three automatically satisfies the same assertion. The multiplier three at $t=1$ and the reduced divisor $v=u/\gcd(u,3)$ at $t=0$ can weaken the restriction when a higher power of three is active. This is safe for a cover.

For odd $n$, the row label and column range together force $j=n/3$. Then $(n-2)\mid 27j(j-1)(j-2)$ implies $(n-2)\mid 8$, impossible. When $h=1$, cancellation against $n-1$ is legitimate since $v\mid n$. The quotient product is bounded by $3(6/2)^2=27$.

For $h\ge2$, $A$ and $B$ are products of whole prime powers of the odd number $M=Hv-1$, and $\gcd(M,v(n-1))=1$. Consequently $Av^2\mid jc$ and $B^2\mid(j-1)(c-1)$ imply $Av^2\mid\kappa$ and $B^2\mid\kappa-3$. These implications do not require $3$ to be coprime to $M$. Positivity of $\kappa-3$ follows from $j,c>1$. The inequality $\kappa<3M$ follows from $n^2<2(n-1)(n-2)$ for $n\ge8$. Combining these gives $a^2s<27H/v^3$, including the strict inequality needed by the loops.

The cube-root estimate has the correct sign. Writing $\alpha^3=aH/s$ gives
$$
0<\alpha-B/v<2/(sBv)<6/v^3,\qquad \gcd(B,v)=1.
$$
For $V\ge64$ the proposed rounded target is within $7/(64V^2)<1/(8V^2)$ of the desired fraction. This is strictly less than half the minimum spacing. Neither ties nor a nonreduced denominator can lose an admissible candidate. Dyadic direct shells and reconstruction shells sum geometrically, first to $O(H^{1/4})$ and also to $O(X/H)$ by the row cutoff. Bounds on bit size are logarithmic. The column searches require factoring and are outside this bit-complexity statement.

The test $D\mid j(j-1)$ is equivalent to $n-1\mid3jc$ since $D=(n-1)/\gcd(n-1,3)$ divides $n-1$. It forces binary choices on every full prime power of $D$. Both CRT searches and their interval endpoints are valid. The check at $M$ only needs necessity. In the cross-checking driver, equality of both column lists is compared after the $v\mid j$ filter. Before that filter one implementation supplies the total. Both use one shared factor finder and test its factors. This is correctly scoped if described as shared factor discovery.

## Independent finite replay

[third.py](third.py) is a separate standard-library implementation, run using Python 3.9.6 with `python3 -I -B third.py`. It does not import the Atlas code or its result file. The [captured output](third.txt) was produced by one CPU process. The source SHA-256 was `02d630c88a04668510c315a304894f4acc2227d826c3e246f73722526fb7a15d`.

I used the largest fraction at most $\alpha$ with denominator $\le2V-1$. This must equal the desired fraction whenever it exists, since $6/V^3<1/(2V)^2$ on these shells. A Stern–Brocot walk compares $sx^3$ with $aHy^3$ directly. Each resulting bracket $\ell/b\le\alpha<u/d$ has a checked certificate $ub-\ell d=1$ and $b+d>2V-1$. Any intermediate reduced fraction has denominator at least $b+d$, as follows by expressing its vector as a positive integer combination of both bounding vectors. Exact equality at the lower end is harmless. Planted positive controls include denominators beyond $2^{53}$.

The program iterates all shells with $V^3<27H$ regardless of the row cutoff for $2\le h\le55$. It checks that every directly enumerated eligible row for those valuations lies below the cutoff and that no reconstructed row for them lies above it. All larger valuations are checked through the cutoff. The program found zero exact reconstruction hits even before parity filters. This unusual feature makes the planted positive controls particularly useful.

| Check | Observed |
|---|---:|
| Farey brackets certified | 355,353 |
| Included trials in shells reaching above $10^{22}$ at $h\le55$ | 10,214 |
| Small binomial pairs | 121 |
| Rows above 28 factored | 342,558 |
| CRT columns | 3,682,972 |
| Columns with $v\mid j$ | 14,644 |
| Columns passing the $M$ restriction | 0 |

I independently split each $D$ using trial division and a batched cycle search, checked products, and enumerated each coprime split $D=LR$ via $j\equiv0\bmod L$, $j\equiv1\bmod R$. The primality guarantee is shared with the original computation. [Sorenson and Webster, Theorem 1.1](https://arxiv.org/pdf/1509.00864#page=2) establishes $318665857834031151167461$ as the first composite passing all twelve prime bases. The program tests smaller inputs. No probabilistic assertion about successful factorization enters a completed run. The independently regenerated block digest matched exactly.

`9f6d8f6e9e26b46bad12ac787e906a95330b0bbfb0d5c167179b24f1596bcc42`

Thus the computation supports both $n>10^{22}$ and $2^{56}\mid n$ for a hypothetical bad cubic row, conditional on the elementary reduction and the cited primality theorem.

## Attribution and scope

The [original threshold](https://www.erdosproblems.com/699) is $p\ge i$. The stricter $p>i$ has known exceptions and the cubic proof does not cover it. [Plasma AI’s residue-group note, §1](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_residue_groups) already gives the $A,B$ split, both quotient relations with reduced multiplier, and a stronger upper bound for the first quotient. Its [cubic follow-up](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_followup) gives the endpoint congruence equivalence, $10^{19}$ exclusion and valuation cutoff 48. The [index-three guide](https://erdosproblems.ai/wiki/research/erdos_699/remaining/index_three) explicitly discusses the unconditional finiteness gap. The fixed multiplier and reduced divisor used here suffice for a self-contained weaker reduction.

For method context, cite [Huxley and Sargos on near-curve integer points](https://doi.org/10.4064/aa-69-4-359-366), [Filaseta and Trifonov, Theorem 7](https://people.math.sc.edu/filaseta/papers/distribpaper.pdf), and [a modern survey of the Bombieri–Pila determinant method](https://arxiv.org/abs/2312.12890). At the critical illustrative scales $S=Y^{19}$, $F=Y^{49}$, $E=Y^{-30}$ the [standard higher derivative test, §6.1](https://archimede.pages.math.cnrs.fr/tme-emt-wiki/_downloads/7c45357d156132d1bf94ff51ee6d5c75/tme-emt-wiki.pdf) at $k=5$ has a term $SE^{1/10}=Y^{16}$. The $k=4$ first term is $Y^{16.3}$, and $k\ge6$ has a still larger error term. In Filaseta and Trifonov’s notation, exponent $s=-1/3$, $N=Y^{19}$ and $X=Y^{128/3}$ at $k=2$ give a term of $Y^{17.4}$, and $k\ge3$ requires smaller tolerance. These comparisons concern the cited formulations only. I found no identical problem-specific count in this limited search. No priority claim follows.

If the pending [van Doorn–Rocca theorem on the noncubic indices](https://erdosproblems.ai/wiki/problems/factorials_binomials/E0699/claims/2026_07_25_van_doorn_rocca) is accepted, then adding its finite noncubic set gives the same asymptotic bound for all original-threshold bad triples. That implication depends on their manuscript. I did not audit it.
