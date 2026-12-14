# A fifth-root counting bound for the cubic case of Erdős #699

*Research note, 14 December 2026. Informal proof and finite computation for review. No priority claim. Atlas links [P699](https://github.com/techno-optimist/erdos-frontier-atlas/blob/165f845a061c73c104a639efa9dce0a531b7d602/views/graph/P699.md) and `S:triage:699`.*

Call a row $n$ **bad** if for some $4\le j\le n/2$ the two numbers $\binom n3$ and $\binom nj$ have no common odd prime divisor.

**Proposition.** The number of bad rows through $X$ is $O(X^{1/5})$. An explicit superset of that size can be listed deterministically in $O(X^{1/5}(\log X)^{O(1)})$ bit operations.

**Finite result.** Applying the reduction and checking the surviving candidates gives
$$
n>10^{22} \quad\text{and}\quad 2^{56}\mid n
$$
for any bad row. This leaves open whether even a single bad row exists. The argument applies only to the case $i=3$. The reduction is an informal proof and the finite bound depends on it.

## Why the exponent changes

The [Atlas positional argument](https://github.com/techno-optimist/erdos-frontier-atlas/blob/165f845a061c73c104a639efa9dce0a531b7d602/experiments/claude-699-i3-position-20260928/README.md) constrains the odd part of $n$. [Plasma AI’s residue-group argument, §§1 and 7](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_residue_groups) supplies a useful factorization. We give its short derivation below with a fixed multiplier of three. The [index-three guide](https://erdosproblems.ai/wiki/research/erdos_699/remaining/index_three) records $3u^3<2^h$ for $n=2^h u$ with $u$ odd, which by geometric summation gives $O(X^{1/4})$ rows. The counting step here is to recover that odd part as the denominator of a very accurate rational approximation. When the denominator is large, there are few targets to approximate.

## 1. Two exact quotients

Put $c=n-j$. For $t=0,1,2$, an odd prime power $p^e\parallel n-t$ has $p\mid\binom n3$ unless $p^e=3$. If the pair is bad and the prime is active in this sense, Kummer’s theorem gives no carry in $j+c=n$ in base $p$. In particular, the least nonnegative residues of $j,c$ modulo $p^e$ sum to $t$. At $t=2$ even the exception $p^e=3$ allows only $j\equiv0,1,2$, and the corresponding residues of $c$ are $2,1,0$.

Write $n=2^h u$ with $u$ odd, $g=\gcd(u,3)$ and $v=u/g$. The label $t=0$ forces $v\mid j,c$.

* If $n$ is odd this forces $3\mid n$ and $j=n/3$. The label $t=2$ gives $n-2\mid j(j-1)(j-2)$. Multiplying by 27 and reducing modulo $n-2$ gives $n-2\mid 2(-1)(-4)=8$, impossible for odd $n\ge8$.
* If $n$ is even, $n-1$ is odd. The label $t=1$ gives $n-1\mid 3jc$, allowing for the possible inactive factor 3. At $h=1$, cancel $v^2$ from $jc$ since $\gcd(v,n-1)=1$. Then $n-1\mid 3(j/v)(c/v)\le27$ since $n/v\le6$. We can retain all rows from 8 through 28 at constant cost.

Henceforth $h\ge2$. Set $H=2^{h-1}g$ so that $n=2Hv$. Split the odd integer
$$
M=Hv-1=(n-2)/2=AB,\qquad B=\gcd(M,j-1).
$$
At each full prime power of $M$, the label $t=2$ gives either residue 1 for both $j,c$, or residues 0 and 2 in some order. Thus $A\mid jc$ and $B^2\mid(j-1)(c-1)$. Since $M$ is coprime to both $v$ and $n-1$, we have **positive integers** $a,s$ satisfying
$$
\kappa=\frac{3jc}{n-1}=Aav^2=3+B^2s.
\tag{1}
$$
Indeed $Av^2\mid jc$ and $\kappa-3=3(j-1)(c-1)/(n-1)>0$. The bound $jc\le n^2/4$ gives $\kappa<3M$ for $n\ge8$. Consequently
$$
av^2<3B,\qquad B^2s<3M,\qquad a^2s<\frac{27M}{v^4}<\frac{27H}{v^3}.
\tag{2}
$$
In particular, enumerating $v$ directly only requires $v^3<27H$.

## 2. Reconstructing the denominator

Multiplying (1) by $B$ gives
$$
sB^3+3B=av^2(Hv-1).
\tag{3}
$$
Fix $H,a,s$ and put $\alpha=(aH/s)^{1/3}$. By (2) and (3),
$$
0<\alpha^3-(B/v)^3=\frac{3B+av^2}{sv^3}<\frac{6B}{sv^3}.
$$
Dividing by $\alpha^2+\alpha B/v+(B/v)^2>3(B/v)^2$ gives
$$
0<\alpha-B/v<\frac{2}{sBv}<\frac6{v^3}.
\tag{4}
$$
Crucially $\gcd(B,v)=1$ because $B\mid Hv-1$.

Take a power of two $V\ge64$ and $V\le v<2V$. Put $Q=64V^2$ and $z=\lfloor Q\alpha\rfloor/Q$. Equation (4) implies
$$
|z-B/v|<\frac6{V^3}+\frac1{64V^2}\le\frac7{64V^2}<\frac1{8V^2}.
$$
Distinct reduced fractions with positive denominators at most $2V$ differ by at least $1/(4V^2)$ by cross multiplication. Thus $B/v$ is uniquely the closest such fraction to $z$. Its reduced denominator is exactly $v$.

The numerator of $z$ is the integer cube root rounded down of $\lfloor aHQ^3/s\rfloor$. The closest fraction can be found using the Euclidean algorithm, for example by Python’s `Fraction.limit_denominator`. Equivalently, by [Legendre’s criterion](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html), the desired fraction occurs among the continued-fraction convergents of $z$. Checking (3), the size constraints and $B\mid Hv-1$ discards spurious reconstructions.

## 3. Counting and listing

For fixed $H,V$ one can list the $V$ integers in the shell directly. For $V\ge64$ one can instead enumerate the positive pairs $a,s$ of (2), at most
$$
\sum_{a\ge1}\left\lfloor\frac{27H}{V^3a^2}\right\rfloor=O(H/V^3).
$$
Each pair recovers at most one row. Use direct listing when $V<64$ or $V^4\le27H$, and reconstruction otherwise. In both branches use $v^3<27H$ and $2Hv\le X$.

Summing the direct shells costs $O(H^{1/4})$ and summing the reconstruction shells costs $O(H^{1/4})$ by geometric decay. Together they also cost $O(X/H)$ since each shell costs $O(V)$ and $V\le X/(2H)$. Here cost counts row or parameter iterations. For each of the two geometric progressions $H=2^{h-1}g$, split at $H=X^{4/5}$. Then
$$
\sum_{H\le X^{4/5}} O(H^{1/4})+
\sum_{X^{4/5}<H\le X/2} O(X/H)=O(X^{1/5}).
$$
Empty-shell bookkeeping takes $O((\log X)^2)$ additional iterations, absorbed asymptotically. Each iteration uses integers of $O(\log X)$ bits and polynomial time in that bit length. The cover can be streamed or sorted and deduplicated within the stated bound. This proves the proposition.

**Columns.** For each even row, CRT at the active odd prime powers of $n-1$ gives at most $2^{\omega(n-1)}$ classes modulo a divisor of $n-1$ of size at least $(n-1)/3$. Each class contributes $O(1)$ columns. For every fixed $\epsilon>0$, $2^{\omega(m)}=O_\epsilon(m^\epsilon)$, since $2\le p^\epsilon$ except at finitely many primes. Hence the number of bad pairs is $O_\epsilon(X^{1/5+\epsilon})$. This counting corollary makes no factoring-time claim.

## 4. Checking every remaining column

For $n\le28$ we check the 121 pairs directly, by binomial gcd on one side and Lucas’s theorem on the other. For the other rows define $D=(n-1)/\gcd(3,n-1)$. The condition $n-1\mid3jc$ gives $D\mid j(j-1)$, so each full prime power dividing $D$ divides exactly one of $j,j-1$. The two column checks proceed as follows.

* The first enumerates all those CRT classes with idempotents, then all representatives in $[4,n/2]$. It retains $v\mid j$ and tests $M\mid j(j-1)(j-2)$.
* The second writes $j=vm$. Since $\gcd(v,D)=1$, each prime power goes to either $m$ or $n/v-m$. For every coprime split $D=LR$, it enumerates $m=Lk$ with $k\equiv(n/v)L^{-1}\pmod R$. It tests whether the three gcds of $M$ with $j,j-1,j-2$ multiply to $M$. This is equivalent because $M$ is odd and no odd prime divides two of the three consecutive integers.

The final divisibility is necessary by the label at $t=2$. We need no converse. Every pair that could fail must survive all three labels.

The two programs use different row reconstruction algorithms. The second uses Newton iteration, precision $256V^2$ and all continued-fraction convergents. The proof of (4) and Legendre’s criterion guarantee inclusion at this finer precision. We require the complete sets of candidate rows to agree, then the exact column lists with their final truth values to agree on each row. They share one factor discovery step. The second program checks the product and rechecks primality of each supplied factor. Both use [Sorenson and Webster’s twelve-base result](https://arxiv.org/abs/1509.00864), valid for integers below 318665857834031151167461. All numbers tested for primality are smaller than $10^{22}$.

| Stage | Count |
|---|---:|
| Rows above 28 in the cover | 342,558 |
| Columns after the constraint from $n-1$ | 3,682,972 |
| Columns also satisfying $v\mid j$ | 14,644 |
| Columns also satisfying the constraint from $n-2$ | 0 |

**Why the valuation bound holds even beyond the cutoff.** For $2\le h\le55$ and $g\in\{1,3\}$, we have $H\le3\cdot2^{54}$. A shell containing a row above $10^{22}$ must have $V\ge65536$, since $v<2V$ and $n=2Hv$. Then $V^4>27H$. Consequently every such shell with $V^3<27H$ can be reconstructed without any upper bound on $n$. Both reconstructions found no candidates in these shells, including those straddling the cutoff. Smaller valuations were handled in §1.

## Replay

Use Python 3.9+ from this directory. No external packages are needed.

```sh
python3 -I check.py
python3 -I sieve_controls.py
python3 -I double.py --jobs 3
```

The first two scripts test Kummer residues, positive and damaged reconstruction examples, direct enumeration on small ranges, omitted row conditions, a strong pseudoprime, and missing and composite factors. The last command regenerates all counts and checks them against [RESULT.json](RESULT.json). A split failure or a surviving column stops the run. Allow several minutes.

For a compact checksum, the sorted rows above 28 are distributed round-robin across 64 blocks. In each block the records are ASCII lines with $n$ followed by the prime factors of $D$ in ascending order with multiplicity, separated by single spaces and terminated by LF. The factor digest is SHA-256 of the concatenation of the 64 raw SHA-256 digests in block order. The worker count does not change this order.

For comparison, `python3 -I cover.py 10000000000000000000 --baseline` gives 517,416 direct candidates at $10^{19}$ and 86,153 with reconstruction, including the small rows. [Plasma AI’s earlier calculation](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_followup) reports exclusion through $10^{19}$ and $h\le48$. The calculation here starts from the reduction in this note. It uses no earlier counts as premises. No part of the general conjecture changes status.
