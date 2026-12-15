# Two extremum tests for the Airy profile

Use $M,R,\psi,H$ from [the transition proof](../../transition.md),
so $H'=-\psi$, $\log R$ is the Laplace transform of $H$ and
$c=d_1/\Gamma(-5/3)$. Put
$$
 B(t)=c t^{-2/3}+t^2\psi(t),\qquad
 K(t)=\tfrac52 H(t)-\tfrac32t\psi(t),\qquad
 \chi(t)=-K'(t)=4\psi(t)+\tfrac32t\psi'(t).
$$
These functions govern [the power threshold](powers.md) and
[successive graph orders](neighbors.md). The following are
computer-assisted claims conditional on the cited estimates.

* $B$ has a unique global minimum $\beta_0$ at $t_0$, where
  $$
   0.91162498<\beta_0<0.91162499,\qquad
   0.49203794<t_0<0.49203795.
  $$
  In fact $B''>0$ on $[0.45,0.55]$ and $B>0.915$ outside.
* $\chi$ is negative then positive, with a unique simple zero
  $0.438563<t_1<0.438564$ on the positive axis. Consequently $K$ is
  strictly positive and unimodal there, since $K(0)=K(\infty)=0$.

## 1. Large $t$

By the three integrations by parts in
[the crossing proof](../../crossing.md) we have
$$
 f(u)=(s\log M(s))'''\big|_{s=iu},\qquad
 I(t)=\pi^{-1}\Re\int_0^\infty e^{itu}f(u)\,du,\qquad
 B=1+I/t.
$$
Here $f$ uses derivatives in $s$. In the following bounds $f'$ is
the derivative in $u$. We need
$$
 \begin{aligned}
 & |f(u)|\le35/256\quad(0\le u\le1),\\
 &\pi^{-1}\int_1^\infty |f'(u)|\,du<0.07,\qquad
 \pi^{-1}\int_1^\infty |2f(u)+\tfrac32u f'(u)|\,du<1 .
 \end{aligned}                                                     \tag{1}
$$
The first is [the graph profile estimate](../../sign_bounds.md), §1.
Section 2 below verifies the other two.

With $a=35/(256\pi)$, splitting at 1 and integrating by parts on
the upper interval gives
$$
 |B-1|\le a/t+(a+0.07)/t^2.
$$
Also
$$
 t^2\chi=B+\tfrac32t B'=1-I/(2t)+\tfrac32 I'.
$$
For the derivative of the upper integral, integrate by parts on
$iu e^{itu}f(u)$, giving a boundary term at 1 and the differentiated
factor $f+u f'$. This is valid since $uf\to0$ by the formula below
and $f+uf'$ is absolutely integrable. The differentiated integrals
converge locally uniformly for $t>0$. Thus
$$
 |t^2\chi-1|\le a/(2t)+3a/4+(3a/2+1)/t.
$$
In particular $B>0.92$ and $\chi>0$ for $t\ge3/2$.

## 2. The two integrals

Continue with $x=u^{2/3}$, $y=s^{2/3}=(1+i\sqrt3)x/2$ and
$m_j,h_j$ from §2 of [the graph profile estimate](../../sign_bounds.md).
Include the fourth moment and put $a,b,c',d=m_j/(1+m_0)$ in order
for $j=1,2,3,4$. Thus
$$
 h_4=d-4ac'-3b^2+12a^2b-6a^4 .
$$
From the formula there for $T=s^2 f(u)$ and
$y\partial_y h_j=j h_j+h_{j+1}$,
$$
 \begin{aligned}
 V&=s^3(s\log M)''''=u\partial_u T-2T
   =2+\frac{40h_1-40d_1 y-68h_2+48h_3+16h_4}{81},\\
 W&=2T+\tfrac32V=1+\frac{14h_2+40h_3+8h_4}{27}.
 \end{aligned}
$$
The two integrands in (1), before division by $\pi$ and after
changing to $x$, are $3x^{-4}|V|/2$ and $3x^{-5/2}|W|/2$.

On $1\le x\le32$, [norm.cpp](norm.cpp) uses the Airy brackets,
binary64 interval primitives and arithmetic assumptions of the same
estimate. Split $[2^p,2^{p+1}]$ into $8192/2^p$ equal cells,
$p=0,\ldots,4$. For a moment through order four, the contribution
of indices $j>256$ is at most
$24\int_{40}^\infty v^5 e^{-v}\,dv<2\cdot10^{-8}$ by the same
decreasing sum bound with fourth power. Terms skipped by the
midpoint cutoff have $g_j x>127$ throughout the cell, as checked,
so together cost at most $255\cdot127^4 e^{-127/2}<10^{-8}$.
The code allows $10^{-7}$ in each component of each moment.

The retained terms are evaluated at cell center $x_0$ and extended
by the mean value theorem on each real component. For
$z=g_j y$ and $w_k=z^k e^{-z}$ we have
$x\partial_x w_k=(k-z)w_k$. The midpoint exponential calculation is
as in the graph profile estimate. To enclose this derivative over
the cell, let $\delta$ bound the change in $z$ from its center
value $z_0$. The program checks $|z_0|>1.3$, $\delta<0.15$.
The product expansion gives
$$
 \left|\frac{w_k(z)}{w_k(z_0)}-1\right|
 \le(1+\delta/1.3)^k e^\delta-1\le10\delta
 \qquad(0\le k\le4).
$$
Add the resulting interval derivative sums multiplied by
$(x-x_0)/[x_{\rm left},x_{\rm right}]$ to the midpoint sums,
then add the skipped-term allowance.

For $x\ge32$ use $|h_1|,|h_2|,|h_3|<0.05$ and $|m_0|<10^{-6}$
from the earlier estimate, §4. The fourth moment has absolute
value at most $255\cdot41^4e^{-41/2}+2\cdot10^{-8}<1.01$, and
$|a|,|b|,|c'|<0.05$ there, so $|h_4|<2$. This gives $|V|\le4+x$,
$|W|\le2$. The two tail allowances before division by $\pi$ are
$\frac32(4/(3\cdot32^3)+1/(2\cdot32^2))$ and $1/64$. Including
them gives certified upper bounds $0.06151$ and $0.92471$ after
division, where the program checks the weaker cutoffs in (1).

## 3. Small and intermediate $t$

Use the word expansion of [the crossing proof](../../crossing.md).
For a word let $G$ denote its total gap and $h$ its multiplier,
$a=G/(3t)^{2/3}$ and $b=a^3$. Write $f_j=\sum h e^{-2b/3} H_j$.
The same Airy contour calculation, differentiating once more on a
vertical line of absolute convergence, gives
$$
 t^2\psi=-f_5/3,\qquad t^3\psi'=-f_8/9,\qquad t^4\psi''=-f_{11}/27.
$$
For the last term the recursion of that proof gives
$$
 H_{11}=a^2(1024b^3-5888b^2+7568b-1820)\operatorname{Ai}(a^2)
 -a(1024b^3-5632b^2+6320b-880)\operatorname{Ai}'(a^2).
$$

For $t\le1/4$ all $b\ge b_0=g_2^3/(9t^2)>4$. By §3 of the
crossing proof,
$$
 0<H_5\le \frac{40}{2\sqrt\pi} b^{3/2}e^{-2b/3},
 \qquad
 60b^{5/2}\le 2\sqrt\pi e^{2b/3}(8H_5+H_8)\le300b^{5/2}.
$$
Indeed the two polynomial factors for $8H_5+H_8$ are
$128b^2-224b+28$ and $128b^2-192b$. Because
$\sum |h|e^{-G}<1$ and
$b^{3/2}e^{-4b/3+(9b/16)^{1/3}}$ decreases on $b\ge4$, we have
$B\ge (3/4)4^{2/3}-40\cdot8 e^{-4}/(6\sqrt\pi)>1$.
For $\chi=-(8f_5+f_8)/(6t^2)$, all singleton words have the correct
sign. The absolute contribution of each longer word divided by the
first and by $|h|e^{-G}$ is at most
$$
 5 z^{15/2}e^{-(16/3)(z^3-1)+1.4z}<0.01,\qquad z=G/g_2\ge2,
$$
by differentiation and evaluation at 2. Thus $\chi<0$.

On $1/4\le t\le3/2$ use outward rational intervals in
[profile.py](profile.py), reusing the 47 word types, gamma brackets
and Airy endpoint evaluations of [crossing.py](../../crossing.py).
For $j=5,8,11$ respectively and $b\ge32$, after dividing by
$\operatorname{Ai}(0)>0.3$ and before multiplying by $h$ the absolute
terms are at most $C_j b^{k+1/2}e^{-4b/3}$, with
$(C_j,k)=(40,1),(500,2),(5000,3)$. These follow by the same Airy
bounds and the displayed polynomials. After multiplication by
$e^G\le e^{(20.25b)^{1/3}}$ the bounds decrease on $b\ge32$.
Using $G<9$ at $b=32$ gives total skipped error budgets
$10^{-10},10^{-8},10^{-5}$ by $\sum |h|e^{-G}<1$. Intervals
straddling the cutoff use the hull of the retained part with zero.
The factors used outside these sums are
$\operatorname{Ai}(0)=1/(3^{2/3}\Gamma(2/3))$ and
$c=10d_1/(9\Gamma(1/3))$.

With $P=c t^{-2/3}$ the script encloses
$$
 \begin{aligned}
 B&=P-f_5/3,\\
 v=tB'&=-2P/3-2f_5/3-f_8/9,\\
 w=t^2B''&=10P/9-2f_5/3-4f_8/9-f_{11}/27 .
 \end{aligned}
$$
It checks $B>0.915$ on 81 outer cells and $w>0$ on nine inner
ones. The signs of $v$ bracket the minimizer. The value at the left
bracket bounds the minimum above, and its tangent evaluated at the
right bracket bounds it below. Finally the signs of
$t^2\chi=B+3v/2$ on 40 and 91 cells bracketing $t_1$, and
$t^3\chi'=-2B-v/2+3w/2>0$ on the bracket, give the asserted simple
crossing. Keeping only the smallest positive gap reverses the signs
at both left brackets.

## Replay

Run the parent graph checks, then from this directory

~~~sh
c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off norm.cpp -o norm
./norm
python3 -IB profile.py
~~~
