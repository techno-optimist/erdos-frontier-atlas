# Counting the first two zeros on the boundary

Use the first-zero counts in [exterior.md](../exterior.md) and
[arc.md](../arc.md) as given. We give larger contours on which
the count is two and there are no zeros. These are counts with
multiplicity, so there is a unique simple second zero and a strict
gap after it. We only need the lower semicircle by conjugation.

## 1. The arc from $-1$

Put $q(t)=(t-i)/(t+i)$ for $0\le t\le32$. Interpolate $R_2$
linearly using this table.

| $t$ | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 |
|---|---|---|---|---|---|---|---|---|---|
| $16R_2(t)$ | 39 | 39 | 49 | 62 | 75 | 88 | 101 | 114 | 127 |

The radius $R_2$ exceeds the radius $R_1$ in the first-zero count
throughout. The program [count.cpp](count.cpp) excludes zeros
with $|z|=R_2(t)$. For $q(0)=-1$, $\cos z+\sin z$ has just
$-\pi/4,3\pi/4$ inside. Local uniform continuity of the series and
the argument principle then give the count two for the entire arc.

On a closed parameter interval $t_0\pm h$ in one piece of the
table put $R_2(t_0)=r$ and let $v$ be the half-variation of
$R_2$ there. On an angular interval $y\pm l$, write
$q=q_0(1+\delta)$ and $z=z_0(1+w)$ with $q_0=q(t_0)$,
$z_0=r e^{iy}$. By integrating the derivative of $q$ and using
the arc length bound for the exponential,
$$
 |\delta|\le d=\frac{2h}{1+(t_0-h)^2},\qquad |w|\le e=l+v/r .
$$
Define $b_k=k(k-1)/2$, $A_k=q_0^{b_k}z_0^k/k!$ and
$M_{ij}=\sum_{k=0}^{64}A_k\binom{b_k}i\binom{k}j$.
The sufficient test is
$$
 |M_{00}|>
 \sum_{1\le i+j\le5}|M_{ij}|d^i e^j
 +\sum_{k=0}^{64}\frac{(r+v)^k}{k!}\frac{(b_k d+k e)^6}{720}
 +\frac{2(r+v)^{65}}{65!}.
$$
Use Taylor's formula through degree five on the chord from
$(q_0,z_0)$ to $(q,z)$ with a common real interpolation parameter.
The two moduli never exceed $1,r+v$ on that chord. Apply the product
rule six times using $|\Delta q|\le d$, $|\Delta z|\le r e$
to obtain the second sum. The last term bounds the geometric tail
as $r+v<8$.

All binomial coefficients and products used here are checked to
fit below $2^{53}$, using Pascal's rule. The complex coefficients
are enclosed by tracking a modulus error in two recurrences. Write
$L_k=z_0 q_0^k$. For binary64 approximations $\widehat L_k$ and
$\widehat A_k$, take bounds $\delta_k,\epsilon_k$ on their
respective absolute errors. Start at an interval midpoint for
$L_0$ with the resulting radius and at $A_0=1$ exactly. The code
propagates
$$
\begin{aligned}
 \delta_{k+1}&=\delta_k+|\widehat L_k q_0-\widehat L_{k+1}|,\\
 \epsilon_{k+1}&=\frac{r\epsilon_k+\delta_k|\widehat A_k|}{k+1}
  +\left|\frac{\widehat A_k\widehat L_k}{k+1}-\widehat A_{k+1}\right|
\end{aligned}
$$
with outward upper bounds, using $|L_k|=r$ and $|q_0|=1$.
Each coordinate of $A_k$ is thus known within $\epsilon_k$.

The grid starts with each of the eight pieces and angles $[-4,4]$.
If $d>0.15$, $e>0.3$ or the test fails, a bisection in parameter
or angle is required, including both children. A depth bound of
35 keeps every dyadic box endpoint, center and half-width exact.
All basic interval operations, complex exponential evaluation and
modulus estimates use the [binary64 safeguards](../arc.md) of the
first-zero certificate. For the reciprocal in $d$, the expansion
$2^{-49}$ also covers the three roundings of squaring, addition
and division on these positive bounded denominators. The test passed
on 7,949 terminal boxes with maximum depth 16 and largest diagnostic
ratio of error bound to lower bound below 0.99997. The planted
failure box includes the root $3\pi/4$.

## 2. A second contour near 1

For the remaining arc put
$$
 H=13/32,\quad q=e^{-ih^3},\quad 0<h\le H,\quad
 u=-ih^3e^{1+ih^3/2}z,\quad m=15/8 .
$$
The overlap with the other arc is strict since
$2\arctan(1/32)<1/16<H^3$. We exclude zeros on $|u|=e^{mh^2}$.
The limiting values of $\log|u_j|/h^2$ are $2^{-4/3}a_j$
by [the uniform estimate](../edge.md). They place $m$ strictly
between the second and third since $a_2<4.1,\ a_3>5.5$
by [DLMF Table 9.9.1](https://dlmf.nist.gov/9.9.v).
Thus exclusion and continuity suffice to establish the count.

Use the Gaussian integral deformation, labeling and estimates in
[arc.md, Sections 1–3](../arc.md) with the following changes of
constants. We give details as both the contour and quadrature
bounds depend on these constants. Put $\sigma=mh^2$.

### Away from the central angles

In (B) of that proof require $a\ge a_*=23/8$ and set
$$
 D=ah-\sigma>0,\quad X=\sqrt{2a}(a-mh)>5.06,\quad
 p=1/(6a^{3/2}),\quad b=1/2-pX>0.264 .
$$
With $\tau=1-mh/a\in[0.735,1]$,
$G=bX^2=a^3\tau^2(1-\sqrt2\,\tau/3)>0.35a^3$.
The Gaussian approximation error on $[-X,X]$ is at most
$p/b^2<0.50$. The outward slope bound $X-3pX^2>0.29X$
still applies. The two diagonal tails plus the Gaussian tails
cost at most
$$
 2e^{-G}/(0.29X)+2e^{-X^2/2}/X<0.001.
$$

The horizontal tail bound is
$$
 \sqrt a\,e^{-G}\int_0^\infty
 \exp\left(ms-\frac{s-2|\sin(hs/2)|/h}{h^2}\right)\,ds .
$$
For $hs/2\le8/5$ the exponent is at most $ms-s^3/28$, bounded
above by 5.23, and by $-s$ when $s\ge9$. Otherwise it is at most
$(m-3/(8H^2))s<-0.39s$. The integral is less than
$9e^{5.23}+e^{-9}+100/39<1700$. Since
$\sqrt a\,e^{-0.35a^3}<0.00042$, this contribution is below
0.714. The full Gaussian modulus is at least
$\sqrt{2\pi/\sqrt{2+2m/a_*^2}}>2$, enough for exclusion.

For angular coverage start the saddle construction at $A_0=a_*h$.
Since $A_0\le1.17$, $A_0-1<e^{-A_0}$, and the arccosine is
defined as in Section 2 there. Write
$$
 \phi=\arccos((1-A_0)e^{A_0-\sigma}),\qquad
 v=e^{\sigma-A_0}\sin\phi,\qquad \omega_0=\phi-v .
$$
If $h\le1/64$, $v\le\sqrt{a_*^2+2m}\,h<3.47h$ and
$\phi\le v/(1-A_0)<3.64h$. Hence
$\omega_0\le A_0\phi+\phi^3/6<11h^2$. On $[1/64,H]$
the function **angle** of [two.cpp](two.cpp) proves the same
bound by the interval cosine test of Section 2 with 11 replacing
8. In particular $1+11H^2<\pi$, as required there. The test
passed on 4,040 terminal intervals. The saddle paths therefore
cover $11h^2\le|\arg u|\le\pi$.

### Central angles

In (D) take $u=e^{(m+iy)h^2}$ and contour shift $a=2$ for
$-11\le y\le-1$, $a=0$ for $-1\le y\le11$. With
$W=e^{-ah+mh^2}$, $U=(W-1+ah)/h^2$ and $V=(1-W)/h$,
the integral to test is
$$
 \int_\Gamma e^{P-iyx}\,dx,\qquad
 P=-Ux+iVx^2/2+Wx^3\varphi_3(ihx).
$$
The rays are $x=-s,(1+i)s$ for $s\ge0$ with integral Jacobians
$1,1+i$ after reversing the incoming ray.

For the incoming tail $s\ge12$, the real exponent equals
$-(1-ah)s/h^2+W\sin(hs)/h^3$. When $h\ge1/5$ bound sine by
1. On the shifted path we have
$$
\begin{array}{c|cc}
 h & 12h(1-2h)\ \text{at least} & W\ \text{at most}\\\hline
 [1/5,1/3] & 4/3 & 0.724\\
 [1/3,H] & 0.914 & 0.633
\end{array}
$$
so the linear majorant is below $-4.18$ at 12 with slope below
$-1.13$. On the unshifted path use $12h\ge2.4,\ W\le1.4$.
When $h\le1/5$ and $hs\ge2$, the same majorant starts at $2/h$
at most $-0.2/h^3$ with slope at most $-15$. For $hs\le2$,
$\sin v\le v-2v^3/15$ at $v=hs$, $W\ge0.7$ and $U\le4.5$
give the upper bound $4.5s-0.093s^3\le-8s$.

For the outgoing tail, if $hs\ge2$ the bound is
$(-1+1/2+1.4e^{-2}/4)s^2/h+11s<-2s$. If $hs\le2$,
use $e^{-v}\sin v\ge v-v^2+v^3/5$ from Section 3 there.
As $h\le1/6$, $U\ge0$, $W\ge0.7$ and $W-1\le2.1h^2$,
the exponent is at most $(4.2+11)s-0.14s^3<-4s$.
The sum of all tail integrals with absolute Jacobians is
below $1/32$.

For the Simpson test (E) use 128 equal $h$ intervals and 32
$y$ intervals per unit length, with panel half-width $1/32$.
From $|2mh-a|\le2$ and $W\le1$ on the shifted contour and
$2mh\le1.524,\ W\le1.4$ on the other, the derivative bounds
for $|W^{(j)}|$, $0\le j\le4$, are respectively
$1.5,2.25,9,32,156$. Thus the three majorants in that test,
where $r\ge|x|$, can be taken as
$$
\begin{aligned}
 M_{hh}&=13r+5.5r^2+1.5r^3+0.1875r^4+0.03125r^5,\\
 M_{hx}&=5.5+4.5r+1.125r^2+0.25r^3,\\
 M_{hxx}&=4.5+2.25r+0.75r^2 .
\end{aligned}
$$
The bounds $|P_{xxx}|\le1.5,\ |P_{xxxx}|\le1$ still hold.
Cauchy's estimate for the Taylor coefficients of $W$ on $|h|=2$
gives $|c_j|\le10^5/2^j$ since $e^{11.5}<10^5$.
For $0\le h\le H$, summing from $j=49$ gives errors below
$10^{-18}$ even after the shifts by up to two powers and one
derivative, using $\sum_{j\ge49}10^5 j H^{j-3}/2^j<10^{-18}$.
All other arithmetic and error terms are those of Section 3.

The program checks (E) on all 90,112 cells. The largest diagnostic
ratio is below 0.892. Together these estimates exclude the entire
second contour. See the [replay instructions](README.md).
