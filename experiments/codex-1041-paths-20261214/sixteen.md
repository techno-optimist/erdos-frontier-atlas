# A sixteenfold lift and relative density among smooth degrees

Every admissible odd degree $m\ge7$, or even degree $m\ge14$
with vanishing middle coefficient, gives an admissible pattern
in degree $16m$ with vanishing middle coefficient. This uses the
same admissibility, slit and angle budgets as the
[fourteenfold argument](fourteen.md).

In particular there are counterexamples to
[Erdős problem 1041](https://www.erdosproblems.com/1041) in
degrees $16^j$ and $8\cdot16^j$ for every $j\ge1$ by starting
with the [zero-middle pattern N16](evenpaths.md). The root and
length conclusions are those in [fourteen.md](fourteen.md).

**Corollary.** Every multiple of 343 with no prime factor greater
than 23 is a counterexample degree. Indeed start with
[degree seven](seven.md) if the exponent of 3 is even, or
[degree 21](interval.md) if it is odd. For the exponent $4a+r$
of 2, $0\le r\le3$, use $a$ sixteenfold steps and $r$ fourteenfold
steps if $r\le2$. For $r=3$ use the $a$ sixteenfold steps and
reserve an eightfold step for the end instead of any fourteenfold
step. This consumes at most three factors of 7 including the start.
Use [the odd multipliers](near.md), [their even-input rule](neutral.md),
and the sevenfold lift for [odd](sevenfold.md) or
[even](evenseven.md) input to fill the remaining factors using
$5,7,9,11,13,17,19,23$.

Consequently all but $O((\log X)^8)$ of the 23-smooth positive
integers up to $X$ admit counterexamples. The omitted set has at
most three choices for the exponent of 7 and $O(\log X)$ choices
for each of the eight other exponents. There are order $(\log X)^9$
such smooth integers in total, so the relative density tends to one.
This says nothing about density one among all degrees.

The arithmetic replay uses Python 3.9+ and the standard library.

~~~sh
python3 -IB sixteen.py
~~~

Use the same directory as [fourteen.py](fourteen.py) and its
dependencies. The rest of the proof follows [fourteen.md](fourteen.md)
closely. Sections 2 and 3 below give the different choice of rays
and sign calculation.

## 1. The outer polynomial and linear response

Take a real
$$
 F(T)=T^{16}+\sum_{j=1}^7 f_j T^j,\qquad f_7=-2.84,\quad g=f_1<0.
$$
Its derivative has simple real roots $r<s<0<t$, five simple
conjugate pairs with upper members $z_1,\ldots,z_5$, and a double
root $0<d<t$ with $F'''(d)<0$. The critical values are all real.
Group order for mean equations is $r,s,t,z_1,\dots,z_5,d$.
The replay verifies this choice in Section 4 below.

Use $V=e^{i\pi/(32m)}$, $P_B(Vz)=iF(z^m)+B(z)$, with
$\deg B\le8m$, $B(0)=0$, $\Im B_m=0$ and $B_{8m}=M$ temporarily
real. Write $\ell=\lfloor(m-1)/2\rfloor$ and prescribe
$B_k=x_k$ for $1\le k\le\ell$. For even $m$ impose
$\Re B_{m/2}=0$.

Use the same local coordinates $D_j=X_j+iY_j$ at the $m$ copies
of $d$ as in [sevenfold.md](sevenfold.md), Section 1. This time
$d^3F'''(d)<0$, so set $Y^\flat=-Y$. The level equality holds
on the three rays
$$
 X_j=0,\quad Y^\flat_j\le0,\qquad\text{or}\qquad
 Y^\flat_j=\kappa|X_j|,\qquad \kappa=1/\sqrt3.                 \tag{1}
$$
Prescribe $Y$ and a common real level $h$ at all simple points and
the mean of each splitting pair. Solve for the high coefficients
of $B$ and $h$ as in [fourteen.md](fourteen.md), Sections 1 and 2.
The following gives the precise matrix sizes and conventions.

* The mean real block $G$ uses $((\Re T^j)_{j=1}^{8},-1)$
  in the nine groups. The imaginary block for $2\le j\le7$
  uses the five conjugate differences and the mean imaginary slope
  at $d$. All mean real coefficients and $h$ vanish at first order.
* In even degree put $u_j=B_{jm+m/2}$ for $0\le j\le7$.
  Now $u_0$ is purely imaginary. Real parts of $u_1,\ldots,u_7$
  use $t,d$ and five conjugate sums. Imaginary parts of all eight
  variables use $r,s$, five conjugate differences and the imaginary
  slope. These are the systems from the rows
  $\Re(\sqrt T\sum u_jT^j)$ as before. All real parts vanish
  to first order. The mean and alternating components of $X$ are
  zero to first order.
* For the paired modes $1\le k\le\ell$, $p=k/m$, keep
  $A,R,J,D_R,D_J,r_p,s_p,b_p$ of [fourteen.md](fourteen.md),
  Section 2, with block lengths seven and eight and the nine
  real value rows followed by the five imaginary rows.
  In particular $b_p=d^p(p+Rr_p)$ and the coefficient vector
  $w=x_k r_p+2i d^{-p}\hat Y_k s_p$ uses the original $Y$.
  For the response to $Y^\flat$ define $H=-D_R/D_J$.

The arithmetic checks below give all the static invertibilities,
$D_J,H>0$ for $0<p\le1/2$, and
$$
 b_p>0\quad(0<p\le1/14),\qquad
 b_p<0\quad(3/7\le p\le1/2).                                \tag{2}
$$
The linear response is $X=u+LY^\flat$ with $\hat u_k=b_p x_k/2$,
where $L$ is skew-symmetric of symbol $iH(p)$ on positive modes,
conjugate on negative modes and zero on any remaining modes.
Let $K$ be its inverse off the missing frequencies, extended by
zero there. Its convolution kernel is
$$
                 K_j=\frac2m\sum_{k=1}^{\ell}
                       \frac{\sin(2\pi jk/m)}{H(k/m)} .
$$

## 2. Three sites for both parities

Set $v=-Ku$. Then the linearization is
$$
          Y^\flat_j=M_j+v_j+\sum_i K_{j-i}X_i .
$$
Here $M_j$ denotes a single constant in odd degree, or a constant
on each parity class in even degree. The sums of $X$ over the
whole set or the two parity classes respectively vanish.

Let $n=m$ for odd $m$ and $n=m/2$ otherwise. Use the sites $2j$
modulo $m$, $j$ modulo $n$. These are all sites in odd degree and
the even sites in even degree. Prescribe $X=0$ on the other sites
in the first variation. With the leading input $x_\ell$ alone,
translation in this index and positive scaling give
$$
    V_j=v_{2j}=\cos(\theta-2jh_0),\qquad
    h_0=\pi/n,\quad -h_0<\theta<h_0 .
$$
Indeed $2\ell\equiv-1\pmod m$ in odd degree and $2\ell=m-2$
in even degree. Avoid finitely many exceptional phases by a small
perturbation of the input. Put $k_j=K_{2j}$ and $D=2k_1-k_2$.

### All even inputs and odd inputs at least 17

Prescribe all $X$ zero except
$$
       (X_{-2},X_2,X_0)=(a,b,-a-b),\qquad
       (Y^\flat_{-2},Y^\flat_2,Y^\flat_0)=\kappa(a,b,a+b).
$$
Substitution gives
$$
 a=\frac{V_0-V_1}{\kappa-D},\qquad
 b=\frac{V_0-V_{-1}}{\kappa+D}.                               \tag{3}
$$
To check the signs put $Z(t)=2\sin t/H(p)$, $t=2\pi p$,
extended evenly and continuously. Section 4 verifies
$$
 |Z(t)-(1.21+.91\cos t-.20\cos(2t)+.05\cos(3t)-.02\cos(4t))|
             <.034 .                                           \tag{4}
$$
Let $d_j$ denote the average of $Z(t)\cos((2j-1)t)$ on the
$m$-point Fourier grid. Then $d_j=k_j-k_{j-1}+Z(0)/m$,
since $Z(\pi)=0$, and $d_{1-j}=d_j$. Write $\alpha=d_1$,
$\beta=d_2$. Discrete orthogonality gives
$$
   .43<\alpha<.48,\qquad 0<\beta<.05,\qquad
   D=\alpha-\beta\in(.38,.48).
$$
Indeed the first and third harmonics have root mean square
$1/\sqrt2$, and $.034/\sqrt2<.025$.
Thus $a,b>0$. For $j\not\equiv0,1\pmod n$,
$-.125<d_j<.05$ except for the constant harmonic in odd degree,
$j=(m+1)/2$, when $d_j<1.244$. To see the range, all nonconstant
harmonics other than the alternating one have the same root mean
square $1/\sqrt2$. The alternating harmonic, if encountered, has
zero coefficient in the approximant and error at most $.034$.

For $j\not\equiv0,1,-1\pmod n$ we need
$$
 Y^\flat_{2j}
 =V_j-V_0+(\kappa-\alpha+d_{j+1})a
                 +(\kappa+\alpha-d_j)b<0.                     \tag{5}
$$
Check the endpoints $\theta=\pm h_0$ and interpolate by positive
sine weights as in [evenseven.md](evenseven.md). Set
$R_0=1+2\cos(2h_0)>2.24$.
At $\theta=-h_0$ we have $b=0$ and equality in (5) at $j=-2$.
At every other tested index the loss $V_0-V_j$ is at least
$R_0(V_0-V_1)$ by comparing distances $h_0,3h_0,5h_0$.
Off the constant-harmonic exception,
$$
 \kappa-\alpha+d_{j+1}<.198< R_0(\kappa-D).
$$
In the exceptional case $j=(m-1)/2$ we have $V_j=-1$.
Here $m\ge17$ and $h_0<.185$, so
$$
 (1+\cos h_0)(\kappa-D)>.192>
     4(.185)^2\cdot1.392
     >(V_0-V_1)(\kappa-\alpha+d_{j+1}).
$$
At $\theta=h_0$ we have $a=0$ and equality at $j=2$.
For the others $V_0-V_j\ge R_0(V_0-V_{-1})$ and
$\kappa+\alpha-d_j<1.19<R_0(\kappa+D)$, including the constant
harmonic. This proves (5).

### The five smaller odd inputs

For these $m$ put $n=m$ as above. We can arrange the listed
open range of $q=\theta/h_0$. The columns $x,y,z$ give the sites
$2x,2y,2z$ for $X=(a,b,-a-b)$ and $Y^\flat=\kappa(a,b,a+b)$.

| $m$ | range of $q$ | $(x,y,z)$ |
|---|---|---|
| 7 | $(0,1)$ | $(0,5,2)$ |
| 9 | $(-1/2,1/2)$ | $(0,6,2)$ |
| 11 | $(0,1)$ | $(-1,1,0)$ |
| 13 | $(-1/2,1/2)$ | $(-1,1,0)$ |
| 15 | $(-1,1)$ | $(-1,1,0)$ |

For the range adjustment, the input scaling in Section 3 uses
$B_0=|g|^{-1/m}e^{i\pi/(2m)}$. Replacing $P$ by
$\overline{P(e^{i\pi(m-1)/m}\bar z)}$ preserves admissibility and
sends the scaled leading coefficient to $(-1)^\ell$ times its
conjugate. Thus $V_j$ goes to $(-1)^{\ell+1}V_{-j}$ by the odd
kernel. Modulo $2h_0$, the phase goes to $-\theta$ for $m=7,11$
and $h_0-\theta$ for $m=9,13$. This suffices.

For $A=k_{y-x},B=k_{z-x},D'=A-B+k_{z-y}$ use
$$
 a=\frac{V_z-V_y}{D'+\kappa},\qquad
 b=\frac{V_x-V_z}{D'-\kappa}.
$$
The other inequalities are
$$
 V_j-V_x+(\kappa-B+k_{j-x}-k_{j-z})a
           +(A-B+k_{j-y}-k_{j-z})b<0\qquad(j\notin\{x,y,z\}).
$$
These are the same linear equations by direct substitution.
[The script](sixteen.py) checks positive $a,b$ and these negative
values at both endpoints with the following exact equalities.
For $m=7,q=0$ we have $a=0$ by $V_2=V_5$.
For $m=11,15$ at $q=1$ we have $a=0$ and equality at $j=2$
as in (5). For $m=15$ at $q=-1$ we have $b=0$ and equality at
$j=-2$. Thus all signs are strict in the open intervals by sine
interpolation.

## 3. The sign and the middle coefficient

The formulas above with nonzero denominators prove invertibility
of the three-site line equations at zero, since zero forcing
gives $a=b=0$ and then zero constant on the chosen sites.
For even $m$ handle the odd sites by exactly the maximum and
contraction of [evenseven.md](evenseven.md), Section 3,
using $Y^\flat$. The two modes needed for breaking ties are
available by (2), as in [fourteen.md](fourteen.md), Section 2.
In both cases the leading solution has
$\langle X,Y^\flat\rangle=-2\kappa ab<0$.

Use the scaled inputs of Section 3 in [fourteen.md](fourteen.md)
with $B_0=|g|^{-1/m}e^{i\pi/(2m)}$ so $ig B_0^m=1$.
The same mixed-coefficient formulas (5) there apply with the new
block lengths, group list and $G$, using the original $Y$ in the
definition of $\zeta$. The alternating mode in even degree can
now have a purely imaginary coefficient at $m/2$, whose square
again makes no real contribution to the critical-value sum.
We have $\langle X^*,Y^*\rangle>0$ and $b_p<0$ for $p=\ell/m$,
so $\Re(\xi\bar\zeta)<0$. Section 4 proves
$$
       h_2>0,\qquad -2000 h_2<m_2<0
             \qquad(3/7\le p\le1/2).
$$
Hence the common level $h_*$ is negative to leading order.

Allow the levels $h+\lambda\sigma_j$, where $\sigma=-1$ at
all groups except $s$, where it is 14. The weighted sum is zero
and the response of $M$ to $\lambda$ exceeds 3500 by the replay.
As $\lambda$ varies from zero to $3h_*/5$, all levels remain
negative for small enough scale, and $M/h_*$ changes from a
negative value to a positive one because $3500\cdot3/5>2000$.
The uniform perturbation estimates and continuity are those of
Section 4 of [fourteen.md](fourteen.md). Thus a zero middle
coefficient is attained. The same central convergence, negative
outer levels and continuation through the real outer polynomial
give the required admissible pattern.

## 4. Interval checks

[The replay](sixteen.py) follows Sections 6 and 7 of
[fourteen.md](fourteen.md) with the following constants and
changes. The 20 entries of `CENTER` divided by $10^{14}$ give
$f_1,\ldots,f_6$, three real roots, coordinates of five upper
roots, then $d$. Use the same three interval Newton boxes and
the same equations with leading degree 16. The mean and
alternating-mode systems of Section 1 are checked by interval
elimination, including the response from $G^{-1}\sigma$.

For the determinants $D_R,D_J$ the orders of vanishing at zero
are at least two and one respectively, by the seven column
differences supported on the five imaginary rows and possibly
the slope row. Use $P=D_R/p^2,Q=D_J/p$. The sum of absolute
logarithms over all 15 rows is below 16 and the powers of the
points through exponent eight are below four in modulus.
Expand as in the fourteenfold calculation, using complementary
minors on seven and eight columns and Taylor degree 96. The bound
on the error after dropping the known zero coefficients is
$$
           15!\,9\cdot4^{15}\cdot 8\frac{8^{96}}{96!}<10^{-14}
$$
even after dividing by $p^2$, by the same geometric estimate.
On 1024 equal intervals in $[0,1/4]$ and their reflections
the replay verifies $P<0<Q$, so $H=-pP/Q>0$ for $p>0$.
Using $Z=-4\pi\operatorname{sinc}(2\pi p)Q/P$, it proves (4)
on the full interval with error bound below $.031$. The
small odd-input tests use the inverse sine sum directly.

For $0<w\le1$, $p=1/2-w/14$, $D=D_J(p)$ and $b=p+Rr_p$,
check positivity of
$$
     -D^2 m_2,\qquad D^2(2000 h_2+m_2),\qquad -Db.
$$
Additionally with $p=w/14$ check $Db/p>0$.
Only the last function needs a removable endpoint. Its numerator
vanishes by the same rank argument at zero as before.

For $D$ and each Cramer numerator the bound on the sum of absolute
polynomial coefficients is
$$
           15!\,9\cdot4^{15}e^8<10^{26}.
$$
Each exponent coefficient in $w$ has modulus below $16/14$.
After multiplying by $D$ the derivative factors through order two
have bound $8\cdot4\cdot9^2\cdot10^{26}<10^{30}$.
The code checks $|K|>10^{-6}$ in each mixed formula, $|J_4|<10^4$
and the last two rows of $G^{-1}$ bounded entrywise by 300.
Consequently $D^2 E_T$ has bound below $10^{77}$. Including all
scalings and linear combinations, the four functions, before a
possible division by $w$, have bound $10^{90}$, polynomial
degree at most six and exponent coefficients of modulus below
three. Taylor expansion of each exponential through degree 100
therefore gives polynomials of degree at most 106, with uniform
error even after the possible division at most
$$
                 2\cdot10^{90}\frac{3^{101}}{101!}<10^{-14}.
$$

Use the same cosine sampling and second-derivative comparison as
in [fourteen.md](fourteen.md), now with $N=144$ and degree 106.
The exponential entries of the matrix at samples are obtained
by squaring the exponential at the half argument. The sample
lower bounds in the order displayed above exceed
$.0409,.0333,1.18,2.72$, and the upper bounds are below
$.0811,.0444,2.37,3.02$. For each pair $a,b$ the script verifies
$$
  2N^2(a-2\epsilon)>106^2(a+b+2\epsilon),
  \qquad \epsilon=10^{-12}\text{ rounded up}.
$$
This proves positivity for the whole parameter intervals.
