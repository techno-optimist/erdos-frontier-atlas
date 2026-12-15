# Odd dimensions and the isosceles maximum

This appendix uses the same binary construction as [the parity argument](README.md).

**Theorem.** Let $n$ be odd, $D=n(n+1)/2$, and $k$ a positive integer congruent to 1 or 2 modulo 4. A two-distance set in $\mathbb R^n$ with squared distances $2k,2(k+1)$ has size at most
$$
 \begin{cases}
 D+1 & n\equiv1,5,7\pmod8,\\
 D+2 & n\equiv3\pmod8.
 \end{cases}
$$

Translate one point to zero. As in the parity argument the points generate an even integral lattice of rank $d\le n$, whose bilinear form modulo two has even rank $r\le n-1$. The construction of $\Phi,H$ works without any change and uses at most
$$
 d+r+\binom r2\le D
$$
coordinates. For $k\equiv2\bmod4$, both $k$ and $k+1$ have second binary digit 1, so the two identities (2) apply exactly as before. For $k\equiv1\bmod4$, add to $H$ the quadratic form
$$
 \sum_i a_i v_i^2+\sum_{(i,j)\in\mathcal P}v_i v_j .
$$
Its values at $\Phi(x)$ and $\Phi(x)+\Phi(y)$ are $Q(x)$ and $Q(x-y)$ modulo two. Now $[a]+a=1$ for $a=k,k+1$, so again all nonzero lifted points and their pairwise sums have value 1.

Write $m$ for the number of nonzero points. The polar Gram matrix $J_m+I_m$ has rank $m$ for even $m$, and $m-1$ for odd $m$. Thus $m\le D+1$. Equality requires $m$ odd and the lifts summing to zero, forcing $m+\binom m2=0\bmod2$. Therefore equality requires $m\equiv3\bmod4$, that is, $D\equiv2\bmod4$. For odd $n$, this is exactly $n\equiv3\bmod8$.

## Unrestricted distance ratios

In all odd dimensions $5\le n\le45$ these same bounds hold for the unrestricted two-distance maximum $g(n)$. Indeed, suppose $N\ge D+2$ points occur, and rescale the squared distances to $\gamma-1,\gamma+1$. Write $D_0$ for the squared distance matrix, $J$ for the all-ones matrix, and $A=D_0-\gamma(J-I)$. The integer symmetric matrix $A$ has eigenvalue $\gamma$ with multiplicity at least $N-n-2>N/2$, since $D_0-\gamma J$ has rank at most $n+2$. Every algebraic conjugate would have at least the same multiplicity, so $\gamma$ is rational and hence integral. Also $(A+J-I)/2$ has integer entries and has eigenvalue $(\gamma-1)/2$ on the vectors of the preceding eigenspace perpendicular to the all-ones vector, proving oddness of $\gamma$.

By the relative bound in [Yi, Lemma 8.4](https://arxiv.org/pdf/2611.05421v2#page=21),
$$
 \gamma^2\le \frac{(n+1)(N-1)}{N-1-n}<
 \frac{(n+1)^2}{n-1}\le \frac{46^2}{44}<49 .
$$
Consequently $\gamma$ is 3 or 5 and the theorem applies with $k=1$ or 2. In particular the proof for $g(23)$ can treat both ratios by the same argument.

## Consequences for isosceles sets

For
$$
 n\in\{25,29,31,33,37,39,41,45\}
$$
this gives
$$
 \operatorname{iso}(n)=\binom{n+1}{2}+1.
$$
Indeed neither $n$ nor $n-1$ is of the form $(2j+1)^2-3$, and [Yi, Corollary 1.5](https://arxiv.org/pdf/2611.05421v2#page=4) gives $\operatorname{iso}(n)=\max\{g(n),\binom{n+1}2+1\}$. The exceptional dimension 23 has $\operatorname{iso}(23)=278$ by Yi's Theorem 1.3.

The [remaining residue class](parity_three.md) admits the stronger bound $D+1$ too, by a signed sum and a second count of the odd distances. In particular the same isosceles formula extends to 27, 35 and 43.
