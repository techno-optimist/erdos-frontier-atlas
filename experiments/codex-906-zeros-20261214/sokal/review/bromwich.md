# Direct inversion and the total variation constant

Using the notation in [the transition law](../transition.md), we obtain
$$
 \begin{aligned}
  0.67501629 &< t_* < 0.67501630,\\
  0.59448876 &< H(t_*) < 0.59448877,\\
  1.61598800 &< e H(t_*) < 1.61598802 .
 \end{aligned}
$$
The last line brackets the coefficient of $n^{-5/2}$ in total variation.
We independently certify the signs on $[1/2,3/2]$ by direct integration
of the logarithm, using the Airy zero bounds of Section 3 of
[the profile estimates](../sign_bounds.md). For the two outside ranges
use Sections 1 and 3 of [the crossing argument](../crossing.md).
Run the following from this folder.

~~~sh
python3 -IB ../airy_starts.py
python3 -IB bromwich.py
~~~

## 1. A vertical line

Put $s=a+iy$, $z=s^{2/3}$ with principal powers, and
$$
 R(s)=1+\sum_{j\ge2}e^{-g_j z},\qquad g_j=d_j-d_1 .
$$
The zero estimates give $g_2>4/3$ and $\sum_{j\ge2}e^{-g_j}<1/2$,
also checked below. For $a\ge1$ we have
$\Re z\ge\max(a^{2/3},|y|^{2/3}/2)$ by monotonicity in $|y|$
and the argument bound. Thus the logarithm is principal, and
$$
      |\log R(s)|\le2|R(s)-1|
       \le e^{-(4/3)(\Re z-1)}\le5 e^{-2|y|^{2/3}/3}.           \tag{1}
$$

For $k=0,1,2$ define
$$
 F_k(t)=\frac1{2\pi}\int_{\mathbb R} e^{st}s^k\log R(s)\,dy.
$$
These functions are independent of $a\ge1$ by (1). Taking $a$ to
infinity gives $F_k(t)=0$ for $t<0$, and also at zero by continuity.
Differentiating in $t$ and using the inversion for $\psi$ gives
$F_1=-\psi$, $F_2=-\psi'$ and $F_0=H$.
The line $a=1$ yields $|F_k(t)|\le2000 e^t$. Indeed bound
$|s|^k\le(1+|y|)^2$. On $[0,1]$ use the upper bound $4$, and for
$y\ge1$ use $4y^2$ and $v=y^{2/3}$. This gives the constant
$$
  \frac53\left(4+6\int_0^\infty v^4e^{-2v/3}\,dv\right)<2000 .
$$

## 2. Sampling and the two errors

Take $a=4$, period $P=4\pi$ and $s_j=4+ij/2$. For $1/2\le t\le3/2$
we have
$$
 \left|F_k(t)-\sum_{j=0}^{2048}
         \Re\!\left(c_j s_j^k e^{t s_j}\right)\right|<10^{-10},
 \qquad c_j=\frac{2-\mathbf1_{j=0}}{4\pi}\log R(s_j).            \tag{2}
$$
For the infinite sum, periodize $e^{-4t}F_k(t)$. This gives a
continuous periodic function by the preceding bound. Its Fourier
coefficients are $s_j^k\log R(s_j)/P$ by Fourier inversion, since the
transform and its inverse are both integrable. These coefficients are
absolutely summable. Pair positive and negative frequencies and multiply
the Fourier series by $e^{4t}$. All negative translates in the
periodization vanish, while the positive translates cost at most
$$
     \sum_{\ell\ge1} e^{-4\ell P} 2000 e^{t+\ell P}
                   \le \frac{2000\cdot5}{e^{37}-1}<10^{-12}.
$$
For the tail $j>2048$ put $y=j/2$. In (1) we can multiply by
$|s|^k\le4y^2$ and use that $y^2 e^{-2y^{2/3}/3}$ decreases for
$y\ge1024$. Bounding by the integral from 1024 to infinity and
using $v=y^{2/3}$ as before gives at most
$$
         30e^6\int_{100}^\infty v^4 e^{-2v/3}\,dv<10^{-16}.
$$
The factor $1/(2\pi)$ absorbs the factor two for grid spacing.
The rational comparisons in the program use $2.718<e<2.72$.

## 3. Finite interval computation

The [program](bromwich.py) uses disks $(x,y,r)$, meaning
$|S w-x-iy|\le r$ with $S=10^{28}$. An upper bound for $S|w|$
uses the integer square root of $x^2+y^2$ plus $1+r$. For
multiplication the radius is rounded up from the sum of the two
products of a radius and an upper modulus of the other factor in
ordinary units, plus two units for rounding the two coordinates.
The same rounding allowance suffices for rational scalar multiplication.

* The first six Airy roots use the rational sign brackets of radius
  $10^{-10}$ in the profile estimates. The remaining ones through
  72 use the phase estimate there, rounding cube roots by integer
  comparison. For $j\ge73$, $g_j\ge2j^{2/3}-1.87$ by
  $v_j\ge(j-1/4)\pi$. Thus at $\Re z\ge b$ with $b=1$ or $5/2$
  the tail is at most
  $$
     \frac32 e^{1.87b}\int_{17}^\infty v e^{-2bv}\,dv .
  $$
  Here $72^{2/3}>17$. The two bounds are respectively below
  $10^{-11}$ and $1/S$. Using the first and the Taylor lower
  polynomials of degree 20 for $e^{g_j}$ verifies the sum bound
  before (1). The second applies at all $s_j$.
* To enclose $z=s_j^{2/3}$ the code starts with a floating seed and
  takes two exact-integer Newton updates with rounding. It checks
  that the resulting center $w$ satisfies $\Re w>2$ and
  $|w^3-s_j^2|<10^{-20}$. On the circle $|\xi|=10^{-20}$ the
  linear term $3w^2\xi$ dominates the remaining terms of
  $(w+\xi)^3-s_j^2$, so the disk contains a root. For $j>0$
  the disk lies strictly in the first quadrant, selecting the
  principal root since $\Im s_j^2>0$. For $j=0$ it intersects only
  the positive root among the three. The program checks $\Re z\ge5/2$.
* In evaluating $\log R$ at these nodes, an exponential with
  $\Re(g_j z)>64$ can be replaced by the zero disk of radius $2/S$.
  Other exponential arguments have checked modulus below 128.
  Divide by 256, use the Taylor series through degree 31 with
  tail at most $2/(2^{32}32!)<1/S$, then square eight times.
  For $u=R-1$ the program checks $|u|<1/16$. Summing the logarithm
  through degree 25 leaves a tail below $2/16^{26}<1/S$.
* For a cell $[a,b]$ in the $t$ variable let $t_0$ be its midpoint,
  $\delta=(b-a)/2$. Write $T_j$ for the finite sum in (2) with $k=j$.
  The program encloses $T_j(t_0)$ for $0\le j\le4$ and uses the bound
  $$
     |F_k(t)-T_k(t_0)|\le10^{-10}+
         \sum_{j=k+1}^4 |T_j(t_0)|\frac{\delta^{j-k}}{(j-k)!}
        +\frac{\delta^{5-k}}{(5-k)!} e^{4b}
          \sum_{j=0}^{2048}|c_j s_j^5|.
  $$
  This is Taylor's theorem applied to the finite sum alone.

Writing $l=0.67501629$, $r=0.67501630$, bisection gives 49 cells
showing $F_1>0$ from $1/2$ through $l$, $F_2<0$ from $l$ through
$r$, and $F_1<0$ from $r$ through $3/2$. The enclosure of $F_0$
on the whole cell $[l,r]$ gives the constants above. As a negative
control, retaining only frequency zero gives the opposite sign for
$F_1$ at $t=0.8$.
