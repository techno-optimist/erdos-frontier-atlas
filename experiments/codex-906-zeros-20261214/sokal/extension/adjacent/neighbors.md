# Consecutive complete graphs

Write $A_n=\widehat C_n^{1/n}$, $p_{n,m}=[q^m](1-A_n)$ as in
[the graph proof](../../graph_sign.md), $N=n^{3/2}$ and $t=m/N$.
All assertions below concern sufficiently large $n$. The proof
uses the estimates cited there, [the saddle argument](../../saddle.md)
and [two further profile checks](profile.md). The order threshold is
ineffective.

**Proposed results.** With branches normalized at zero, the function
$$
 P_n(q)=n(n+1)\log\frac{A_n(q)}{A_{n+1}(q)}
$$
has zero coefficients through degree $n-1$, then strictly positive
coefficients in **every** degree. Thus for $0<a<1$ the ratio
$A_n(aq)/A_{n+1}(aq)$, divided by its value at 1 in the variable
$q$, generates a compound Poisson law. The same holds for every
positive real power.

Moreover $p_{n,m}-p_{n+1,m}$ vanishes for $m<n$, is strictly negative
from $n$ until a single change of sign, and is then strictly positive,
allowing at most one tie at the change. The change has location
$(t_1+o(1))N$ with $0.438563<t_1<0.438564$. Thus the graph laws
strictly decrease in stochastic order at every cut $m\ge n$
(using upper tails $>m$). Their consecutive total variation distance
is asymptotic to $e K(t_1)n^{-7/2}$, where
$$
 K(t)=\tfrac52 H(t)-\tfrac32t\psi(t),\qquad
 \chi(t)=-K'(t)=4\psi(t)+\tfrac32 t\psi'(t).
$$
Here $H,\psi$ are from [the transition law](../../transition.md).
For instance the result gives a monotone coupling of all graph laws
from some order onward, converging almost surely to the law of the
first reciprocal zero. Use the quantiles of a common uniform
variable and the exact agreement in each fixed degree.

Finally the maximal admissible powers of [the power theorem](powers.md)
satisfy $\tau_n-\tau_{n+1}\sim\beta_0/n^2$. For any common
admissible power $\gamma>0$, the laws with generating functions
$1-A_n^\gamma$ and $1-A_{n+1}^\gamma$ are still stochastically ordered.
Indeed the generating functions of their tails are $A_j^\gamma/(1-q)$.
The first is the second multiplied by $\exp(\gamma P_n/(n(n+1)))$,
whose coefficients from degree $n$ onward are strictly positive.

## 1. Differences in order and the angular variable

Put $q=e^{-s/N}$, $s=iu$ on the circle, $w=N(1-q)$ and
$H_0=\log(e(1-q)/\eta(q))$, where $\eta=1/Z_1$ and $H_0\to0$
at 1. For $n\le k\le2n$ use the **same** $q,N$ and put
$$
 \begin{aligned}
 R_k^*&=\widehat C_k(q)/\eta(q)^k
       =1+\sum_{j\ge2}r_j^k,\qquad r_j=z_1(q)/z_j(q),\\
 B_k&=w e^{-kH_0}R_k^*
       =\kappa_{n,k} M_k(s(k/n)^{3/2}),\qquad
 \kappa_{n,k}=\frac{N k^{k-2}e^{-k}}{(k-1)!}.
 \end{aligned}                                                    \tag{1}
$$
This is (3) in the graph argument. Zeros have their usual
multiplicities. Only the power sums are differentiated below.

We record a useful interpolation fact. On any fixed bounded
$u$-interval, all fixed orders of derivatives of
$n(B_{n+1}-B_n)$ are bounded uniformly. On
$U\le|u|\le\pi N$, for $U$ sufficiently large, all fixed orders
of derivatives of $n(R_{n+1}^*-R_n^*)$ are bounded by
$C_j e^{-c_j |u|^{2/3}}$ with $c_j>0$. We prove this next.
In estimates of derivatives, $s$ and $u$ derivatives differ only
by factors of modulus one.

### Value bounds

Use $\epsilon=s/N$, $\rho=|\epsilon|^{2/3}$, and the scaled zero
$u_j=-e^{1+\epsilon/2}\epsilon z_j$. For small nonzero $\epsilon$
the [local count and localization](../../reliability.md), §2, give
$$
 \#\{j:|u_j|\le1+x\}\le C(1+x/\rho)^{3/2},\quad
 |1-u_j|\le C(x+\rho)\ \text{if } |u_j|\le1+x
 \qquad(0\le x\le\delta).                                      \tag{2}
$$
The first modulus is $1+\Theta(\rho)$ by the Airy expansion,
uniformly also for $\Re\epsilon\ge0$. For $j\ge2$,
$-\log|r_j|\ge c\rho$. Also
$$
                    |1-r_j|\le C(-\log |r_j|).                  \tag{3}
$$
Indeed, for $x=|u_j|-1\le\delta$ use (2) and
$x\ll\rho-\log |r_j|$, and outside this region the log gap is bounded
below by a constant. The same bound holds away from 1 on the unit
circle by compactness.

For $|u|\ge U$, the graph proof gives
$\sum_{j\ge2}|r_j|^{n/2}\le C e^{-c |u|^{2/3}}$ by the Airy strips
and the outer bound, equally valid for half powers. By (3),
$n^a|1-r_j|^a|r_j|^{n/2}\le C_a$. Thus, writing $\Delta$ for a
forward order difference at fixed $q$,
$$
 n^a|\Delta^a(R_k^*-1)|\le C_a e^{-c |u|^{2/3}},\qquad a=0,1,2,    \tag{4}
$$
for $n\le k\le 2n-a$.

For $0<|u|\le U$ use the sum for $B_k$ with ratios
$\widetilde r_j=e^{-H_0}r_j$, including $r_1=1$. Since
$H_0=O(\rho)$ and $n\rho=|u|^{2/3}$ is bounded, for
$h/n\le x=|u_j|-1<(h+1)/n$ in the local range we have
$$
 |\widetilde r_j|^k\le C_U e^{-c h},\qquad
 n|1-\widetilde r_j|\le C_U(1+h).
$$
The number in the strip is at most
$C_U(1+h)^{3/2}/|u|$ by (2), and $|w|\le |u|$.
Outside a fixed local range, the global Jensen count controls the
sum by $O_U(n^a |w|\,|\epsilon|^{-1}e^{-cn})=O_U(1)$ even with
the extra difference factor. Hence
$$
                  n^a|\Delta^a B_k|\le C_U,\qquad a=0,1,2.       \tag{5}
$$
The bounds extend to zero by continuity.

### Mixed derivative bounds

Let $f_k=B_k$ in the bounded range and $f_k=R_k^*-1$ in the outer
one. Write $X=0$ in the first and $X=|u|^{2/3}$ in the second.
All pure derivatives of fixed order $l$ satisfy
$$
                 |\partial_u^l f_k|\le C_l e^{C_* X}
$$
for a common $C_*$ by (1), the tree moment bounds and §4 of the graph
proof. For integer $h$ with $2h\le n$, set
$D_h=n(f_{n+h}-f_n)/h$. Summing $h^2$ consecutive second differences
with their triangle multiplicities gives
$$
 |D_h-D_{2h}|\le C(h/n)e^{-c X},\qquad
 |\partial_u^l(D_h-D_{2h})|\le C_l(n/h)e^{C_* X}.
$$
The first identity used here is
$f_{n+2h}-2f_{n+h}+f_n=\sum_{i,j=0}^{h-1}\Delta^2 f_{n+i+j}$.
Interpolate as in §4 of the graph proof on a one-sided interval of
length
$$
             d=(h/n)^{2/l}\exp(-(C_*+c)X/l).
$$
On this interval the variation of $X$ is bounded. For fixed derivative
order $j$ take $l$ so large that $1-2j/l>0$ and
$c_j=c-(C_*+c)j/l>0$. The bound becomes
$C_j(h/n)^{1-2j/l}e^{-c_j X}$. Sum it for dyadic $h$ from one up
to the last step with $2h\le n$. At the final step of size
comparable with $n$ the required bound on $D_{2h}$ follows directly
from the value and pure derivative bounds by the same interpolation.
This proves the asserted mixed estimates. All intervals can be
taken inside the respective ranges, enlarging the fixed bounded
range first when necessary.

## 2. Logarithm, quotient and transition

With the branches in [the transition proof](../../transition.md),
$$
 P_n=(n+1)\log R_n^*-n\log R_{n+1}^*.
$$
For fixed $s=iu\ne0$,
$$
       P_n(e^{-s/N})\to Q(s)=\log R(s)-\tfrac32s(\log R(s))'.     \tag{6}
$$
In fact $r_j^n\to e^{-g_j s^{2/3}}$ and
$n(1-r_j)\to g_j s^{2/3}$ for each fixed $j$ by the Airy expansion.
Thus $n(R_n^*-R_{n+1}^*)\to-\tfrac32sR'(s)$.
The tail in this passage to the limit is uniformly small by (3)
and the summable strips in §3 of the graph proof. This argument is
uniform on compact $u$-intervals away from zero. Both logarithms
converge there to the same branch by continuation from the outer
arc, where they are small. This proves (6).

For $U\le|u|\le\pi N$ all fixed derivatives of $P_n$, including
its value, are $O_j(e^{-c_j|u|^{2/3}})$ by §1 and $R_k^*\to1$
uniformly as $U\to\infty$ there. For bounded $u$ cancellation of
$H_0$ in (1) gives
$$
 P_n=-\log w+\log B_n+n(\log B_n-\log B_{n+1}).
                                                                  \tag{7}
$$
The logs of $B_k$ start real at $u=0$, and are bounded with
derivatives by smooth compact convergence to the nonvanishing
$\kappa M(s)$ for $k=n,n+1$, $\kappa=1/\sqrt{2\pi}$.
The last difference times $n$ is bounded with each fixed number
of derivatives by §1 and the product rule. Formula (7) has the
correct branch by continuation from real $q<1$ near 1, where
all factors are positive. In particular $P_n$ has the integrable
majorant $C_U+|\log |u||$ on the inner arc.

Write $T_{n,m}=\sum_{j>m}(p_{n,j}-p_{n+1,j})$. We obtain uniformly
on compact subintervals of $0<t=m/N<\infty$,
$$
 \begin{aligned}
 N[q^m]P_n &\longrightarrow K(t),\\
 \frac{n(n+1)N}{e}T_{n,m}&\longrightarrow K(t),\\
 \frac{n(n+1)N^2}{e}
 \big(p_{n,m}(\gamma)-p_{n+1,m}(\gamma)\big)&\longrightarrow\chi(t)
                  \qquad(\gamma=1+O(1/n)).
 \end{aligned}                                                     \tag{8}
$$
Here and below the last line uses the same real exponent for the
two orders. More precisely all three hold with convergence of smooth
interpolants and all fixed $t$ derivatives.

For details the inverse Laplace transform of $Q$ is
$K=\tfrac52H+\tfrac32tH'$ by parts, since $H$ transforms to
$\log R$ and $H'=-\psi$. The inversion integral may be taken on the
imaginary axis. On the open right half-plane the transform decays
exponentially in $|s|^{2/3}$ at infinity by the Airy sum, and
$Q=O(1+|\log|s||)$ at zero by the formula using $M$, whose first
derivative is bounded there. Hence invert first on $\Re s=a>0$
and let $a\downarrow0$. The inverse of $-sQ$ is $\chi=-K'$.
Use the inverse Fourier integrals, with frequency $u$ cut at
$\pi N$, of the following three functions respectively:
$$
 P_n,\qquad
 \frac{n(n+1)}e\,\frac{A_n-A_{n+1}}{1-q},\qquad
 \frac{n(n+1)N}e\,(A_{n+1}^\gamma-A_n^\gamma).
$$
Their pointwise limits are $Q,Q,-sQ$ by (6), (1) and
$$
 A_n^\gamma-A_{n+1}^\gamma
 = A_{n+1}^\gamma
       \left(\exp\frac{\gamma P_n}{n(n+1)}-1\right).
                                                                  \tag{9}
$$
For $|u|\le1$ all three are bounded by
$C|u|^{-1/2}(1+|\log |u||)$, using (7) and
$A_k=(e/N) w^{1-1/k}B_k^{1/k}$. On compact intervals away from
zero they are bounded. For large $|u|$ use $|A_{n+1}|\asymp |u|/N$
and exponential decay of $P_n$. Every fixed polynomial weight is
admissible in dominated convergence. Fourier coefficient extraction
is valid by ordinary boundary continuity except for integrable
power or log singularities at 1, where radial convergence holds
in $L^1$ for each fixed order. These facts prove (8).

## 3. Above the transition

For $m/N\to\infty$,
$$
                  [q^m]P_n=\frac1m+O(N/m^2)>0.                \tag{10}
$$
Indeed $P_n+\log(1-q)$ is smooth across zero angle by (7), with
bounded second $u$ derivative in the inner range. In the outer
range its second derivative is $O(u^{-2})$ by the exponential
bounds and the explicit logarithm. Its second angular derivative
has integral norm $O(N)$, proving (10) by parts and periodicity.

We next prove strict positivity of $p_{n,m}-p_{n+1,m}$ when
$m/N\to\infty$. For
$$
 G_n(s)=\frac{n(n+1)N}e(A_n-A_{n+1}),\qquad
 L_n(u)=-u^2\Re G_n'''(iu),
$$
the uncorrected integration by parts as in [the power proof](powers.md)
gives
$$
 \frac{n(n+1)N^2}e(p_{n,m}-p_{n+1,m})
  =\frac1{\pi t}\int_0^{\pi N} L_n(u)
                 \left(\frac{\sin(tu/2)}{tu/2}\right)^2du.
                                                                  \tag{11}
$$
On $u\ge\delta>0$ the integral of $|G_n'''(iu)|$ is uniformly
bounded. Use (9), compact derivative bounds and exponential decay
for $P_n$ with derivatives. The derivatives up to third order
of $NA_{n+1}$ on the outer range are $O(1+u)$ from
$A_{n+1}=\eta\exp((\log R_{n+1}^*)/(n+1))$ and the derivative
estimates of the graph proof. This handles the whole range away
from zero.

We claim $L_n(u)\ge1/2$ on $0<u\le\delta$ for some fixed small
$\delta>0$. For $k=n,n+1$ put $p_k=1-1/k$,
$c_k=\kappa_{n,k}^{1/k}$ and
$$
       (N/e)A_k=c_k s^{p_k} U_k(s),\qquad
       U_k=(w/s)^{p_k}(B_k/\kappa_{n,k})^{1/k}.
$$
On $|u|\le1$, $c_k\to1$, $U_k(0)=1$, and
$$
 |c_n-c_{n+1}|+\|U_n-U_{n+1}\|_{C^3}=O(n^{-2}),\qquad
 \|U_k-1\|_{C^3}=O(1/n).
$$
Indeed $\kappa_{n,k}=B_k(0)$, so the first difference of the logs
of $B_k$ and that of their values at zero are $O(1/n)$ by §1.
Use the factors $1/k$ and $p_k$ in the logarithms, and
$\|\log(w/s)\|_{C^3}=O(1/N)$.

The contribution of the leading powers to $L_n$ equals
$$
 u^{-1/n}\Big((n+1)b_n-n b_{n+1}u^{1/(n(n+1))}\Big),\qquad
 b_k=c_k(1-k^{-2})\cos(\pi/(2k)).
$$
The bracket is at least $1-o(1)$ since
$b_n-b_{n+1}=O(n^{-2})$. The remaining contribution divided by
$u^{-1/n}$ is $O(u(1+|\log u|))$. To see this, put
$V_k=c_k(U_k-1)$ and split the difference into
$s^{p_n}(V_n-V_{n+1})+(s^{p_n}-s^{p_{n+1}})V_{n+1}$.
Use the $C^3$ bounds and the extra factor $u$ for undifferentiated
$V_k$ or its difference as these vanish at zero. For $j\le3$
the $j$th derivative of the difference of powers is bounded by
$C n^{-2}u^{p_n-j}(1+|\log u|)$ by integration in the exponent.
This proves the claim. In (11) the integral before multiplication
by $1/(\pi t)$ therefore gains at least $c/t$ on $0<u<1/t$
and loses at most $O_\delta(t^{-2})$ outside the positive region.

## 4. Below the transition

Let $n\le m=o(N)$ and first suppose $m-n\to\infty$.
Use $F=z_1/z_2$, radius $r$ chosen by $rF'(r)/F(r)=m/n$, and
tilted variance $V(r)$ as in [the saddle proof](../../saddle.md).
Write
$$
       W=\frac{F(r)^n r^{-m}}{\sqrt{2\pi n V(r)}} .
$$
Then
$$
 [q^m]P_n\sim n(1-F(r))W,\qquad
 p_{n+1,m}-p_{n,m}\sim\frac{\eta(r)}{n+1}(1-F(r))W.                 \tag{12}
$$

Here are the changes needed to justify that saddle calculation.
On the Cauchy circles $\log R_n^*$ and $\log R_{n+1}^*$ are small
uniformly by the same estimates. Use
$$
 R_n^*-R_{n+1}^*=(1-F)F^n+\sum_{j\ge3}(1-r_j)r_j^n.
$$
When $r$ stays away from 1, the latter sum is $o(|F|^n)$ uniformly
by the squared-sum and gap estimates of the saddle proof, including
the case $r\to0$. The factor $1-F$ is bounded away from zero by the
ratio signs. When $r\to1$ write $h=-\log r$, $\epsilon=h-i\theta$
for $q=r e^{i\theta}$. Then $nh^{2/3}\to\infty$. On a fixed small
arc put $\rho=|\epsilon|^{2/3}$. We have $|1-F|\asymp\rho$.
For $v_j=z_2/z_j$, $j\ge3$, the Airy gap gives
$-\log|v_j|\ge c\rho$ and (2) gives $|1-r_j|\ll-\log|v_j|$ as
in (3). In particular
$$
 \sum_{j\ge3}|1-r_j|\,|v_j|^n
 \le (C/n)e^{-c' n\rho}\sum_{j\ge3}|v_j|^{n/2}
 \ll n^{-1}e^{-c' n\rho}=o(\rho)
$$
by the uniform sum bound of the saddle proof.

In each range it follows on the indicated arcs that
$P_n=n(1-F)F^n(1+o(1))$. Indeed the log difference is the power
sum difference times $1+o(1)$ by integration along a short segment
near 1, and $n|1-F|\to\infty$ absorbs the remaining singleton log.
Use (9) for the other coefficient. On the central Gaussian scale
the two additional normalized factors
$(1-F(q))/(1-F(r))$ and $\eta(q)/\eta(r)$ tend to one. On the
small arc when $r\to1$ they grow at most as
$C(1+|\theta|/h)^{2/3}$ and $C(1+|\theta|/h)$, respectively,
absorbed by the exponential bounds there. Outside this arc the
absolute errors $O(n e^{-c n})$ are negligible since
$nh^{2/3}=o(n)$ and $h\ge1/N$. This gives (12) with the same
dominated convergence as in the cited proof.

For fixed $j=m-n\ge0$ use the formal expansions at zero
$$
 \begin{aligned}
 P_n&=(n+1)F^n-n F^{n+1}+O_n(q^{2n}),\\
 A_n-A_{n+1}&=\eta P_n/(n(n+1))+O_n(q^{2n}).
 \end{aligned}
$$
These follow from the corresponding small-$q$ power-sum estimate
in the saddle proof. Using $2F/q=1+q/3+O(q^2)$ gives
$$
 \begin{aligned}
 [q^{n+j}]P_n&\sim(n+1) 2^{-n}(n/3)^j/j!,\\
 p_{n+1,n+j}-p_{n,n+j}&\sim 2^{-n}(n/3)^j/(n j!).
 \end{aligned}
$$
Both vanish exactly below degree $n$.

## 5. Conclusions and strict movement of the power threshold

The three ranges suffice by passage to subsequences. In the middle
range $K>0$ and $\chi$ has exactly one simple crossing by
[the profile tests](profile.md). Uniform derivative convergence in
(8) gives strict increase of a smooth interpolant for the difference
of masses near $t_1$. This proves the logarithm signs and the full
single crossing. The largest value of $T_{n,m}$ is the total
variation distance, attained at a crossing cut, so (8) proves the
constant. The tilted compound Poisson identification follows by
taking the intensities $a^m[q^m]P_n/(n(n+1))$.

Write $\beta_n=n(\tau_n-1)\to\beta_0$ from
[the power theorem](powers.md), and choose a positive degree $m_n$
where $p_{n,m_n}(\tau_n)=0$. We have $m_n/N\to t_0$. At this
exponent (8) implies $p_{n+1,m_n}(\tau_n)<0$ because
$t_0^2\chi(t_0)=B(t_0)+\tfrac32t_0 B'(t_0)=\beta_0>0$.
Thus $\tau_{n+1}<\tau_n$.

For either $m=m_n$ or $m=m_{n+1}$ put $t=m/N$. Uniformly between
the two exponents, (8) and the derivative in (1) of the power
proof give
$$
 \begin{aligned}
 (n^4/e)t^2(p_{n,m}(\gamma)-p_{n+1,m}(\gamma))
            &=(\beta_0+o(1))/n,\\
 (n^4/e)t^2\partial_\gamma p_{k,m}(\gamma)&=-n(1+o(1)),
                 \qquad k=n,n+1 .
 \end{aligned}
$$
At $m_n$, $p_{n+1,m_n}(\tau_{n+1})\ge0$, giving the lower bound
$(\beta_0+o(1))/n^2$ on $\tau_n-\tau_{n+1}$. At $m_{n+1}$ use
$p_{n,m_{n+1}}(\tau_n)\ge0$ for the matching upper bound.
