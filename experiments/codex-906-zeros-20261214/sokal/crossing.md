# Inverting the logarithm of the Airy sum

In [the transition theorem](transition.md), $M$ is the Laplace
transform of the area under a standard Brownian excursion by the
Darling–Louchard formula, see [Janson (80)](https://arxiv.org/pdf/0704.2289#page=15).
The object here is the logarithm of the sum after shifting the first
eigenvalue to zero. We show
$$
 \psi(t)<0\quad(0<t<t_*),\qquad
 \psi'(t_*)>0,\qquad \psi(t)>0\quad(t>t_*),
 \qquad 0.675<t_*<0.676.
$$
Only the transform identity, nonvanishing and growth estimates
of Section 1 of that theorem are used from it.

## 1. Large arguments

Write $\mathcal I$ for inverse Laplace transformation at $t>0$,
integrating upwards on any line $\Re s=a>0$. By contour shifting
in (4) of the transition note,
$\psi=-\mathcal I(s\log R)$. Three integrations by parts give
$t^3\psi=\mathcal I((s\log R)''')$. The differentiated integrand is
$$
 (s\log M(s))'''+s^{-2}-(10/27)d_1 s^{-4/3}.
$$
The latter two powers invert by the gamma integral. In the first
term move to the imaginary axis. Near 0 we have bounded derivatives
of $M$ and $M(0)=1$. At infinity the formula using $R$ gives a
bound $O(|s|^{-4/3})$ because $\log R$ and its derivatives decay
exponentially in $|s|^{2/3}$. Thus with $c=d_1/\Gamma(-5/3)$,
$$
 \left|\psi(t)-t^{-2}+ct^{-8/3}\right|
 \le t^{-3}\,\pi^{-1}\int_0^\infty
        |(s\log M(s))'''|_{s=iu}\,du<0.57t^{-3}
$$
by the [third derivative integral](sign_bounds.md). We have $c<0.8$
by $d_1<1.87$ and $\Gamma(-5/3)=0.9\Gamma(1/3)>0.9\cdot 2.6$.
Consequently $\psi(t)>0$ for $t\ge1.5$.

## 2. Words of gaps

Sum over nonempty ordered words of letters $j\ge2$, giving a word of
length $r$ with gaps $g_j=d_j-d_1$ total weight $G$ (sum of its gaps)
and multiplier $h=(-1)^{r-1}/r$. We shall use
$$
 1.385<g_2<1.4,\qquad
 \sum_{j\ge2} e^{-g_j}<1/2,\qquad
                       \sum_{\rm words}|h|e^{-G}<1 .             \tag{1}
$$
The [integer check](crossing.py) uses the [Airy zero bounds](sign_bounds.md)
to check the first inequality and bound the sum through $j=10$
by $0.4$ using positive Taylor sums for the exponentials in the
denominator. For $j\ge11$, $d_j\ge2j^{2/3}$ follows from
$v_j\ge(j-1/4)\pi$ there, so $g_j\ge j^{2/3}$. The remaining sum
is at most
$$
 \int_{10}^\infty e^{-x^{2/3}}\,dx
 \le\frac32\int_{4.6}^\infty v e^{-v}\,dv < 0.1.
$$
This proves (1) by geometric summation.

Expand $\log R$ on a vertical line far enough to the right. There
$\Re s^{2/3}\ge |s|^{2/3}/2$, so (1) justifies absolute termwise
inversion and differentiation. For each word put
$$
 a=G/(3t)^{2/3},\quad b=a^3,\quad
 A=\operatorname{Ai}(a^2),\quad B=-\operatorname{Ai}'(a^2).
$$
Then
$$
 \psi(t)=-\frac3{(3t)^2}\sum_{\rm words} h e^{-2b/3}H_5,\qquad
 \psi'(t)=-\frac3{(3t)^3}\sum_{\rm words} h e^{-2b/3}H_8,           \tag{2}
$$
where
$$
 \begin{aligned}
 H_5 &= a^2(16b-14)A+a(16b-10)B,\\
 H_8 &= a^2(128b^2-352b+140)A+a(128b^2-320b+80)B .
 \end{aligned}
$$

Indeed substitute $w=(3ts)^{1/3}$ in the inverse transform of
$s^k e^{-Gs^{2/3}}$, $k=1,2$. The exponent becomes
$w^3/3-aw^2$, the prefactor $3 w^{3k+2}/(3t)^{k+1}$.
After the shift $w=v+a$ the exponent is $v^3/3-a^2v-2b/3$.
Deform to the [Airy contour](https://dlmf.nist.gov/9.5#E4).
To justify this before shifting, join each end of the original
curve at radius $R$ in $w$ to argument $\pm\pi/3$. Up to absolute
angle $\pi/4$ the cubic has bounded real part from above and
$-a\Re w^2\le0$. Up to angle $\pi/5$ there is in addition decay
$e^{-c a R^2}$, and from $\pi/5$ to $\pi/3$ cubic decay absorbs the
quadratic. Bounded translations of the final rays cost nothing in
the limit. The integrals of $(v+a)^j$ against the Airy integrand
divided by $2\pi i$ satisfy $H_0=A$, $H_1=aA+B$ and
$H_{j+2}=2aH_{j+1}-jH_{j-1}$ by parts. This gives (2).

## 3. Small arguments

Both $A$ and $B$ are positive and decreasing in $a>0$ by the Airy
equation, absence of positive zeros and decay on the positive axis.
With $D=e^{-2b/3}/(2\sqrt{\pi a})$, we have
$$
       1-\frac5{48b}\le A/D\le 1,\qquad B/(aD)\le1+\frac1{4b}.
$$
For this, deform the Airy integral to $v=a+iy/\sqrt a$. The cubic
decays at least quadratically on the joining arcs as their radii
tend to infinity, since $\Re v\ge a$ between the upper ray and this
vertical line, and likewise below. The real integral for $A/D$ has
density $e^{-y^2}/\sqrt\pi$ multiplied by
$\cos(y^3/(3\sqrt b))$. Use $1-z^2/2\le\cos z\le1$.
For $B/(aD)$ add the factor
$(y/\sqrt b)\sin(y^3/(3\sqrt b))$ to that cosine and bound by the
fourth Gaussian moment.

For $t\le1/2$, write $b_0=g_2^3/(9t^2)>1.17$. All $b\ge b_0$,
so $H_5$ is positive and
$$
 3 b^{3/2}\le 2\sqrt\pi e^{2b/3}H_5\le40 b^{3/2}.
$$
The singleton terms have the required sign. Compared with the first
one, the absolute contribution of any longer word, divided additionally
by $|h|e^{-G}$, is at most, with $z=G/g_2\ge2$,
$$
     14z^{9/2}\exp(-1.56(z^3-1)+1.4z)<0.1.
$$
The maximum is at 2 by differentiation. Summing with (1) proves
strict negativity. In fact as $t\downarrow0$, the first word alone
gives
$$
 \psi(t)\sim -\frac{48}{\sqrt\pi(3t)^2}
                   b_0^{3/2}e^{-4b_0/3}.
$$
Indeed the other words are negligible by the same exponential
comparison and dominated convergence, and $A/D,B/(aD)\to1$ by the
Gaussian representation.

## 4. The interval certificate

On $1/2\le t\le3/2$ check the two sums in (2), each divided by
$\operatorname{Ai}(0)>0.3$. Skip terms with $b\ge32$. After the
division the absolute summand without $h$ is bounded for either
sum by $500b^{5/2}e^{-4b/3}$ in that range, by the preceding
Airy bounds and the polynomials in (2). Multiplying by $e^G$ gives
at most
$$
 500b^{5/2}\exp\left(-4b/3+(20.25b)^{1/3}\right)<10^{-7}
$$
by evaluating at 32 and differentiating. Thus $10^{-7}$ covers
the total skipped error by (1). Only $G<9$ needs consideration.
The code bounds $g_{11}>9$ and lists every multiset of indices
from 2 through 10 whose lower gap sum is below 9. Each is counted
with its multinomial multiplicity. This gives 47 types.

All interval calculations use integers rounded outwards. The
[program](crossing.py) uses scale $10^{15}$ for gaps and $10^{37}$
for function values. Cube roots are checked by cubing. For a cell of
$t$ the interval for $b$ follows by monotonicity. At a cutoff
straddling $b=32$, use the hull with zero for the retained part.
For an endpoint $b$ put $x=a^2$, and write
$$
 U_j=\sum_{m\ge0}\frac{x^{3m+j}}{\prod_{\ell=1}^m
                        3\ell(3\ell+2j-1)}\qquad(j=0,1).
$$
Then $A/\operatorname{Ai}(0)=U_0-\beta U_1$ and
$B/\operatorname{Ai}(0)=\beta U_1'-U_0'$ by the Airy equation,
with $\beta=3^{1/3}\Gamma(2/3)/\Gamma(1/3)$, primes in $x$.
Use $x^3=b^2$ and sum through $m=109$, also multiplying each term by
$3m+j$ for $xU'_j$. Twice the next term even with factor 340 is
below one unit at the working scale by the check with $b\le33,x<12$.
All subsequent ratios are below one half. Likewise sum
$\exp(2b/3)$ through degree 179 and invert the interval.
The gamma brackets use the same integral as in [the sign bounds](sign_bounds.md)
up to 5 with degrees 509 and 510 and tail below $10^{-50}$.
Use the two endpoint evaluations to enclose the decreasing functions
$e^{-2b/3}A$ and $e^{-2b/3}B$ over the cell.

Bisection verifies the sign of the $H_5$ sum is positive through
$0.675$ and negative from $0.676$ onwards. The $H_8$ sum is
strictly negative over the intervening interval. These 58 cells,
with the signs in (2), prove the result. Omitting every term except
the first reverses the computed sign at $t=0.65$.

~~~sh
python3 -IB airy_starts.py
python3 -IB crossing.py
~~~

The initial Airy brackets and the third derivative integral of
[the profile check](sign_bounds.md) are also needed.
