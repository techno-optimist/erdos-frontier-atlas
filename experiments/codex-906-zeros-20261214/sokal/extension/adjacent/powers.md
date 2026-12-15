# The sharp exponent window for the complete graph law

Use [the graph notation](../../graph_sign.md)
$$
 A_n(q)=\left(\frac{(-1)^{n-1}C_n(q-1)}{(n-1)!}\right)^{1/n},
 \qquad A_n(0)=1,\qquad N=n^{3/2}.
$$
For $\gamma>0$ write $p_{n,m}(\gamma)=[q^m](1-A_n^\gamma)$.
For all sufficiently large $n$ there is a largest exponent $\tau_n$
such that these coefficients are all nonnegative. We propose the
following results, using [the Airy extremum checks](profile.md).

* The exponents giving probability laws are exactly $0<\gamma\le\tau_n$,
  with all positive-degree coefficients strictly positive below the endpoint.
  Moreover
  $$
       \tau_n=1+\frac{\beta_0+o(1)}n,\qquad
       0.91162498<\beta_0<0.91162499.
  $$
  At $\tau_n$ exactly one coefficient or two consecutive coefficients
  vanish in positive degree. Every vanishing index is
  $(t_0+o(1))N$, where $0.49203794<t_0<0.49203795$.
* For $\tau_n<\gamma\le1+0.915/n$, the negative coefficients form one
  nonempty interval of indices, with at most one tie at each end.
  For fixed $\beta_0<\beta\le0.915$ and $\gamma=1+\beta/n$, the
  endpoints divided by $N$ converge to the two solutions of
  $B(t)=\beta$.
* More complicated sign patterns are unavoidable further up. For
  $\gamma=1+1/n$ the number of sign changes is finite for each
  sufficiently large $n$ but tends to infinity with $n$. For any
  prescribed number of changes one can also take a **fixed**
  $\beta<1$ close enough to 1, then $\gamma=1+\beta/n$ gives at least
  that many changes for all sufficiently large $n$.
* [The adjacent-order argument](neighbors.md) gives the stronger
  monotonicity $\tau_n-\tau_{n+1}\sim\beta_0/n^2$.

These concern powers of the normalized $n$th root. The exponent on
the graph polynomial itself is $\gamma/n$. All order thresholds are
ineffective.

## 1. Local coefficient profiles

Let $t=m/N$, $\gamma=1+\beta/n$, and write
$$
 S_{n,m}(\beta)=t^2(n^4/e)p_{n,m}(\gamma),\qquad
 B(t)=c t^{-2/3}+t^2\psi(t)
$$
with $c,\psi$ from [the transition law](../../transition.md).
Uniformly for $t$ in compact subintervals of $(0,\infty)$ and
bounded complex $\beta$ we have
$$
 N^j\Delta_m^j S_{n,m}(\beta)
  =\left(\frac{d}{dt}\right)^j(B(t)-\beta)+o(1),\qquad j=0,1,2,       \tag{1}
$$
where $\Delta_m$ is the forward difference. Thus by Cauchy's formula
$\partial_\beta S_{n,m}=-1+o(1)$ there. Also, if $m\to\infty$ and
$t\to0$,
$$
            p_{n,m}(\gamma)\sim e c\,m^{-8/3}.                     \tag{2}
$$

Indeed use $\eta=1/Z_1$, $A_n=\eta\exp((\log R_n^*)/n)$, with
$R_n^*=\widehat C_n/\eta^n$ from [the saddle estimate](../../saddle.md).
On $q=e^{-iu/N}$ the function
$$
              (nN/e)(\eta^\gamma-A_n^\gamma)
$$
extended by zero outside $|u|\le\pi N$ converges for $u\ne0$ to
$-iu\log R(iu)$, with all branches taken by continuity from $q=0$.
Exactly as in §1 of the transition argument, on $|u|\le1$ the
logarithm of $R_n^*$ is bounded by $C+|\log|u||$. The factor
$\eta^{\beta/n}$ has modulus at most $C |u|^{-C/n}$ there by
$\eta\sim e(1-q)$ and $N^{C/n}=O(1)$. Its modulus is bounded
elsewhere. Thus we have a majorant $C|u|^{1/2}(1+|\log|u||)$
near zero and $C|u|\exp(-c'|u|^{2/3})$ for $|u|\ge1$. The inverse
Fourier transforms and every fixed derivative converge uniformly
to $\psi$ and its corresponding derivative. At mesh points these
transforms are $(n^4/e)[q^m](\eta^\gamma-A_n^\gamma)$. This also
contributes $O(n^{-4})=o(m^{-8/3})$ in (2).

For $b_m(\gamma)=-[q^m]\eta^\gamma$ the differentiated expansion
of the first root in powers of $(1-q)^{1/3}$ gives
$$
 \Delta_m^j b_m(\gamma)=e^\gamma\left[
 -\frac{m^{-1-\gamma-j}}{\Gamma(-\gamma-j)}
 +\frac{\gamma d_1 m^{-1-\gamma-j-2/3}}{\Gamma(-\gamma-j-2/3)}
 +O(m^{-2-\Re\gamma-j})\right].
$$
Indeed multiply by $(1-q)^j$ and take degree $m+j$. Use the first
two terms of
$\eta^\gamma=e^\gamma(1-q)^\gamma(1-\gamma d_1(1-q)^{2/3}+O(1-q))$.
After multiplication by $(1-q)^j$, the
error after these terms has angular derivatives of orders
$l=0,\ldots,j+4$ bounded by $C|\theta|^{\Re\gamma+1+j-l}$
near zero, uniformly for $\gamma$ in a small closed disk about 1,
by §1 of the graph proof and the analytic power of the regular
factor. Integrate directly on $|\theta|\le1/m$, then by parts
$j+4$ times on its complement, including the boundary terms at
$|\theta|=1/m$. This gives the claimed uniform error without
requiring any matching of higher powers across the two sides.
For the two retained powers use the gamma ratio for the binomial
coefficients and uniform Stirling estimates, interpreting reciprocal
gamma at its zeros by continuity.

Now $1/\Gamma(-\gamma-j)=(-1)^j(j+1)!\beta/n+O(n^{-2})$.
Consequently $N^j(n^4/e)\Delta_m^j b_m(\gamma)$ converges to the
$j$th derivative of $c t^{-8/3}-\beta t^{-2}$ on compact intervals
as above. Multiplication by $t^2$ proves (1). When $m=o(N)$ grows,
$m^{2/3}/n\to0$, proving (2). For each bounded positive degree and
$\beta$ real bounded the signs are eventually strict by the exact
initial agreement at $\gamma=1$ and continuity, since raising the
series to $\gamma$ uses just that fixed initial segment.

## 2. Arbitrarily large degrees

Let $\beta$ be real in a fixed bounded interval with upper endpoint
less than 1. Put $p=\gamma(1-1/n)$ and $a=n(1-p)=1-\beta+\beta/n$.
For $n,t\to\infty$ we have
$$
                (n^4/e)p_{n,m}(\gamma)\sim a\,t^{-2+a/n}.         \tag{3}
$$
In particular the estimate is uniform even when $\log m$ is
arbitrarily large compared with $n$.

Set $s=iu$, $w=N(1-e^{-s/N})$ and
$G_n(s)=(nN/e)A_n(e^{-s/N})^\gamma$.
Use the uncorrected integration by parts of (K1) in [the graph
proof](../../graph_sign.md). With $J(v)=(\sin(v/2)/(v/2))^2$ it reads
$$
 (n^4/e)p_{n,m}(\gamma)=\frac1{\pi t}\int_0^{\pi N}
          L_n(u)J(tu)\,du,\qquad L_n(u)=-u^2\Re G_n'''(iu).
$$
The primes are derivatives in $s$ and $G_n=O_n(s^p)$ at zero with
differentiated bounds, as required for the endpoint terms.
In the notation there,
$$
 G_n=n(e/N)^{\gamma-1}w^p(\kappa_n M_n(s))^{\gamma/n}.
$$
On $0\le u\le1$ the regular factor
$(w/s)^p M_n(s)^{\gamma/n}$ is 1 at zero and has derivatives of
orders 1 through 3 bounded by $O(1/n)$ by compact convergence and
nonvanishing of $M$. It follows that
$$
 L_n(u)=u^{-a/n}\big(a+o(1)+O(u)\big).
$$
Indeed the main constant is
$(e/N)^{\gamma-1}\kappa_n^{\gamma/n}a p(2-p)\cos(\pi a/(2n))$.

On $1\le u\le\pi N$ we have $|L_n|\le C(1+u^{2/3})$.
On bounded intervals this follows by the same regular factor
argument. For large $u$ replace $A_n^\gamma$ by $\eta^\gamma$.
In $G_n$ the error and its first three derivatives are
$O(u e^{-c' u^{2/3}})$ by the exponential derivative bounds for
$R_n^*-1$ and $|\partial_s^j\eta^\gamma|\le C u^{1-j}/N$ there.
For the main term the third angular derivative at $\theta=u/N$
is $O(n^{-1}\theta^{-2}+\theta^{-4/3})$. Indeed near zero expand
$\eta^\gamma=e^\gamma(i\theta)^\gamma(1+O(\theta^{2/3}))$
with differentiated errors. The pure power contributes the
factor $\gamma-1=O(1/n)$, and $\theta^{\gamma-1}=O(1)$ here.
Away from zero use compactness.

Now change to $v=tu$ on $u\le1$, using
$\int_0^\infty J(v)\,dv=\pi$ and dominated convergence with
$(1+v^{-1/2})J(v)$. The remaining contribution is $O(t^{-3})$,
proving (3).

## 3. The interval of powers

The admissible exponents form a downward closed set. Indeed, if
$P=1-A_n^\gamma$ has nonnegative coefficients then for $0<r<1$
the function $1-(1-P)^r$ has strictly positive coefficients in
positive degrees. Use the positive binomial weights and $[q]P=\gamma/2$
for $n\ge2$. Normalization follows by approaching 1 on the real
line. The admissible set is closed relative to $\gamma>0$ by
coefficientwise continuity.

For any fixed $0\le\beta<\beta_0$ the signs are all strict for
large $n$, by (1)–(3) and passage to subsequences according as
$t$ tends to zero, a finite positive limit or infinity. For fixed
$\beta>\beta_0$ at least one sign fails by (1) near $t_0$. This
gives existence of $\tau_n$ and $n(\tau_n-1)\to\beta_0$.
At $\gamma=\tau_n$ some coefficient must vanish. In fact
$\tau_n<n/(n-1)$ for large $n$. For such a fixed order, uniformly
on a sufficiently small real neighborhood of $\tau_n$,
$$
 p_{n,m}(\gamma)\sim
 -\frac{c_n^\gamma m^{-p-1}}{\Gamma(-p)}>0,\qquad
 c_n=\left(\frac{n^{n-2}}{(n-1)!}\right)^{1/n}.
$$
This follows by the same binomial estimate at the only singularity
on the circle, now with an analytic regular factor by zero exclusion
for $T_n$. Strict positivity in all remaining finitely many degrees
would allow an increase in the exponent.

By (1)–(3) every vanishing degree at this endpoint satisfies
$m/N\to t_0$. In fact for all $0\le\beta\le0.915$ signs are strict
outside $[0.45,0.55]$ in the $t$ variable for all sufficiently
large $n$. On that interval $S_{n,m}$ has strictly positive second
differences by (1). The assertions on ties and the single negative
interval follow by strict discrete convexity. For fixed $\beta$ in
$(\beta_0,0.915]$, uniform convergence and the two simple zeros of
$B-\beta$ give the limits of the endpoints.

## 4. Infinitely many oscillations of $B-1$

Although $B(t)\to1$, it takes values on both sides of 1 at arbitrarily
large arguments. To prove this we use the entire continuation of the
tree-area transform $M$ and the identity
$$
 \int_0^\infty e^{-st}(B(t)-1)\,dt=-(s\log M(s))'',\qquad s>0.
                                                                  \tag{4}
$$
In fact $\psi$ transforms to $-s\log R(s)$. Differentiate twice,
substitute the formula for $R$ and use $c\Gamma(1/3)=10d_1/9$.
All integrals converge by the estimates of [the transition
proof](../../transition.md).

Here is a proof of the continuation and the required zero. Take a
weak subsequential limit $Y$ of the nonnegative tree variables $Y_n$,
using the uniform moments in §2 of the graph proof. Its Laplace
transform is $M$. All fixed moments converge along that subsequence
by the higher moment bounds. In fact, for $r\ge3$, with $v=2r-2$
and $l=3r-3$, the same kernel count gives
$$
 \mathbb E Y^r
 \le r!\frac{(2l-1)!!}{v!(3!)^v(l-1)!}
                   \int_0^\infty z^l e^{-z^2/2}\,dz
 \le (C\sqrt r)^r .
$$
Only the cubic kernels on $v$ vertices with $l$ edges can survive
the normalization for fixed $r$. Numbering the vertices and three
half-edges per vertex, allowing all pairings and dividing by
$v!(3!)^v$ gives the displayed prefactor, including $r!$ from the
factorial moment. The coefficient of $T^j$ in $T^v/(1-T)^l$ has
leading term $j^{l-1}/(l-1)!$, giving the integral by Lagrange
inversion as there. For the last bound use Stirling on
$(2l-1)!!=(2l)!/(2^l l!)$ and
$2^{(l-1)/2}\Gamma((l+1)/2)$ for the integral.

Thus $\mathbb E e^{\delta Y^2}<\infty$ for sufficiently small
$\delta>0$ by the even moments. This extends $M$ to an entire
function of order at most two, strictly positive on the real line.
It has a nonreal zero. Otherwise by Hadamard factorization it
would be the exponential of a polynomial of degree at most two,
contrary to $\log M(s)\sim -d_1s^{2/3}$ as $s\to+\infty$.
The right side of (4) is meromorphic, regular on the real axis,
and has a double pole at each such zero.

If $B-1$ had one weak sign eventually, subtract an initial compact
portion and change sign if necessary. The Laplace transform of the
remaining nonnegative function would still continue meromorphically,
be regular at every real point, and have a pole. This is impossible.
A finite real abscissa of convergence must be singular. Otherwise
expand at a real point sufficiently close on its right, with radius
reaching to its left. The Taylor coefficients in the leftward
direction are the exponentially weighted moments divided by
factorials, so monotone convergence gives convergence of the integral
also to the left of the abscissa. If the abscissa is $-\infty$, the
integral is entire and cannot have a pole. This proves the
oscillation.

Select any finite alternating list of points where $B-1$ is
strictly positive and strictly negative in turn. These signs
persist for $B-\beta$ at those points for $\beta<1$ sufficiently
close to 1. By (1) they hold also at nearby mesh points for all
large $n$, including the choice $\beta=1$. For each fixed such $n$
and $\beta\le1$ near 1, $p=(1+\beta/n)(1-1/n)<1$, so the fixed-order
estimate of §3 still gives eventual positivity. Hence the number of
changes is finite for every such order.
