# Laws from quotients, with exponential scales in the degree

For a fixed nonzero real polynomial $h(X)=\sum h_j X^j$ write
$$
 W_n(h)=\prod A_{n+j}^{h_j},\qquad G_n(h)=\log W_n(h)
$$
as in [the product theorem](convex.md). Consider the complementary
series $1-W_n(h)^{-1}$.

**Proposed classification.** For every sufficiently large $n$,
depending on $h$, this is a probability generating function if
and only if one of the following holds.

* $-1\le h(1)<0$.
* $h>0$ on $(0,1)$ and $h$ vanishes to order $k=1$ or 2 at $1$.

The first case follows directly from §1 of the
[mean theorem](mixtures.md) by dividing $h$ by $h(1)$ and using
exponent $-h(1)$. The same threshold tends to 1, excluding
$h(1)<-1$. If $h(1)>0$ the first coefficient is negative.

In the second case define
$$
 \delta_n=\sum_j\frac{h_j}{n+j}
          =\int_0^1 x^{n-1}h(x)\,dx
          \sim k!g(1)n^{-k-1},\qquad h=(1-X)^k g.
$$
The equivalent follows by expanding $g$ at 1 and integrating the
powers by the beta integral. We claim the following.

1. Every degree from $n+\operatorname{ord}_0 h$ onwards has strictly
   positive probability, and all earlier probabilities vanish.
   If $J_n$ has this law then
   $$
                \delta_n\log(J_n/n^{3/2})\ \Rightarrow\
                                    \operatorname{Exp}(1).
   $$
   Examples are $1-A_{n+1}/A_n$ and $1-A_{n+1}^2/(A_n A_{n+2})$,
   with scales $\delta_n^{-1}=n(n+1)$ and $n(n+1)(n+2)/2$.
2. The largest power $\gamma_n$ for which $1-W_n(h)^{-\gamma_n}$
   gives a probability law satisfies
   $$
                    \delta_n \gamma_n\ \longrightarrow\
                    \lambda_k,\qquad 0<\lambda_k<1 .
   $$
   The constant depends only on the order $k$. It is characterized
   by an inverse transform below. The [separation argument](separate.md) bounds the two constants on opposite sides of 0.4.

For the first example, write $Z_n=1-A_{n+1}/A_n$. Then
$A_n/(1-q)$ is the product of $A_{n+1}/(1-q)$ and the renewal
series $\sum_{r\ge0}Z_n^r$. This gives an exact convolution relation
for consecutive upper tails in the graph laws.

## 1. Necessity at zero total weight

Suppose $h(1)=0$. If $1-e^{-G_n(h)}$ is nonnegative coefficientwise
then $G_n(h)$ is too, by the expansion of $-\log(1-P)$.
The product classification proves necessity.
For sufficiency and the remaining claims fix $h$ in the second case,
write $G_n=G_n(h)$ and absorb any initial power of $X$ by increasing
$n$. This leaves $g$ positive on all of $[0,1]$.
Retain the notation $N=n^{3/2}$, $t=m/N$, $q=e^{-s/N}$, $s=iu$,
$w=N(1-q)$.

For $0\le\lambda\le1$ study the normalized series
$$
 D_{n,\lambda}=\frac{1-\exp(-\lambda G_n/\delta_n)}{\lambda},
 \qquad D_{n,0}=G_n/\delta_n.
$$
At each large $n$, positive $\lambda$ is admissible when this
has nonnegative Taylor coefficients. Normalization of the law
$\lambda D_{n,\lambda}$ follows by real approach to 1, since the
power of $1-q$ in $W_n^{-\lambda/\delta_n}$ is $\lambda$.
Values $\lambda>1$ are impossible, as a probability generating
function on positive integers has derivative at $1-$ at least one.
The set of admissible parameters together with zero is closed by
coefficientwise continuity. It is downward closed by the positive
binomial expansion of $1-(1-P)^a$ for $0<a<1$.

## 2. Three degree ranges

We use §§2–4 of the product proof. For bounded $u$,
$$
      G_n/\delta_n=-\log w+C_n(u),
 \qquad C_n(u)=\delta_n^{-1}\sum_j\frac{h_j}{n+j}\log B_{n+j},
                                                                  \tag{1}
$$
where $C_n$ is bounded with all fixed derivatives.
Indeed apply (2) there to the polynomial of shifts as in §4,
using cancellation of $H_0$ and
$\sum h_j/(n+j)=\delta_n$. For large $|u|\le\pi N$, $G_n/\delta_n$
decays exponentially in $|u|^{2/3}$ with fixed derivatives.
At every fixed $u\ne0$ this normalized logarithm tends to $Q_k(iu)$
there. Thus for all $0\le\lambda\le1$ we have, uniformly on compact
positive intervals in $t$,
$$
 N[q^m]D_{n,\lambda}=\mathcal J_{k,\lambda}(t)+o(1),\qquad
 \mathcal J_{k,\lambda}=\mathcal I
                  \left(\frac{1-e^{-\lambda Q_k(s)}}{\lambda}\right),
 \quad \mathcal J_{k,0}=K_k.                                      \tag{2}
$$
Here $\mathcal I$ denotes inverse Laplace transformation. Indeed
the imaginary-axis integrands have bounds $C(1+|\log|u||)$ near
zero and exponential decay at infinity, uniformly also as
$\lambda\to0$, using (1) and integration in $\lambda$.
Boundary extraction is valid by the branch at $q=1$.
Continuity in $(t,\lambda)$ and (2) follow by dominated convergence.
The product proof's formula for $Q_k$ gives the same integrable
bounds on vertical lines $\Re s\ge0$ of bounded abscissa, using
$Q_k=-\log s+O(1)$ near zero and the Airy sums at infinity. Thus
the inverse integral can be shifted onto any such line.
The inverse vanishes on $t\le0$ by the same convergence at
nonpositive mesh points, is bounded, and transforms back by Fourier
inversion on any line of positive abscissa.

For $m\ge n$, $t\to0$ the coefficients are strictly positive for all
$0\le\lambda\le1$ and all sufficiently large $n$ along these sequences.
At bounded $m-n$ the coefficient equals that of $G_n/\delta_n$.
Otherwise pass to $m-n\to\infty$ and use the saddle estimate
(6) of the product proof divided by $\delta_n$. The same relative
equivalent holds uniformly in $\lambda$, since $G_n/\delta_n$
is uniformly small on the contributing arcs. Indeed there
$$
        |G_n/\delta_n|\ll (n|1-F|)^k |F|^n=o(1).
$$
Away from radius one the exponential beats every polynomial,
and as $r\to1$ on the small arc this is
$O((n\rho)^k e^{-c n\rho})$ with $n\rho\to\infty$.
The discarded arc in the latter regime still has exponentially
small absolute errors before the common Cauchy factor.
The absolute integrals on the contributing arcs have the leading
size of the saddle equivalent by the proof cited, justifying
the relative replacement.

For $t\to\infty$, uniformly for $0\le\lambda\le\lambda'<1$, we have
$$
 [q^m]D_{n,\lambda}
   =\frac{e^{-\lambda C_n(0)}t^{-\lambda}}{m\Gamma(1-\lambda)}
                (1+O(1/m))
         +O_{\lambda'}\left(\frac{1+\log t}{mt}\right).           \tag{3}
$$
Indeed subtract
$(1-e^{-\lambda C_n(0)}w^\lambda)/\lambda$, interpreted by its
limit at zero. The binomial formula gives the main term by the
uniform gamma ratio. The remainder on $0<|u|\le1$ is
$$
              w^\lambda\frac{e^{-\lambda C_n(0)}
                                -e^{-\lambda C_n(u)}}{\lambda}.
$$
Its derivatives of orders $d=0,1,2$ are $O(|u|^{1-d})$ by (1)
and $\Re \lambda\ge0$. On $1\le|u|\le\pi N$ the second derivative
of the remainder has bounded integral norm. The unsubtracted term
has this property by exponential decay outside a compact interval.
For the subtracted term the second derivative costs
$O(|u|^{\lambda'-2}+N^{-1}|u|^{\lambda'-1})$, using
$|w|\asymp |u|$, $|w'|=1$, $|w''|=1/N$.
Integrate once by parts, bound the first derivative directly on
$|u|\le1/t$ and integrate by parts again on its complement.
This bounds the integral by $O((1+\log t)/t^2)$ before division
by $2\pi N$, proving (3). The two outer endpoints match by
periodicity at integer degree.

These estimates imply strict positivity for every positive degree
$m\ge n$ simultaneously for all sufficiently small $\lambda\ge0$
and all sufficiently large $n$. Otherwise some failures have
$\lambda\to0$, $n\to\infty$. The three limits of $t$ contradict
the estimates, using $K_k>0$ in (2). In particular take
$\lambda=\delta_n$ to get the required probability law.
At any fixed $x>0$ sum (3) times $\delta_n$ over
$m>N e^{x/\delta_n}$. The error is uniformly relatively negligible
and the main sum tends to $e^{-x}$ by comparison with the integral
of $\delta_n (m/N)^{-\delta_n}/m$, since $C_n(0)$ is bounded.
This proves the asserted convergence in distribution.

## 3. The universal threshold

Define
$$
 \lambda_k=\max\{\lambda\in[0,1]:
                \mathcal J_{k,\lambda}(t)\ge0\ \text{for all }t>0\}.
$$
The set is closed by continuity and contains a positive interval
by §2 and convergence at the mesh points.

First, $\lambda=1$ does not belong. To see this, write
$$
 \log R(s)=\log M(s)-\log(\sqrt{2\pi}\,s)+d_1 s^{2/3}.
$$
In $Q_k$ the last term disappears for every $k\ge1$, by the
formula with derivatives in $x$ in §2 of the product proof
since $(s x^{3/2})^{2/3}=s^{2/3}x$. The middle term contributes
$-\log s$ plus a constant. Each positive-order derivative from
the first term is meromorphic in $s$. In particular
$$
 e^{-Q_k(s)}=\frac{c s}{M(s)} e^{P(s)}
$$
for a nonzero constant $c$ and $P$ meromorphic, regular on the real
line. At any nonreal zero $s_*$ of $M$, $P$ has a pole of order
$k$, since its highest derivative term is a nonzero constant times
$s^k(\log M)^{(k)}$. Such a zero exists by §4 of
[the power argument](powers.md). Hence $1-e^{-Q_k}$ continues
analytically along the whole real line but has an essential
singularity at $s_*$. The same nonnegative Laplace transform
argument as there excludes a nonnegative inverse. A finite
abscissa of convergence would have to be singular, and an entire
transform is impossible by uniqueness of continuation off the
discrete zeros.

Next $\mathcal J_{k,\lambda}(t)>0$ for $t>0$ and
$0\le\lambda<\lambda_k$. For $\lambda=0$ this is (5) of the
product proof and the first profile test for $K_1$.
Put $P(t)=\lambda_k\mathcal J_{k,\lambda_k}(t)\ge0$.
This is a probability density by taking $s\downarrow0$ in
its transform $\widehat P=1-e^{-\lambda_k Q_k}$.
The convolution identity
$$
            \lambda_k K_k(t)=\sum_{j\ge1}P^{*j}(t)/j
$$
follows by the logarithm series since $0<\widehat P(s)<1$ for
$s>0$. The series converges locally uniformly by the bound
$\|P\|_\infty^j t^{j-1}/(j-1)!$, so equality holds pointwise
by uniqueness of Laplace transforms. Consequently at every
$t>0$ at least one convolution power is strictly positive.
For $0<\lambda<\lambda_k$ the same argument with the series
$1-(1-\widehat P)^{\lambda/\lambda_k}$ instead expresses
$\lambda\mathcal J_{k,\lambda}$ as a sum of all these powers
with strictly positive coefficients. This proves the assertion.

For any fixed $\lambda<\lambda_k$ the three ranges of §2 now
give positivity for all sufficiently large $n$. For every fixed
$\lambda_k<\lambda\le1$, (2) gives a negative coefficient near
some positive profile argument. By downward closure and closedness
for each $n$, these results prove
$\delta_n\gamma_n\to\lambda_k$.

## 4. Other scales and a direct obstruction at the branch endpoint

The same argument also gives the limiting laws throughout the
admissible range. Let $0<\lambda(n)\le\delta_n\gamma_n$ and let
$J_n$ now have generating function $\lambda(n)D_{n,\lambda(n)}$.

* If $\lambda(n)\to0$ then
  $\lambda(n)\log(J_n/N)\Rightarrow\operatorname{Exp}(1)$.
  The sum of (3) above used only convergence of the parameter to zero.
* If $\lambda(n)\to\lambda>0$, then $J_n/N$ tends in law to
  the density $\lambda\mathcal J_{k,\lambda}$. Indeed (2) gives
  convergence on compact positive intervals, and the limiting
  measure has mass one by its transform at $0+$. Moments of orders
  $0<\alpha<\lambda$ also converge by the uniform bound (3),
  taking any fixed $\lambda'$ strictly between $\lambda_k$ and 1.

At the branch endpoint $\lambda=1$ there is a stronger obstruction.
Already the continuous density candidate $\mathcal J_{k,1}$
changes sign at arbitrarily large arguments, since subtracting the
transform over a compact initial interval leaves the essential
singularity in §3. Eventual one-sidedness would contradict the
same nonnegative Laplace transform argument.

For $h=1-X$ the coefficients of
$$
              1-(A_{n+1}/A_n)^{n(n+1)}
$$
change sign infinitely often **for each $n\ge3$**. This fact
admits a short independent proof. Write
$T_j(q)=C_j(q-1)/(q-1)^{j-1}$ with $C_j$ the connected graph
polynomial. Each $T_j$ is monic integral, has $T_j(0)=(j-1)!$
and is positive on the nonnegative real axis by the tree identity
in [the graph proof](../../graph_sign.md). Now
$$
      (A_{n+1}/A_n)^{n(n+1)}
       =(1-q)\frac{(n-1)!}{n^n}\frac{T_{n+1}^n}{T_n^{n+1}}.
$$
This cannot be a polynomial. Since $T_n(1)>0$, polynomiality
would make $T_{n+1}^n/T_n^{n+1}$ a polynomial with integer
coefficients by division by a monic integer polynomial. But
its constant term $n^n/(n-1)!$ is nonintegral, using any prime
dividing $n-1$. Thus the rational function has finite radius of
convergence and no singularity on the positive axis. Eventual
one-sidedness of its coefficients would contradict Pringsheim's
theorem after removing an initial polynomial and choosing the sign.

For any $h$ of the second case with $k=2$, the coefficients of
$1-W_n^{-1/\delta_n}$ also change sign infinitely often at each
$n\ge2$. Indeed $\delta_n>0$ by its integral, and the branches
continue along the whole nonnegative axis since the combined
factor at 1 is $(1-q)$ and the $T_j$ are positive there. An entire
continuation of $W_n^{-1/\delta_n}$ would be polynomial. Its
logarithmic derivative is a sum of simple fractions by the finite
product formula, and an entire continuation would force every
residue to be a nonnegative integer. But along the positive axis
at infinity the growth power in this product is
$$
 -\sum_j\frac{h_j(n+j-1)}{2\delta_n}=0
$$
by $h(1)=h'(1)=0$, since the connected graph polynomial on $n+j$
vertices has degree $\binom{n+j}{2}$. A polynomial bounded along
that axis must be constant, whereas the values at 0 and 1 differ.
Hence the radius is finite and the same Pringsheim argument applies.
