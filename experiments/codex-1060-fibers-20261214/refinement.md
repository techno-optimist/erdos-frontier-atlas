# P1060 supplement · the odd-exponent branch

The collision test in §1 of the companion note and its small-prime reduction in §2 yield a further improvement. The general coefficient can be taken as
\[
 C_*=\log(5463/5000)-\tfrac12\log(709/1000)
     =0.2605100532\ldots .
\]
The odd-target result in the companion note stands separately.

Keep the fixed small-prime exponents and $P,z,M$ of §2, taking $z>2$. Set $t=709/1000$ and $\lambda=5463/5000$. For any $Q\subseteq P$, consider a family $\mathcal F$ of nonnegative exponent vectors on $Q$ satisfying two conditions.

1. Every two distinct vectors have a coordinate where the shifted exponents are incomparable by divisibility.
2. For a fixed positive integer $R$ and every vector $e$, if $Q\ne\varnothing$ then
\[
 \left(\prod_{q\in Q}q^{e_q}\sigma(q^{e_q})\right)_{\le\max Q}\mid R ,
\]
where the subscript retains prime powers with base at most the cutoff.

Then
\[
 W(\mathcal F):=\sum_{e\in\mathcal F}t^{\sum e_p}
 \le \lambda^{\log R/\log z}. \tag{1}
\]
At the root, use $Q=P$, $R=n$, and the vectors from actual preimages. The hypotheses hold by §1 and multiplicativity. Since each summand is at least $t^{M/2}$, (1) gives the claimed coefficient after summing over small-prime choices.

**Proof of (1).** Induct on $|Q|$, with empty set giving at most one vector. At $p=\max Q$ let $c=v_p(R)$ and $R'=R/p^c$. For any chain $J\subseteq\{0,\ldots,c\}$ of exponents comparable after shifting by 1, restrict to $e_p\in J$ and delete coordinate $p$. The projection is injective and preserves condition 1, since $p$ cannot separate two vectors in this branch.

The truncation in condition 2 ensures that $e_p\le c$, and allows the divisor sums of smaller primes to contain $p$ even after removing $p^c$ from the budget. In an ordinary branch the truncated product for the next level divides $R'$. In a branch containing **only odd** exponents, $p+1\mid\sigma(p^{e_p})$. Every prime factor of $p+1$ is smaller than the odd prime $p$. Thus the next truncated product divides $R'/(p+1)$, or the branch is empty when $p+1\nmid R'$. In this latter type the inductive bound gains a factor at most $\lambda^{-1}$ because $p+1>z$.

Cover the exponents using chains with nonnegative coefficients such that those containing $j$ have total coefficient at least $t^j$. Summing their projected inductive bounds with these coefficients upper-bounds $W(\mathcal F)$. After factoring out $\lambda^{\log R'/\log z}$, it suffices that the sum of coefficients, discounted by $\lambda^{-1}$ on odd-only branches, is at most $\lambda^c$, since $p>z$.

For $c=0,1$, use one chain of weight $1$. Otherwise group the positive exponents by the odd part of $j+1$ and include zero in each chain. Weight each by $t^j$ for its least positive member $j$. Write
\[
 Z_c=t+\sum_{i=1}^{\lfloor c/2\rfloor}t^{2i}.
\]
For $2\le c\le5$, $0<\delta=Z_c-1<t$. Move weight $\delta$ from the chain with odd part $1$ to a copy omitting zero. Its positive exponents are $1,3,7,\ldots$, so this copy earns the discount. Zero still has weight $1$. The total cost is
$1+(Z_c-1)/\lambda\le\lambda^c$,
as follows by direct rational substitution for $c=2,4$ and then monotonicity for $3,5$. For $c=6$ the original weights already give $Z_6<\lambda^6$ and $Z_6>1$. For $c\ge7$, $1<Z_c\le t+t^2/(1-t^2)<\lambda^7$. This proves the induction.

The script `verify.py` checks these coefficient inequalities exactly. The main argument is an informal proof for review.
