# P699 determinant review · 14 December 2026

I found no gap in the derivation of the $O(X^{15/79})$ count for cubic rows and pairs. I reviewed the exact reduction in the cubic note and the four drafts on interpolation, global counting, local bounds and pairs. This is an independent mathematical review. The listing algorithm retains its separate exponent, and I did not rerun the finite exclusion search.

## Critical spacing

The first gap extraction works since $10(2.699)=26.990<26.995$. It suffices for the linear denominator, where the rounding exponent is at most $-16.489$. For a quadratic denominator the seven-column step is essential. Its three exponents at spacing $Y^{3.70}$ are bounded above by $-14.266,-1.47,-19.272$. Thus every interval of this width has a common linear-denominator or polynomial relation when there are at least seven points. The earlier cases bound the count there uniformly. Taking every $(B+1)$st point for such a bound $B$ gives the required separation in the full interval.

The conservative spacing window from the quadratic first coefficient and the one-error seven-column term is $4433/1200<u<3.798$ for spacing $Y^u$. At $u=3.70$ the leading divided-difference determinant coefficient is $-10/59049$. The sixth difference needs its rounding term. Keeping it gives coefficient exponents at most $-6.185,-25.194$, enough for $L=Y^{6.15}$. The first margin is $0.035$.

## Local determinant

After cancellation, multiplying each row by $Q^r$ gives independent polynomial columns by successive reduction modulo $Q$. Their degrees are at most $N-1$, so evaluation at any $N$ distinct abscissae preserves independence. Subtracting the interpolating cubic adds only terms of smaller $A$-degree. Reducing $s^b A$ stays within weight $b+3$ because $4\le b+3$. Each reduction lowers the $A$-degree or holds that degree fixed and lowers the $s$-degree. This proves termination and triangularity without any bound on the coefficients of the interpolating cubic. After translation the numerator degree is at most $b+3$, so clearing denominators still respects the $N-1$ cutoff.

For $b=1,2$ the triples $(\binom N2,\sum i,\sum j)$ are $(80200,45150,5050)$ and $(125751,45551,10100)$. The resulting exponents are $-52322.75$ and $-13157.99$. The coefficient of degree five in the residual correctly includes the divided difference of $Q$.

## Global count

The additional cuts overlay the original partition, so their counts add. The four root terms sum with powers $197/14,15,59/4,157/13$ of $Y$. Outside the critical box the smallest saving on the second term is $1/26250$, enough to absorb $Y^\epsilon$ with $\epsilon=1/40000$. Inside the box the additional width cuts cost $O(Y^{14.99})$. The geometric split and the pair bound apply since $15/79>1/6$.

## Replay

Run `python3 -IB check.py` here. The checker uses exact rational arithmetic for the bounds and tests polynomial identities on independent fixtures, including cubic translation at $r=1,2,3,4$. The full-size determinant exponents use all columns at $r=100$. The checker rejects four deliberate changes. Spacing $3.80$ permits a positive seven-column exponent $0.006$, while $3.69$ gives a quadratic coefficient estimate of $-6.133$, insufficient for the chosen $L$. An uncancelled common factor makes the cleared matrix singular, and dropping the slope of $Q$ breaks the residual identity. These failures concern the specified proof steps. The checks do not formally verify the theorem.
