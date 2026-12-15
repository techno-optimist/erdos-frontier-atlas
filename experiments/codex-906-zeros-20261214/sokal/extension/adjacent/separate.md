# Separating the two renewal thresholds

Use the notation of [the quotient theorem](renewal.md).
The two limiting maximal normalized powers are genuinely different.
We propose the bounds
$$
                       \lambda_2<\tfrac25<\tfrac5{12}\le\lambda_1 .
$$
We use the two profile estimates below and the preceding proofs,
including [the product profiles](convex.md) and [the Airy tests](profile.md).
All decimal constants in inequalities denote rationals.

## 1. A positivity criterion for the first threshold

Take $\lambda=\tfrac5{12}$, $K=K_1$, $Q=Q_1$ and put
$$
 P(t)=tK(t),\qquad J(t)=\mathcal J_{1,\lambda}(t),\qquad
 F(t)=1-\lambda\int_0^t J(x)\,dx,\qquad A(t)=\int_0^t F(x)\,dx.
$$
Here $F$ denotes the candidate survival probability.
For convolution on the positive half-line the following identities
hold without sign assumptions.
$$
 tJ(t)=P(t)-\lambda(P*J)(t),\qquad
 tF(t)=((1-\lambda P)*F)(t).                                     \tag{1}
$$
Indeed the Laplace transforms of $J,F,P$ are
$(1-e^{-\lambda Q})/\lambda,\ e^{-\lambda Q}/s,\ -Q'$.
Differentiate the first two and use uniqueness.
All functions in (1) are continuous, with at most polynomial
growth, by the inversion argument in the quotient theorem.

We use these estimates, proved in §3.
$$
\begin{gathered}
 0<P(t)\le1.16\quad(t>0),\qquad
 P \text{ is increasing up to }0.438,\\
 P(t)>0.97\quad(0.438\le t\le1.5),\qquad
                \int_0^1(1-t)K(t)\,dt<1/2,\\
 |P(t)-1|\le0.12/t+0.266/t^2,\qquad
 |tP'(t)|\le0.033+1.208/t+0.266/t^2\quad(t\ge1.5).
\end{gathered}                                                     \tag{2}
$$

Since $1-\lambda P>0.515$, the second equation of (1) precludes a
first zero of $F$. Thus $F>0$, and $tF(t)\ge0.515 A(t)$ gives
$A(x)\le A(t)(x/t)^{0.515}$ for $0<x\le t$.
The first equation of (1) gives $J(t)>0$ for small positive $t$,
since $P$ increases there and $J$ is bounded.

Suppose $t$ is a first positive zero of $J$. Then $F$ is decreasing
on $[0,t]$. For $t\le0.438$ we get $tJ(t)\ge P(t)F(t)>0$,
a contradiction. If $t\ge1$ then $J\le K$ up to $t$ by (1),
hence
$$
 A(1)\ge1-\lambda\int_0^1(1-x)K(x)\,dx>1-\lambda/2 .
$$
Thus $F(t)\ge0.515 A(1)t^{-0.485}>0.40/\sqrt t$.
For $0<t\le1$ the same argument gives
$$
 A(t)/t\ge1-\lambda\int_0^t(1-x/t)K(x)\,dx>1-\lambda/2,
$$
hence $F(t)>0.40$.

For $0.438\le t\le6$ it now follows that
$tJ(t)\ge P(t)-1.16(1-F(t))>0$.
For $t\le1.5$ this follows directly from (2), and on $[1.5,6]$
use
$$
          0.16\sqrt t+0.12/\sqrt t+0.266/t^{3/2}<1.16\cdot0.40
$$
by convexity in $\log t$ and evaluation at both endpoints.

Finally let $t\ge6$. For $0<x\le t$,
$$
 \frac{F(x)}{F(t)}\le \frac{A(x)/x}{0.515 A(t)/t}
                   \le \frac{\sqrt{t/x}}{0.515}.
$$
By (2) we have $P(t)>0.97$ and $P(t-x)-P(t)\le0.19$ throughout.
For $0\le x\le t/5$ the latter difference is at most $0.38x/t$,
since $(5/4)(0.033+1.208/4.8+0.266/4.8^2)<0.38$.
Hence, using $-F'=\lambda J\ge0$ up to $t$,
$$
\begin{aligned}
 P(t)-\frac{tJ(t)}{F(t)}
 &=\frac1{F(t)}
       \int_0^t (P(t-x)-P(t))(-F'(x))\,dx\\
 &\le\frac{0.38}t\int_0^{t/5}\left(\frac{F(x)}{F(t)}-1\right)dx
        +(0.19-0.38/5)\left(\frac{F(t/5)}{F(t)}-1\right)\\
 &\le0.38\left(\frac{2}{0.515\sqrt5}-\frac15\right)
       +0.114\left(\frac{\sqrt5}{0.515}-1\right)<0.966.
\end{aligned}
$$
The first inequality is integration by parts with the piecewise
linear upper bound, including its jump at $t/5$. This again
contradicts $J(t)=0$. Positivity of $J$ proves $\lambda_1\ge\tfrac5{12}$.

## 2. An obstruction for the second threshold

Take $K=K_2$, $Q=Q_2$ and $\lambda=0.4$. If $\lambda$ were
admissible, $p=\lambda\mathcal J_{2,\lambda}$ would be a probability
density with Laplace transform $\widehat p=1-e^{-\lambda Q}$.
As in §3 of the quotient proof, $\lambda K$ would then have
transform $-\log(1-\widehat p)$.

For $L=-\log(1-z)$ the series $L-L^2/2+L^3/6$ is coefficientwise
nonnegative. Its derivative is $(1-L+L^2/2)/(1-z)$. The coefficient
of degree $j$ there is
$$
      1-\sum_{i=1}^j\frac1i+\sum_{i=1}^j\frac{H_{i-1}}i ,
 \qquad H_l=\sum_{r=1}^l\frac1r .
$$
It is zero at $j=1,2$ and increasing thereafter.
Consequently
$$
              K-\frac15 K^{*2}+\frac{2}{75}K^{*3}\ge0               \tag{3}
$$
pointwise. Indeed replace $z$ by $\widehat p$ to obtain the
transform of a nonnegative combination of convolution powers of
$p$ after dividing by $\lambda$. Use monotone convergence at every
positive abscissa, uniqueness of Laplace transforms and continuity
of the left side.

At $t=0.705$ the interval check of §3 gives
$$
      K(t)<1.236,\qquad K^{*2}(t)>6.206,\qquad K^{*3}(t)<0.028 .
$$
The left side of (3) is therefore below $-0.004$, excluding
$\lambda=0.4$. Closedness and downward closure in the quotient proof
give $\lambda_2<0.4$.

## 3. Checking the profiles

Use [the Airy tests](profile.md) with the word sums $f_j$ there and
the additional $H_2$ in [the product argument](convex.md).
They give
$$
      tK_1=(5 f_2+ f_5)/2,\qquad
      tK_2=(35 f_2+15 f_5+f_8)/8
           =\sum_{\rm words} h b e^{-2b/3} H_5 .
$$
The last simplification is the polynomial identity
$35H_2+15H_5+H_8=8bH_5$.
On $0<t\le1/8$, $b\ge1.385^3/(9t^2)>18$ in every word.
Here $0<H_2\le H_5$ and $1/t\le2\sqrt b$. The bound for $H_5$
in §3 of [the crossing proof](../../crossing.md), together with
$\sum |h|e^{-G}<1$, gives for $i=1,2$
$$
  0<K_i(t)\le
       \sup_{b\ge18}80 b^3\exp(-4b/3+(9b/64)^{1/3})<0.001 .
$$
Use monotonicity and evaluation at 18. Positivity was proved
in the profile and product arguments.

For $t\ge1.5$, §3 of the product argument gives
$|P-1|\le11a/(4t)+7b/(3t^2)$ with
$a=35/(256\pi)$ and now $b=a+0.07$. This implies the bound in (2).
Since $tP'=P-t^2\chi$, apply §1 of the Airy tests, namely
$|t^2\chi-1|\le3a/4+(2a+1)/t$, for the derivative estimate there.
In particular $P<1.16$ for $t\ge1.75$. On $[1.5,1.75]$ use
$|tP'|<0.96$, $\log(7/6)<0.155$ and $P(1.5)<1.01$ from the
interval check. This again gives $P<1.16$.

On $[1/8,1.5]$ run [separate.py](separate.py) after the parent
checks for the profile and product theorems.
The same 47 word types, outward interval calculations and total
tail bounds for $b\ge32$ apply. Before restoring the common
factor $\operatorname{Ai}(0)$, allow $10^{-9}$ for $tK_1$ since
$H_2\le H_5$ on that tail and the $f_5$ allowance is $10^{-10}$.
For $tK_2$ use the $10^{-8}$ allowance for $f_8$, since the
bound $500 b^{5/2} e^{-4b/3}$ used there covers $bH_5$ with
its exponential and normalization. At a straddling interval the
$H_5$ contribution already takes the hull with zero. Multiply
that enclosure by the retained interval for $b$.

The program verifies $0.97<P<1.12$ from $0.438$ through $1.5$
on 457 cells and checks the tighter endpoint bound.
Before $0.438$ use $K_1>0$ and $K_1'=-\chi>0$.
For $\int_0^1(1-t)K_1(t)\,dt$ use $0.001/8$ up to $1/8$ and
an upper sum with spacing $1/400$ thereafter, bounding
$(1-t)/t$ by its value at each left endpoint. This gives an
upper bound below $0.487$ and proves the remaining parts of (2).

For the convolution test set $T=0.705$, $m=2400$ and $\ell=T/m$.
Enclose $K_2$ by $[l_j,u_j]$ on $[j\ell,(j+1)\ell]$,
$0\le j<m$, using the small-argument bound if needed.
These endpoints are nonnegative. Then
$$
 K_2^{*2}(T)\ge \ell\sum_{j=0}^{m-1}l_j l_{m-1-j},\qquad
 K_2^{*3}(T)\le \ell^2\sum_{i+j<m}u_i u_j
                    \max(u_{m-i-j-1},u_{m-i-j-2})
$$
with $u_{-1}=0$. Indeed on each rectangle of two mesh cells
the third argument $T-x-y$ is in one of the indicated cells
or negative. Zero extension therefore gives the stated upper
bound. All comparisons use integers or rational numbers.
Printed decimals are for diagnostics only.

~~~sh
python3 -IB separate.py
~~~

## 4. Tangencies at the thresholds

Here are further consequences independent of the numerical check.
For either $k=1,2$, write $\lambda_*=\lambda_k$ and
$J_\lambda=\mathcal J_{k,\lambda}$.

* At $\lambda_*$ the profile has a nonempty **finite** set of
  zeros on $(0,\infty)$. Each has even order, and the derivative
  in $\lambda$ is strictly negative there.
* For the discrete law of any fixed polynomial of shifts of this
  type, at its own maximal exponent there is at least one vanishing
  coefficient among degrees $m\ge n+\operatorname{ord}_0 h$,
  for all sufficiently large $n$. Their number is bounded by the
  sum of those even orders, and all their scaled positions
  $m/n^{3/2}$ approach the set of profile zeros.

First $J_\lambda$ is real analytic on $t>0$. In the imaginary-axis
inverse integral of §2 of [the quotient proof](renewal.md), the tails
can be rotated to angles $\pm( \pi/2+\pi/12)$ at large radii.
Indeed the Airy series for $R-1$ and each of its fixed derivatives
have stretched exponential decay there. In this closed sector $\Re s^{2/3}$ is bounded
below by a positive constant times $|s|^{2/3}$. Thus the small
logarithm and $Q_k$ are holomorphic there for large modulus, with
the same decay, and the connecting arcs at infinity vanish for
real $t>0$. The resulting rays give locally uniform convergence for
complex $t$ near any positive real point by exponential decay of
$e^{st}$. The bounded piece near $s=0$ has an integrable majorant
as in the quotient proof. Also $J_\lambda$ is differentiable in
$\lambda$ near $\lambda_*>0$ by the original integral, with bounded
derivative on the positive $t$-axis.

Choose $\lambda_*<b<1$. The two outer degree estimates of §2 there
show that $J_\lambda\ge0$ outside one compact interval of positive
$t$, uniformly over $0\le\lambda\le b$. Otherwise choose negative
values at $t_j$ tending to zero or infinity. For each fixed pair of
parameters $\lambda,t_j$, the scaled coefficient limit (2) there
would then give negative coefficients with $m$ nearest $t_jN$,
for arbitrarily large $n$. Taking a diagonal sequence with $m\ge n$
contradicts the outer estimates. The same reasoning for the
discrete coefficients directly gives strict positivity on both
outer ranges for large $n$, enlarging the compact interval if
necessary. As in that proof absorb any initial shift into $n$.

If $J_{\lambda_*}$ were strictly positive throughout the compact
interval then a small increase of the parameter would preserve all
signs, impossible. Hence it has a zero. A derivative argument rules out zeros outside the interval.

Put $p=\lambda_*J_{\lambda_*}$, a continuous probability density.
The identity
$$
 \left.\partial_\lambda J_\lambda\right|_{\lambda=\lambda_*}
       =-\lambda_*^{-2}
             \sum_{j\ge2}\frac{p^{*j}}{j(j-1)}                    \tag{4}
$$
follows by differentiating its Laplace transform and using
$\lambda_*Q_k=-\log(1-\widehat p)$. The series converges uniformly
by $\|p^{*j}\|_\infty\le\|p\|_\infty$. Real analyticity and
nonnegativity give $p^{*2}(t)>0$ for every $t>0$ since $p$ does
not vanish identically. Hence (4) is strictly negative everywhere.
A zero outside the compact interval would imply a negative value
there for some $\lambda\le b$, impossible. The zeros are therefore
finite and have even orders by analyticity and nonnegativity.

Finally use the inverse Fourier integrals from §2 of the quotient
proof as smooth interpolants of $N[q^m]D_{n,\lambda}$. Their
majorants remain integrable after multiplication by any fixed
power of $u$, so along $\lambda=\delta_n\gamma_n\to\lambda_*$
the interpolants converge locally with every fixed derivative.
They are real on the real line by conjugate symmetry. Every
vanishing degree beyond the initial zeros must lie in the compact
range in the $t$ variable by the uniform outer positivity above.
The endpoint belongs to $(0,b)$ in the normalized parameter for
large $n$. Some coefficient there must vanish, since otherwise
the finitely many strict inequalities on that compact range
would survive a small parameter increase. By uniform convergence
all such indices tend to the zero set in scaled distance.
Near a zero of order $r$ the $r$th derivative is strictly positive
on a fixed neighborhood for all large $n$. Hence there are at most
$r$ zeros there by Rolle's theorem. Summing proves the claim.

## 5. Infinite sign changes for all integer multiples of the endpoint

The last obstruction in [the quotient argument](renewal.md)
extends to any fixed nonzero real polynomial $h(X)=\sum_{j=0}^d h_j X^j$
with $h(1)=0$. For all sufficiently large $n$ depending only on
$d$, provided $\delta_n=\sum h_j/(n+j)\ne0$, all of
$$
           1-W_n(h)^{-L/\delta_n},\qquad L=1,2,3,\ldots,
$$
have infinitely many coefficient sign changes. In fact it suffices
that there is a prime $p\le n-1$ dividing none of
$n,n+1,\ldots,n+d-1$. Such a prime exists eventually since that
interval contains just $d$ integers, each divisible by at most one
prime greater than $\sqrt{n+d}$, and the interval from
$\sqrt{n+d}$ to $n-1$ contains more than $d$ primes eventually
by repeated application of Bertrand's postulate.

Use the monic integer polynomials $T_i$ of §4 of that argument.
With $\alpha_j=-Lh_j/((n+j)\delta_n)$ we have $\sum\alpha_j=-L$
and
$$
 W_n(h)^{-L/\delta_n}
   =(1-q)^L\prod_{j=0}^d\left(\frac{T_{n+j}(q)}{(n+j-1)!}
                                         \right)^{\alpha_j}.
$$
This continues analytically along the whole positive axis.
Factor each $T_{n+j}$ into monic irreducible integer polynomials
using Gauss's lemma. Write $\nu_{f,j}$ for the multiplicity of
$f$ and $a_f=\sum_j\alpha_j\nu_{f,j}$ for its combined exponent.
None has a zero at 0 or 1. Since $T_i(0)=(i-1)!$,
$$
 \sum_f a_f v_p(f(0))=\sum_j\alpha_j v_p((n+j-1)!)
                       =-L v_p((n-1)!)<0 .
$$
Every $v_p(f(0))$ is nonnegative, so some $a_f$ is negative.
The logarithmic derivative of the product has this residue
at every root of that $f$, excluding an entire continuation.
The Taylor radius is finite, and Pringsheim's theorem as in
the quotient argument now proves the assertion.
