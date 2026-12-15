# All possible slow and fast powers for the largest holes

Take the [quadratic-phase factorial series](phase_rate.md) with
irrational $\alpha$, $p>2$, and write $\beta=1-1/p$.
Suppose the whole-plane covering radii $\rho_n$ of the derivative
zeros are finite. Write $N=n+1$ and measure the decay exponents by
$$
 \sigma=\liminf_{N\to\infty}\frac{-\log\rho_{N-1}}{\log N},
 \qquad
 \tau=\limsup_{N\to\infty}\frac{-\log\rho_{N-1}}{\log N}.
$$
Let $\mu$ be the irrationality exponent of $\alpha$, the supremum
of $\nu$ for which $|\alpha-a/q|<q^{-\nu}$ infinitely often.

**Claim.** The complete set of possibilities at fixed $p$ is
$$
 \boxed{\displaystyle
 2\le\mu\le p,\quad
 \sigma=\frac1\mu-\frac1p,\quad
 \frac{\beta(p-\mu)}{2p-\mu}\ \le\ \tau\ \le\ \frac12-\frac1p.}      \tag{1}
$$
Every pair in this region occurs even with $\rho_n\to0$.
In particular the two exponents must differ whenever $2<\mu<p$.
There is **no** phase giving one intermediate power
$\rho_n=N^{-\gamma+o(1)}$ for $0<\gamma<1/2-1/p$.
At fixed $p,\mu$ the fast exponent can still vary.

For example, $p=4$, $\mu=3$ forces the slow exponent $1/12$.
The fast exponent can be any number between $3/20$ and $1/4$.
For every one of these phases, over **any fixed bounded open disk**
the corresponding two exponents are $1/4$ and $3/8$.

## 1. Reading the covering radius from continued fractions

Write $q_i$ for the increasing denominators of convergents, starting
with 1. If the first two denominators coincide, keep the latter.
Use
$$
 B_i=\log q_i,\qquad d_i=\beta B_i-B_{i+1}/p,\qquad
 L_i=\inf_{j\ge i}d_j .
$$
The elementary continued-fraction facts needed are
$$
 \frac1{q_{i+1}+q_i}<\epsilon_{q_i}<\frac1{q_{i+1}},\qquad
 \epsilon_q\ge\epsilon_{q_i}\quad(0<q<q_{i+1}),
 \qquad \epsilon_q=\|q\alpha\|_{\mathbb R/\mathbb Z}.
$$
Indeed consecutive convergents form a unimodular basis, their
linear errors alternate in sign, and their absolute ratio
(previous divided by next) exceeds one. Writing any numerator and
denominator in this basis, a positive denominator below $q_{i+1}$
requires either a nonzero multiple of the first vector alone or
opposite signs on the coefficients. The linear error has magnitude
at least that of the first vector. For the displayed size bounds
use the complete quotient $\xi=[a_{i+1};a_{i+2},\ldots]$ with
$a_{i+1}<\xi<a_{i+1}+1$. The error magnitude of the $i$-th vector is
$1/(\xi q_i+q_{i-1})$. These identities follow by substituting the
tail into the finite fraction, using the determinant of consecutive
vectors. In particular
$$
                 \mu=1+\limsup_i B_{i+1}/B_i .                     \tag{2}
$$
For the upper bound in (2), take $q_i\le q<q_{i+1}$ and use
$|\alpha-a/q|\ge 1/(2q q_{i+1})$.

By [the all-scale formula](phase_rate.md), finiteness is equivalent
to $\inf_i d_i>-\infty$, so $\mu\le p$. Uniformly in $n$,
$$
 \rho_n\asymp_p
      \sup_i\frac{q_{i+1}}{(N+q_i q_{i+1})^\beta}.                 \tag{3}
$$
To see this, at each $x>0$ take the largest of
$\min(x/q,1/\epsilon_q)/(n+x)^\beta$ over all $q$. Every term is
dominated by the term for the preceding or equal $q_i$.
Replacing $1/\epsilon_{q_i}$ by $q_{i+1}$ costs at most a factor
of two. Each new term peaks at $x=q_i q_{i+1}\ge1$, where $n+x$
and $N+x$ are comparable. The extra baseline in the all-scale
formula is absorbed by taking $x=N$ and $q_i\le\sqrt N<q_{i+1}$.

At $t=\log N$ the negative logarithm of (3) is, up to a bounded
additive error,
$$
 P(t)=\inf_i\max\{\beta t-B_{i+1},d_i\}
     =\sup_i\min\{\beta t-B_i,L_i\},\qquad t\ge B_0+B_1.             \tag{4}
$$
For the equality take the last index $k$ with $B_k+B_{k+1}\le t$.
The terms through $k$ use their increasing lines and later terms
use their constants. Their infimum is
$\min\{\beta t-B_{k+1},L_{k+1}\}$. This gives equality because
for any proposed split $i$ the earlier terms are at least
$\beta t-B_i$ and the later ones at least $L_i$. In particular $P$
is nondecreasing and $\beta$-Lipschitz. Integer values of $N$ give
the same limiting exponents as allowing continuous $t$ since the
spacing of successive logarithms tends to zero.

## 2. The two extremes

For $d_i>0$ the quotient
$\max\{\beta t-B_{i+1},d_i\}/t$ is smallest at
$t=B_i+B_{i+1}$, with minimum $B_i/(B_i+B_{i+1})-1/p$.
If $\mu<p$, all sufficiently late $d_i$ are positive, and
any fixed prefix in the infimum can only give limiting quotient
$\beta$. Thus (2) and evaluation at these corners give
$\sigma=1/\mu-1/p$. For $\mu=p$ evaluation there still gives
$\sigma\le0$, and boundedness of the radii gives $\sigma\ge0$.

Use the second expression in (4) for the fast exponent. Put
$$
 R=\limsup_{i\to\infty}L_i/B_i .
$$
Then
$$
                 \tau=\frac{\beta R}{1+R}.                        \tag{5}
$$
Indeed for $i$ large with $L_i>0$ the quotient of the corresponding
minimum by $t$ is largest at $t=(B_i+L_i)/\beta$ and has value
$\beta L_i/(B_i+L_i)$. Fixed prefixes contribute zero in the limit,
negative values cannot increase the upper bound, and in case $R=0$
we already have $\tau\ge0$.

Since $\liminf d_i/B_i=1-\mu/p$, the same number is a lower bound
on $R$ by monotonicity of $B_i$ and boundedness below of $d_i$.
Also $L_i\le d_i\le(1-2/p)B_i$. Substitution in (5) proves (1).
Continuity of $P(t)/t$ and the vanishing logarithmic mesh show that
every intermediate exponent is a subsequential limit as well.

## 3. Constructing every pair

Fix $2\le\mu\le p$ and a desired $R$ between $1-\mu/p$ and
$1-2/p$. Choose the initial partial quotients arbitrarily until
$B_i$ is positive and large. We can prescribe
$$
 B_{i+1}=\ell_i B_i+O(1),\qquad 1\le\ell_i\le p-1,
$$
by taking $a_{i+1}=\lfloor q_i^{\ell_i-1}\rfloor$.
Indeed $q_{i+1}=a_{i+1}q_i+q_{i-1}$ then lies between
$q_i^{\ell_i}/2$ and $2q_i^{\ell_i}$. In every case $B_i$ tends
to infinity by the Fibonacci lower bound.

First suppose $\mu<p$. In each block starting at an index $j$ use
$\ell_i=p-1-pR$ until reaching the first index $k>j$ with
$B_k\ge B_j^4$. At $k$ use $\ell_k=\mu-1$ and restart at $k+1$.
Then $d_i=R B_i+O(1)$ at ordinary steps and
$d_k=(1-\mu/p)B_k+O(1)$ at the special steps. Formula (2) gives
the desired $\mu$. At every index $L_i\le R B_i+O(1)$, and at a
block start $L_j\ge R B_j-O(1)$ since all special steps from there
onward have $B_k\ge B_j^4$.

If $\mu=p$ and $R>0$, use the same ordinary steps and at special
steps use $\ell_k=p-1-p/\sqrt{B_k}$. Start sufficiently far out so
this is at least one. Now $d_k=\sqrt{B_k}+O(1)$ at those steps,
which gives the same estimates for $L_i$ and $L_j$. If $\mu=p$
and $R=0$ use the latter rule at every step. In all cases $d_i$
tends to infinity and (3) implies $\rho_n\to0$ by truncating to
a finite prefix and bounding the tail by $\sup_{i\ge j}\exp(-d_i)$.
This proves attainability.

At the corner $\sigma=\tau=0$ we could instead take
$\ell_i=p-1$ throughout. Then $d_i=O(1)$ and $\rho_n\asymp1$ by
(3). Even the pair of exponents does not decide shrinking there.

## 4. A fixed disk

For any $p>1$, irrational $\alpha$ and fixed nonempty bounded open
disk, replace $\rho_n$ by the supremum of distances over that disk.
No whole-plane finiteness is assumed. The corresponding two
exponents are
$$
                \frac{\beta}{\mu},\qquad \frac{\beta}{2},
$$
where $1/\infty=0$. The first assertion follows from Section 5 of
[the all-scale formula](phase_rate.md) by testing the powers on
both sides of $\beta/\mu$ and using (2). The distances shrink,
and no faster power than $\beta/2$ is possible even subsequentially.
Indeed Jensen's count there is $O(N^\beta)$ in a fixed disk
about zero containing a unit neighborhood of our test disk. The
area bound gives distances at least a constant times $N^{-\beta/2}$.

For the reverse estimate on a subsequence choose $N$ nearest
$q_i^{2/\beta}$. In the fixed-radius formula of that section,
denominators $q\ge q_i$ give at most $1/q_i$. For $q<q_i$ we have
$\epsilon_q\ge1/(2q_i)$, giving the same order. An enclosing
origin-centered disk thus gives the matching estimate.

## Scope

This is a deduction from the proposed analytic estimates in
[phase_rate.md](phase_rate.md). It concerns one explicit family.
The distance to the nearest zero and the distribution of all zeros
are different statistics. For related work on smooth Taylor
coefficients with quadratic phases and distribution estimates under
Diophantine conditions see [Benatar, Borichev and Sodin, Theorem 4](https://arxiv.org/pdf/2104.04812#page=37).
No priority claim is intended.
