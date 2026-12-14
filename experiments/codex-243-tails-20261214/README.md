# Reciprocal sums near quadratic growth

P243 · `S:gap:243:cc14334a` · 14 December 2026 · local research for review

Let $a_n$ be strictly increasing positive integers and $R_n=a_n^2/a_{n+1}\to1$. [Erdős #243](https://www.erdosproblems.com/243) asks whether rationality of $\sum_n 1/a_n$ forces $a_{n+1}=a_n^2-a_n+1$ eventually. We give results with extra rate hypotheses. The unrestricted question remains open.

**Regular rates.** For every real $\lambda>1$,
$$
 R_n=1+\frac{\lambda}{n}+o(n^{-\lambda})
 \quad\Longrightarrow\quad \sum_n \frac1{a_n}\notin\mathbb Q.
$$
[Will Cook's companion paper, section 2](https://wcook04.github.io/practical-formal-verification/papers/erdos243-reciprocal-tail-reasoning-surface.pdf) gives this for nonintegral $\lambda$ and for $\lambda=3$. The arguments here cover **all integers $k\ge2$**. The quadratic case uses a second square in a number field, a norm and a trace. Higher degrees use real roots and forced prime divisors of a coefficient. For $1<\lambda<2$, [a different argument](drift.md) permits the larger error $o(n^{-\lambda}\log\log n)$.

**The harmonic threshold.** If the sum is rational and eventually
$$
 R_n\le 1+\frac1n+\frac1{n\log n}
 +\frac{\beta}{n\log n\log\log n\log\log\log n}
 \quad (0\le\beta<1),
$$
then the Sylvester recurrence holds eventually. In particular it suffices to have $R_n\le 1+1/n+1/(n\log n)$ eventually. The [centered proof](centered.md) subtracts a growing integer multiple of the index before using a Chinese remainder obstruction. [Integer comparison sequences](clocks.md) give a more general formulation. These are one-sided results. The case $R_n=1+1/n+o(1/n)$ with no further condition remains outside this argument.

For $0<\lambda<1$, the condition $R_n=1+\lambda/n+o(1/n)$ already gives irrationality by the sublinear growth argument below.

**Example.** Fix a positive integer $k$, start with $a_1>2(k+1)$ and take $a_{n+1}=\lceil n a_n^2/(n+k)\rceil$. Then $a_{n+1}\ge a_n^2/(k+1)$ gives doubly exponential growth. Rounding changes $R_n$ by $O_k(a_n^{-2})$. The sum is irrational for every such $k$. For $k=1$ the harmonic threshold applies, and $R_n-1\sim1/n$ precludes a Sylvester tail, which has $R_n-1=O(1/a_n)$.

## 1. The common reduction

Suppose the sum is rational with denominator $q$. Following [Koizumi](https://arxiv.org/abs/2504.05933) and [Cook](https://github.com/wcook04/plectis-erdos/blob/main/paper/243/erdos-243-reciprocal-tail-rigidity.tex), write
$$
 D_n=q\prod_{j<n}a_j,\qquad C_n=D_n\sum_{j\ge n}\frac1{a_j}.
$$
These are positive integers, since $D_n$ clears the sum and the removed prefix. Subtracting one summand gives
$$
 C_{n+1}=a_nC_n-D_n,\qquad D_{n+1}=a_nD_n.
$$
Since $a_{n+1}\ge a_n^2/2$ eventually, the tail beginning at $n$ is $a_n^{-1}(1+O(1/a_n))$, and
$$
 \frac{C_{n+1}}{C_n}=R_n+O(1/a_n).
$$
Here $1/a_n$ decays faster than any power of $1/n$. Also $\log D_n=O(2^n)$ by $a_{n+1}\le2a_n^2$ eventually. If $C_n$ is bounded, integrality and $C_{n+1}/C_n\to1$ force eventual constancy. Then $D_n=(a_n-1)C_n$ gives the Sylvester recurrence.

For $0<\lambda<1$ and the stated relative error, summing logarithms gives $C_n=n^{\lambda+o(1)}$. Its differences tend to zero, impossible for unbounded integers.

For $\lambda>1$ take $B(1)=1$ and $B(n+1)=(1+\lambda/n)B(n)$. Then $B(n)\sim c n^\lambda$ with $c>0$ by summing logarithms. Under the regular rate, successive ratios of $C_n/B(n)$ are $1+o(n^{-\lambda})$. The logarithmic tail is $o(n^{1-\lambda})$, so for some $A>0$,
$$
 \frac{C_n}{B(n)}=A+o(n^{1-\lambda}),\qquad
 C_n=A B(n)+o(n),\qquad
 \Delta C_n=A\Delta B(n)+o(1).
$$
The last equality uses the two updates directly. The indexing is fixed throughout. A finite prefix can be ignored without renumbering the remaining terms.

Iterating the difference formula gives
$$
 \Delta^j B(n)=\frac{\lambda(\lambda-1)\cdots(\lambda-j+1)}{n(n+1)\cdots(n+j-1)}B(n).
$$
For nonintegral $\lambda$ set $j=\lceil\lambda\rceil$. Then $\Delta^j C_n\to0$, so $C_n$ is eventually polynomial of degree at most $j-1$ by Newton interpolation. This contradicts its growth. For integral $\lambda=k\ge2$ we have $B(n)=B_k(n)=\binom{n+k-1}{k}$ and $\Delta^k B(n)=1$. Hence $\Delta^k C_n\to A$, forcing $A$ integral. Now $\Delta C_n-A\Delta B(n)$ is an integer tending to zero, so
$$
 C_n=A B_k(n)+c_0
$$
eventually with fixed integer $c_0$.

## 2. No arbitrarily long agreements

In fact for the two integer recurrences above, no fixed polynomial $A B_k+c_0$ with $k\ge2$, $A>0$ agrees with $C_n$ on arbitrarily long consecutive blocks. This includes the eventual case. It strengthens a statement about positive lower density of disagreements to a bound on gaps for each fixed comparison polynomial. There is no uniform bound asserted across different polynomials.

Suppose such blocks exist. On a block of length at least $k+1$, taking the $k$th difference gives $A\in\mathbb Z_{>0}$ and then $c_0\in\mathbb Z$. The positive integer $G_i=\gcd(C_i,D_i)$ divides $G_{i+1}$, hence all later numerators. Except possibly at the final $k$ positions of each block, $G_i\mid A$. On that initial part there can be at most $\lfloor\log_2 A\rfloor$ strict increases. Some fixed divisor $g$ of $A$ thus occurs constantly on arbitrarily long subblocks by the pigeonhole principle.

On these subblocks divide $C_i,D_i$ by $g$, writing $u_i,v_i$ for the primitive coordinates. The same recurrences hold between successive positions of the subblock and $\gcd(u_i,u_{i+1})=\gcd(u_i,v_i)=1$. Here
$$
 u_i=P(i)=m B_k(i)+b,\qquad m=A/g\in\mathbb Z_{>0},\qquad b=c_0/g\in\mathbb Z.
$$
If any prime $p$ divides $b$, including if $b=0$, choose an adjacent pair starting at $i\equiv-1\pmod{p\,k!}$ in a sufficiently long block. Both binomial values vanish modulo $p$, contradicting coprimality. Thus $b=\pm1$.

For any fixed prime $p$ and any prescribed residue of $i$ modulo $p\,k!$, a sufficiently long block contains that index with any fixed number of neighbors on either side. This modulus ensures the same values of $P$ modulo $p$, even when $p\mid k!$. At a zero $P(i)\equiv0\pmod p$, the numerator update gives $v_i=-P(i+1)$ in the field. The identities
$$
 v_j(v_j+P(j+1))=P(j)v_{j+1},\qquad
 v_{i-1}^2=-P(i-1)P(i+1)\pmod p
$$
follow by eliminating $a_j$ and specializing at $j=i-1$. The first identity holds integrally whenever both positions are in the block. The two neighbors of the zero are nonzero in the field.

The [quadratic argument](quadratic.md) rules out $k=2$. The [higher-degree argument](higher.md) rules out all $k\ge3$. This completes the proof under the stated rate and the assertion about blocks.

## 3. Verification and scope

From this directory run

```sh
python3 -IB verify.py
```

This uses the Python standard library. It checks the small quadratic cases, two higher-degree residue calculations, all 1,196 local comparisons and planted errors. These checks address the finite arithmetic. The paper arguments, including Chebotarev and the explicit prime-interval theorem, require mathematical review. None of the code verifies arbitrary infinite sequences.

The dated sources checked include [Cook's project](https://wcook04.github.io/practical-formal-verification/maths/problems/erdos_243.html), the [August working report](https://www.erdosproblemaday.com/report/243) and the [December 11 abstract by Edwin Jongsma](https://delphi.science/r/palomar/PALOMAR-2026-12-11-000039), which discusses a different criterion involving prefix LCMs. We make no claim of priority, independent peer review or formal verification.
