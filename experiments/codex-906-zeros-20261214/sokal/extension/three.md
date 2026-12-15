# Crossings of the two reciprocal laws

Use [the two probability laws](../ratio/README.md) $X_j$ with masses $b_{j,n}=[q^n](1-\eta_j)$ at $n=1,2,\ldots$, with means $je$ for $j=1,2$. The following are proposed refinements of the uniform comparison.

**Point masses.** We have
$$
 \begin{array}{ll}
 b_{2,n}<3b_{1,n} &\text{exactly for }n\in\{1,2,3,4,5,6,7,9,11,13,22,24,26\},\\
 b_{2,n}<2b_{1,n} &\text{exactly for }n\in\{1,2,3,7\}.
 \end{array}
$$
In both lines strict reverse inequality holds at all other indices.

**Tails.** For $k\ge1$ write $S_k=\Pr(X_2>k)/\Pr(X_1>k)$. Its sharp minimum is $5/3$, attained only at 1. Furthermore
$$
    S_k>2\iff k\ge2,\qquad S_k>5/2\iff k\ge3,\qquad
    S_k>3\iff k\ge7.
$$
There is no equality at any of these three levels.

**Size bias.** Let $Y_j$ have the size-biased law of $X_j$, giving mass $n b_{j,n}/(je)$ at $n$. Then $\Pr(Y_2>k)>\Pr(Y_1>k)$ for every $k\ge1$. There exists a coupling with
$$
       Y_1\le Y_2,\qquad
       \Pr(Y_1\ne Y_2)=\frac{647687}{933120e},
$$
which is minimal among all couplings, including those without an order constraint. In fact the positive part of the first mass function minus the second is supported on $\{1,2,3,7\}$ and sums to the displayed number. Keep the common mass unchanged and couple the residual laws by a common uniform quantile. The order follows from stochastic dominance, which is preserved by subtracting the common mass. Any coupling must disagree on at least that much mass.

## Proof and checks

The extra derivative inequality used here is
$$
      T(\theta)+\Re D^3(\eta_2-3\eta_1)>0,\qquad 0<\theta\le\pi,
$$
where $T(\theta)=\sum_{j=1}^{72}a_j\cos(j\theta)$ with coefficients in order given by the integer list **TUPLE** of [three.py](three.py) divided by 10000. The sign argument from [the upper comparison](../ratio/README.md) applies unchanged, using $(\eta_2-3\eta_1)(q)\sim-e(1-q)$ at 1, yielding $b_{2,n}>3b_{1,n}$ for $n>72$.

On the small arc set $\theta=h^3$, $0<h\le H=13/32$. Use the two root and derivative enclosures of [the small arc proof](../ratio/estimates.md) on 1,024 equal intervals in $[0,H/2]$ and 8,192 equal intervals in $[H/2,H]$. The radius in the logarithmic root variable is $H/8192$ in the first half and $H/16384$ in the second. For a cell with midpoint $h_0$ put $\theta_0=h_0^3$. Enclose
$$
 T(\theta_0)+T'(\theta_0)(\theta-\theta_0)
$$
using the powers of the interval exponential of $i\theta_0$. Add an error interval of radius
$$
         \tfrac12\sum |a_j|j^2 \max_{\rm cell}|\theta-\theta_0|^2 .
$$
Any binary64 value of $\theta_0$ serves as the expansion center. The function in [three.cpp](three.cpp) uses interval arithmetic in the comparison after multiplying by $h^4$. The minimum certified lower bound exceeds 0.110.

For the exterior, use the [alternative exact estimates](README.md) and the degree-seven Taylor expansion of each cosine with error bounded by $j^8d^8/8!$ as in [the derivative estimates](../ratio/estimates.md), combining the two reciprocal models with signed multipliers $-3,1$ and absolute multipliers $3,1$ in their errors. The criterion passes on 248 intervals. The two copies of the trigonometric correction are checked for exact agreement.

Through degree 72 the Lagrange inversion in [the control notes](README.md) gives all remaining point-mass comparisons. It checks the ordinary tail comparisons by subtraction from 1 and the size-biased comparisons by taking partial sums of $n(b_{2,n}-2b_{1,n})$. The exact sum of the negative terms in this last sequence is $-647687/466560$. The strict signs of both types of tail differences after degree 72 follow by summing the pointwise bounds.

## Replay

Use the assumptions of the ratio proofs. The C++ wrapper imports the enclosure routines from the main small-arc certificate.

    c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off three.cpp -o recheck
    ./recheck
    python3 -IB three.py
