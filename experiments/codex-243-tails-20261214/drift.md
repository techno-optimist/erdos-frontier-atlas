# An obstruction for slowly changing increments

Consider the integer recurrences of [the common reduction](README.md). Assume $a_n\ge2$ eventually and $\log D_n=O(2^n)$, as holds for $a_{n+1}/a_n^2\to1$. Write $\Delta C_n=C_{n+1}-C_n$. We use the Chinese remainder principle of [Cook's bounded-increase argument](https://github.com/wcook04/plectis-erdos/blob/main/paper/243/erdos-243-reciprocal-tail-rigidity.tex) at a moving slope.

**Lemma.** Let $h_n$ be real, unbounded above, with $h_{n+1}-h_n\to0$. Let $S(x)$ be nondecreasing, tending to infinity, with $S(x)\le x$ and $S(2x)\le S(x)^B$ for some constant $B\ge1$ and large $x$. Assume $|h_{n+1}-h_n|=O(1/S(h_n))$ for large $h_n$. Then, along indices with $h_n\to\infty$,
$$
 \limsup \frac{|\Delta C_n-h_n|}{\log_2\log S(h_n)}\ \ge\ \frac12.
$$
In particular, an unbounded, slowly changing drift cannot track the increments with uniformly bounded error. For this last conclusion we also give a short proof below without any quantitative condition on the drift.

## Many primes, even in the presence of cancellation

Write $G_n=\gcd(C_n,D_n)$ and $V_n=D_n/G_n$. We have $G_i\mid G_{i+1}$ and $V_{i+1}=a_iV_i/(G_{i+1}/G_i)$. If $G_{i+1}=G_i$, the factor $a_i$ is coprime to $V_i$. Otherwise any common prime would divide both reduced coordinates at $i+1$. Consequently each such step with $a_i>1$ contributes at least one new prime to $V_{i+1}$. At a growing-gcd step the number of prime factors lost is at most $\log_2(G_{i+1}/G_i)$.

For $e\ge t$ it follows that $D_t$ contains at least
$$
 t-O(1)-3\log_2 G_e
$$
distinct primes not dividing $G_e$. Indeed the number of growing steps and the total losses through time $t$ are each at most $\log_2 G_e$, and we discard at most this many further primes dividing $G_e$. For each retained prime $p$, $p\mid D_i$ and $p\nmid C_i$ for every $t\le i\le e$.

## A long interval with nearly constant slope

Suppose the limsup is less than $1/2$. Choose $0<\delta<1/4$ so the ratio is eventually at most $1/2-2\delta$ for large $h_n$. At a large level $X$ take
$$
 t=\lfloor\log_2\log S(X)\rfloor-L,\qquad Q=D_t,
$$
where the fixed positive integer $L$ makes $Q\le\sqrt{S(X)}$ by the assumed bound on $D_t$. Take $M$ to be the least multiple of $Q$ at least $X$. Throughout $X\le h_i\le 2X$ we have $\log_2\log S(h_i)=t+O(1)$, so
$$
 |\Delta C_i-h_i|\le(1/2-\delta)t.
$$

Take the first index $b$ with $h_b\ge M+3t$, and the last index before $b$ with $h_i<M+(1/2-\delta/2)t$. Let $a$ be its successor. The step bound makes $h_a=M+(1/2-\delta/2)t+o(1)$ and $h_b=M+3t+o(1)$. These times exceed $t$ since the increments of $h_i$ are bounded. All indices from $a$ to $b$ have $X\le h_i\le2X$. Let $c$ be the first index at or after $a$ with $h_c\ge M+(1/2+\delta/2)t$. Then $\Delta C_b>\Delta C_c$ by the two drift bounds. Choose $j$ with $c\le j<b$ and $\Delta^2 C_j\ne0$. Now $G_c\mid G_j\mid\Delta^2 C_j$, so $G_c=O(t)$ since the last difference has absolute value $O(t)$. Also $c-a\gg tS(X)$, since between $a$ and $c$ each change in $h_i$ is $O(1/S(X))$.

## The forbidden run

For $a\le i<c$ the integers $Y_i=C_i-Mi$ satisfy
$$
 0<\delta t/2\le Y_{i+1}-Y_i\le(1-\delta/2)t .
$$
Use the prime count with $e=c$. There are $t-O(\log t)$ distinct primes dividing $Q$ and hence $M$ that divide none of $Y_a,\ldots,Y_c$. Fix $w=\lfloor(1-\delta/2)t\rfloor$ of these primes. Assign a different one to each of $w$ consecutive integers by the Chinese remainder theorem. The resulting run of forbidden integers repeats with a period dividing $Q$. A sequence of integers increasing by at most $w$ at a step can never cross it, so $Y_c-Y_a<Q$. This contradicts the length of the crossing. The proof only needs the absolute drift controls in the displayed range, with arbitrary excursions before it.

**Short proof for bounded error.** Suppose $|\Delta C_n-h_n|\le K$ for all large $n$ and $\Delta h_n\to0$. Then $|\Delta^2 C_n|\le2K+1$ eventually, with infinitely many nonzero values since the increments are unbounded above. Thus all $G_n$ are bounded and the gcd stabilizes at $g$. Take any integer $w>2K+4$ and choose $w$ fixed primes dividing some $D_t$ but not $g$. Write $Q$ for their product. For arbitrarily large multiples $M$ of $Q$, the first crossing from $M+K+1$ to $M+K+2$ contains arbitrarily long intervals inside this band, since $\Delta h_n\to0$. During such an interval $C_i-Mi$ increases by at least one and at most $w$ per step. The same forbidden run bounds its total increase by $Q$, a contradiction.

## Consequences for reciprocal sums

For rational sum the transfer estimate is
$$
 \Delta C_n=C_n\left(\frac{a_n^2}{a_{n+1}}-1\right)+O(C_n/a_n).
$$
The last error is negligible in the examples. Each of the following hypotheses is therefore sufficient for irrationality.

* For fixed $1<\lambda<2$,
  $a_n^2/a_{n+1}=1+\lambda/n+o(n^{-\lambda}\log\log n)$.
  The perturbation is absolutely summable. Summing logarithms gives $C_n\sim c n^\lambda$ with $c>0$. Set $h_n=\lambda C_n/n$. Then $\Delta C_n-h_n=o(\log\log n)$, and $\Delta h_n=O(n^{\lambda-2})$. Take $S(x)=x^{\min(1,(2-\lambda)/(\lambda-1))}$ in the lemma. Its denominator $\log_2\log S(h_n)$ is asymptotic to $(\log\log n)/\log 2$.
* For fixed $c>1$,
  $a_n^2/a_{n+1}=1+1/n+c/(n\log n)+o(\log\log\log n/(n(\log n)^c))$.
  Again the perturbation is summable, so $C_n\sim Cn(\log n)^c$ with $C>0$. Take $h_n=(1+c/\log n)C_n/n$. Then the error is $o(\log\log\log n)$ and $\Delta h_n=O((\log n)^c/n)$. Use $S(x)=x$.
* For fixed $c>0$,
  $a_n^2/a_{n+1}=1+2/n-c/(n\log n)+o((\log n)^c\log\log\log n/n^2)$.
  Here $C_n\sim Cn^2/(\log n)^c$, and $h_n=(2-c/\log n)C_n/n$ has steps $O((\log n)^{-c})$ and error $o(\log\log\log n)$. Use $S(x)=(\log x)^c$ for large $x$.

All examples are secondary-rate results. The argument does not cover increments with arbitrary relative error tending to zero.
