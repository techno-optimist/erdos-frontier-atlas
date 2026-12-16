# Certifying the sign of the log-curvature

This is the numerical step for the two fixed [terminal trees](trees.md). Throughout, $D=d+1$ and the central occupation probability is $s=q$. We prove

$$
 f(x)f''(x)-f'(x)^2>0 \qquad (|x|\le 10^{-5})
$$

for the limiting density of $S$ in [the local limit argument](limit.md).

## Exact quantities

At a root with child data $r_j,\mu_j,\Delta_j$ the recursions are

$$
 r=\frac{\lambda}{\prod_j(1+r_j)},\qquad
 \Delta=1-\sum_j\frac{r_j}{1+r_j}\Delta_j,\qquad
 \mu=\sum_j\mu_j+\frac{r}{1+r}\Delta.
$$

Indeed, a vacant root leaves independent child trees with their usual weights, whereas an occupied root forces each child vacant. The independence number and gain follow the integer rule in [the constructions](trees.md).

The script [curvature.py](curvature.py) bisects $r(1+r)^d-\lambda$ on $[79,80]$ and $[56,57]$, respectively. Each sign check is rational, including a final sign check at both ends of the rounded enclosure. Continuity suffices and uniqueness is unnecessary. All subsequent interval endpoints are integers divided by $10^{72}$, rounded outwards. The only decimal strings emitted are for displaying enclosures.

Write $B=dp^2$ here. The checker verifies $B-1>0.23$ for $d=2$ and $B-1>0.34$ for $d=3$. The conditional variance formulas in [the constructions](trees.md) follow by taking variances in the recursions of $W_0,W_1$ and hold for either $d$. They give $v_i<1$ and $E W_i^2<2$. In particular each conditional characteristic function $\phi_i$ has Lipschitz constant at most two. The exponential moment bound gives

$$
 E e^{\pm W_i}\le m=\exp\left(1+\frac1{8(B-1)}\right).
$$

Bound the exponential at the two rational worst-case arguments by the terms through degree ten plus a geometric tail. The code checks $2m<12$ and $48m^D<b_4$, with $b_4=6000$ or $12000$, respectively. Thus $E|W_i|^3/6<12$ by the exponential series. Conditional on the center the summands of $S$ are independent, each with both signed exponential moments bounded by $m$. Hence $E|S|^j\le2j!m^D<b_4$ for $0\le j\le4$.

## The finite calculation

Let $H=160$ and $L=16$. At each mesh point $t=j/H$ on $[0,L]$, start at $u=t/(-a)^{50}$ with

$$
 \phi_i(u)=1+\mathrm i(i-q)u-\tfrac12(v_i+(i-q)^2)u^2+E_i,
 \qquad |E_i|\le 12|u|^3.
$$

Here $\mathrm i$ denotes the imaginary unit and $i\in\{0,1\}$ is the root state. This follows by Taylor's theorem with the real phase of the complex exponential. Fifty iterations of

$$
 (X,Y)\longmapsto(((1-p)X+pY)^d,X^d)
$$

give enclosures for $\phi_0(t),\phi_1(t)$. Indeed one iteration changes the argument by a factor $-a$. The characteristic function of $S$ is then

$$
 F(t)=(1-q)((1-p)X+pY)^D+qX^D.
$$

For $j=0,1,2$ the quantity $\pi f^{(j)}(0)$ is the integral from zero to infinity of $\Re((-{\rm i}t)^jF(t))$. Each fourth derivative of these integrands on $[0,L]$ is bounded in modulus by $(L^2+8L+12)b_4$ using the product rule and moment bounds. The composite Simpson error on this interval is at most

$$
 \frac{L(L^2+8L+12)b_4}{180H^4}<10^{-3}.
$$

## The rest of the line

Let $M(t)=\max_i|\phi_i(t)|$. The checker tests $M$ on the mesh of each given seed interval, with $2/H$ to spare for extension to the whole interval by the Lipschitz bound.

| $d$ | seed $[u,v]$ | upper bound $z$ | starting step $k$ |
|---|---|---|---|
| 2 | $[4,8]$ | $1/8$ | 3 |
| 3 | $[3,7]$ | $3/10$ | 2 |

Since $au<v$ and $a^ku<L$, the inequality $M(t)\le M(t/a)^d$ gives, for $L a^j\le t\le L a^{j+1}$,

$$
 |F(t)|\le M(t)^D\le (z^{Dd^k})^{d^j}.
$$

Indeed divide by $a$ until the seed interval is reached, using at least $k+j$ divisions by choosing the quotient in $[u,au)$. Put $b_*=z^{Dd^k}$. For each power $0\le m'\le3$, the integral of $t^{m'}|F(t)|$ on this shell is at most $(3^{j+1}L)^4 b_*^{d^j}$ since $a<3$. Successive bounds decrease by a factor at least two, as $3^4 b_*<1/2$. The total is below $2(3L)^4 b_*<10^{-6}$.

## Conclusion

The resulting enclosures, including both errors, give

| $d$ | $\pi f(0)$ | $\pi f'(0)$ | $\pi f''(0)$ |
|---|---|---|---|
| 2 | $(0.6040,0.6061)$ | $(0.0036,0.0057)$ | $(0.0348,0.0369)$ |
| 3 | $(0.5404,0.5425)$ | $(0.0104,0.0126)$ | $(0.0022,0.0043)$ |

To see explicitly that the curvature persists, the checker sums an upper bound smaller than 64 on $\int_0^{16}(1+t^3)|F(t)|\,dt$. On each mesh cell use its right endpoint for $1+t^3$ and bound $M$ by the largest sum of the absolute real and imaginary parts at the left endpoint plus $2/H$. Raise the latter to power $D$ to bound $|F|$. With the tail added, each of $\pi f,\pi f',\pi f''$ has Lipschitz constant at most 65. Thus on $|x|\le10^{-5}$ we have

$$
 \pi f(x)>0.53,\qquad |\pi f'(x)|<0.014,\qquad \pi f''(x)>0.0015 .
$$

Since $0.53\cdot0.0015>0.014^2$, the claim follows. Even without the explicit radius, the sign at zero and continuity would suffice.

## A second route to the sign

The independent implementation [moments.py](moments.py) uses the same branching equations and a different numerical argument. It enumerates vertex subsets of the two terminal trees to get their conditional polynomials. It encloses the activity by exact rational bisection, then uses dyadic balls with denominator $2^{640}$. To check the auxiliary rank shift, it propagates the ratio of the vacant-root and full partition functions and their two logarithmic derivatives on the decorated tree.

For the curvature calculation let $X(z),Y(z)$ be the moment-generating functions of $8W_0,8W_1$, and $V=(1-p)X+pY$. Their constants are one, their linear terms given by the means, and

$$
 X(z)=V(-z/a)^d,\qquad Y(z)=X(-z/a)^d .
$$

At degree $k\ge2$ the unknown coefficients $X_k,Y_k$ occur linearly. Write $u=(-1/a)^k$ and $b=du$. With $N_X,N_V$ the coefficients of degree $k$ in the $d$th powers **after truncating their inputs at** $k-1$, solve

$$
 X_k=b((1-p)X_k+pY_k)+uN_V,\qquad Y_k=bX_k+uN_X.
$$

The program bounds the inverse of the denominator $1-b(1-p+pb)$ at every step. The terms through degree 800 of $U=(1-q)V^D+qX^D$ then give the corresponding moment-generating series of $8S$. Integrate $\Re((-\mathrm i t)^j U(\mathrm i t/8))$ term by term up to 8 for $j=0,1,2$. The coefficient of degree $k$ contributes zero for odd $k-j$ and otherwise $(-1)^{(k-j)/2}8^{j+1}U_k/(k+j+1)$.

On $0\le t\le8$, the discarded series at argument $\mathrm i t/8$ is bounded by $(2/3)^{801}$ times the absolute moment series at radius $12/8$. For each relevant random variable $Z=W_0,W_1,S$, that majorant is

$$
 E e^{12|Z|}\le 2\exp\left(D\left(12+\frac{12^2}{8(B-1)}\right)\right)<2e^{280}.
$$

Hence the error is below $10^{-12}$ using $e<11/4$, or at most $8^3\cdot10^{-12}$ after weighting and integration.

For the Fourier tail, check the degree-800 series of the two conditional transforms in modulus below $0.23$ at mesh points $j/32$, $102\le j\le224$. The nearest point, the Lipschitz bound and the truncation error give $M(t)<0.27$ throughout $[102/32,7]$. This interval covers a full scaling step. At $t\ge8$ use at least two steps for the binary and one for the ternary tree. The first shell then has $|F|\le0.27^{12}$ for either arity. Using the same shell argument through weight $t^2$, with $a_+=1.58$ or $2.02$ respectively, bounds the entire tail by $2(8a_+)^3 0.27^{12}/3$. These calculations certify the strict sign at zero without Simpson integration or the small-argument Taylor seed. They test the numerical step, while the two methods rely on the same mathematical limit argument.

[controls.py](controls.py) checks the terminal recurrence by exhaustive subsets at four activities, verifies rejection of two singular inversions, removes the characteristic-function iterations, and truncates the second implementation to a deliberately insufficient degree. All four damaged tests must be rejected for their intended reasons.
