# A second approximation for index three

Local research draft 14 Dec 2026. All row hypotheses and variables are those of the [cubic note](../codex-699-cubic-20261214/README.md). The estimate counts possible exceptions without deciding existence. It does not change the cost of our earlier listing algorithm.

**Proposition.** For index three the number of possibly bad rows $n\le X$ is $O(X^{7/36})$.

In the notation of the cubic note, $H=2^{h-1}g$, $g\in\{1,3\}$, $n=2Hv$, and $M=Hv-1=AB$. For bad pairs the positive integers $a,s$ satisfy
$$
aAv^2=3+sB^2,\qquad av^2<3B,\qquad sB^2<3M,\qquad
a^2s<27H/v^3.
$$
Fix a dyadic interval $V\le v<2V$. Given $H,a,s$ there are at most $O(1)$ choices of $v$ in the interval, since the reduced fraction $B/v$ differs from $(aH/s)^{1/3}$ by less than $6/V^3$ and distinct fractions have spacing at least $1/(4V^2)$. This is the original approximation.

## A complementary near-integer

Using $AB=Hv-1$ we get
$$
v^2(aA^3-sH^2)=3A^2-s(2M+1).
$$
Both terms on the right are positive and $s<3A/B$ implies $s(2M+1)<9A^2$. Factoring a difference of cubes now gives
$$
\left|A-F(s)\right|\le 9/(aV^2),\qquad F(t)=(H^2t/a)^{1/3}.
$$

## Integer interpolation

Consider $S\le s<2S$ for a power of two $S$. Set $L=H^{2/3}a^{-1/3}S^{-11/3}$ and $E=9/(aV^2)$. Throughout the interval $|F^{(4)}|/4!$ lies between $cL$ and $CL$ for positive absolute constants. In fact it is $(10/243)H^{2/3}a^{-1/3}t^{-11/3}$.

If $5E<cL/2$, take five distinct integer inputs $s_i$ with corresponding integers $A_i$. Their fourth divided difference is
$$
D=\sum_i\frac{A_i}{\prod_{j\ne i}(s_i-s_j)}.
$$
Replacing the $A_i$ by $F(s_i)$ changes it by at most $5E$ since the inputs are distinct integers. The mean value theorem for divided differences gives $0<|D|\le(C+c/2)L$. But $D\prod_{i<j}(s_j-s_i)$ is a nonzero integer. Thus the span of every five inputs is at least a constant times $L^{-1/10}$. Grouping ordered inputs in consecutive fives bounds their count by $O(1+SL^{1/10})$.

## Summation

We can pay $O(H^{7/29})$ directly for all $v<H^{7/29}$ and the one dyadic interval straddling that threshold. For intervals $V\ge H^{7/29}$ write $T=27H/V^3$. Only $a^2 S\le T$ matters. Uniformly,
$$
E/L\ll H^3/(a^8 V^{13})\le H^{-4/29}.
$$
Thus the interpolation hypothesis holds for all sufficiently large $H$. The bounded exceptional $H$ give bounded contributions by $v^3<27H$. Also $SL^{1/10}=H^{1/15}a^{-1/30}S^{19/30}\gg 1$ since $a\le\sqrt{27H}$. Summing over dyadic $S\le T/a^2$ then positive $a$ gives
$$
O\left(H^{1/15}T^{19/30}\sum_{a\ge1}a^{-13/10}\right)
=O(H^{7/10}V^{-19/10}).
$$
Summing the remaining dyadic intervals over $V\ge H^{7/29}$ costs $O(H^{7/29})$. We may independently use the trivial $X/(2H)$ bound on the number of positive integers $v$. Summing the lesser bound over the two geometric progressions $H$ split at $X^{29/36}$ gives $O(X^{7/36})$ as claimed.
