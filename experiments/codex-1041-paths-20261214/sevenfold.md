# A sevenfold lift through a double critical point

Every admissible odd degree $m\ge7$ for
[Erdős problem 1041](https://www.erdosproblems.com/1041)
gives an admissible degree $7m$. In particular the
[degree-seven pattern](seven.md) gives all degrees $7^j$,
$j\ge1$. This multiplier can be interleaved in any order with
the nine odd multipliers of [the earlier list](near.md).
The optional final eightfold lift remains available.

Here the input is the sparse pattern $P$ in the
[fivefold argument](lift.md), with the angle and slit-radius
bounds of [multipliers.md](multipliers.md), [near.md](near.md)
or [interval.md](interval.md). These are strict open conditions.
The same bounds at the new degree will follow. Thus the reciprocal
construction gives monic polynomials arbitrarily close to $z^{7m}-1$
with all zeros simple and in the open unit disc. In the open unit
lemniscate, every path or connected set joining two distinct zeros
has length or one-dimensional Hausdorff measure greater than two.

We let a double critical point split under perturbation. There
are three possible tangent directions for keeping the real parts
of the split values equal. A skew-symmetric inverse Fourier operator
lets us make this choice explicitly at every point. All but three
take the same direction. The other three control the sign of the
central critical-value sum.

The only arithmetic replay needed for the new constants is

~~~sh
python3 -IB sevenfold.py
~~~

Keep [multipliers.py](multipliers.py) in the same directory for its
interval arithmetic. The checks use Python 3.9+ and the standard library.

## 1. The outer polynomial and the local equation

Take a real polynomial $F(T)=T^7+f_3T^3+f_2T^2+gT$ with
$g<0$. Its derivative has simple roots $r,s,x+i,x-i$ and a double
root $d$, where $r<0<s<d$. The critical values are real and
$K=d^3 F'''(d)>0$. Approximate data in the order
$g,f_2,f_3,r,s,x,d$ are
$$
 (-.68242037,2.08897844,-1.98896972,-1.10192028,
 .25767300,-.15676557,.57888921).
$$
Section 5 certifies the exact data. Put $\ell=(m-1)/2$,
$V=e^{i\pi/(14m)}$. We will use the monic polynomial $P_B$ given by
$$
 P_B(Vz)=Q_B(z)=iF(z^m)+B(z),\qquad
 B(z)=\sum_{k=1}^{3m+\ell} B_k z^k,\qquad \Im B_m=0.
$$
Write $x_k=B_k$ for $1\le k\le\ell$. These coefficients are free.
We want a common real part $h$ at the $6m$ outer critical points,
with multiplicities.

At $z_j=d^{1/m}\exp(2\pi i j/m)$, use $z=z_j e^{u/m}$ and write
$\Psi(u)=Q_B(z)$. At $B=0$, the nonconstant expansion starts with
$iKu^3/6$. Near this point there are two critical points $a\pm b$
in the $u$ chart. Their mean $a$ and squared half-difference $b^2$
are analytic in the coefficients, by contour integration of the
first two power sums against $\Psi''/\Psi'$. Write
$$
 \Psi'(u)=((u-a)^2-b^2)J(u,B),\qquad J(0,0)=iK/2.
$$
The quotient is analytic also in $B$, by Cauchy integration of the
quotient on a fixed small circle. The mean of the two critical values
is analytic, with differential $B(z_j)$. Their difference is
$$
 \Delta=b^3 I,\qquad I=\int_{-1}^1 (t^2-1)J(a+bt,B)\,dt,
 \qquad I_0=-2iK/3.
$$
The integral is analytic in $B$ by evenness in $b$. Define
$$
 D_j=-\frac{iK}{2}b^2(I/I_0)^{2/3}
$$
using the branch equal to one at the origin. Evaluating $\Psi'(0)$
shows that the differential of $D_j$ is $z_jB'(z_j)/m$. Exactly,
$$
 \Delta^2=\frac{32i}{9K}D_j^3 .
$$
Write $D_j=X_j+iY_j$, with $X_j,Y_j$ real. With $\kappa=1/\sqrt3$,
any of the following three rays gives $\Delta^2\le0$, hence equal
real parts of the split values.
$$
 X_j=0,\ Y_j<0,\qquad
 X_j>0,\ Y_j=\kappa X_j,\qquad
 X_j<0,\ Y_j=-\kappa X_j.                                   \tag{1}
$$

## 2. Solving the level equations

First regard $Y=(Y_j)$ as prescribed. At each of the $m$ copies of
the five distinct critical points of $F$, impose real part $h$ of
the critical value, using the mean at $d$. Also impose $\Im D_j=Y_j$.
There are $6m$ real equations in the coefficients above degree $\ell$
with $\Im B_m=0$, and $h$. Their linearization works as follows.

The average on each orbit involves just $B_m,B_{2m},B_{3m},h$.
The value rows are the real parts of $\sum_{a=1}^3 B_{am}T^a-h$
at $T=r,s,x+i,x-i,d$. The slope row is
$\Im\sum_{a=1}^3 a B_{am}d^a$. The matrix is invertible by
Section 5. Adding and subtracting the conjugate-point rows shows
that the three real parts and $h$ vanish to first order, hence
$X$ has mean zero to first order.

Use $\hat Y_k=m^{-1}\sum_j Y_j e^{-2\pi i jk/m}$, and likewise for
$X$. In each positive mode $1\le k\le\ell$, put $p=k/m$,
$H_T=|T|^{-2p}$. Unknowns are
$$
 U_a=B_{am+k},\qquad W_a=\overline{B_{am-k}},\qquad a=1,2,3.
$$
All formulas for the rest of this section giving linear responses
refer to the differential at zero. As in the earlier
[multiplier proof](multipliers.md), after division by $z^k/2$
the five value rows have entries
$$
                      ((T^a)_a,(H_T\bar T^a)_a).
$$
Replace the conjugate pair by real and imaginary rows of its upper
member, meaning half the sum and $1/(2i)$ times the difference.
This is an invertible row operation even for complex unknowns.
Write $A$ for the resulting five rows in the order $r,s$, real and
imaginary at $x+i$, then $d$. Their right side is $-x_k e$ with
$e=(1,1,1,0,1)^{\mathsf T}$. The real and imaginary slopes use
$$
 R=(((a+p)d^a)_a,((a-p)H_d d^a)_a),\qquad
 J=(((a+p)d^a)_a,(-(a-p)H_d d^a)_a).
$$
Indeed for $w=(U_1,U_2,U_3,W_1,W_2,W_3)^{\mathsf T}$ they give
$$
 Rw+p x_k=2d^{-p}\hat X_k,\qquad
 Jw+p x_k=2i d^{-p}\hat Y_k.
$$
Introduce four real determinants
$$
 D_R=\det\begin{pmatrix}A\\R\end{pmatrix},\qquad D_J=\det\begin{pmatrix}A\\J\end{pmatrix},\qquad
 D_*=\det\begin{pmatrix}A&e\\ R&p\\ J&p\end{pmatrix},\qquad
 D_W=\det(A\text{ with column 4 deleted}).
$$
Section 5 shows all four are nonzero for $0<p\le1/2$ and
$H(p)=D_R/D_J$ satisfies
$$
                     .48p < H(p)<.54p .                         \tag{2}
$$
By Cramer's rule
$$
 \hat X_k=iH(p)\hat Y_k+\tfrac12 b_p x_k,\qquad
 W_1=t_p x_k+2i d^{-p}(D_W/D_J)\hat Y_k,
 \qquad b_p=-d^p D_*/D_J,
 \tag{3}
$$
where $t_p$ is real. Thus the linear response of $X$ to $Y$ is a
real skew-symmetric operator $L$, of symbol $iH(p)$ on positive
modes, conjugate on negative modes and zero at the mean.

The implicit function theorem now gives analytic $B,h,X$ for small
prescribed $(x_k),Y$. We still have to choose $Y$ so all the
pairs split with the required
equality of real parts.

## 3. Choosing the three sites

Work first in the linearization with $x_\ell$ the only nonzero low
coefficient. By (3),
$$
 X=u+LY,\qquad u_j=b_p\Re(x_\ell e^{2\pi i j\ell/m}),\qquad p=\ell/m.
$$
Let $K$ in this section denote the inverse of $L$ on the mean-zero
subspace, extended by zero on constants. It is convolution with
the real sequence
$$
 K_j=\frac2m\sum_{k=1}^{\ell}
       \frac{\sin(2\pi jk/m)}{H(k/m)}.
$$
Thus the equation for the real vectors $X,Y$ is equivalent to
$$
         \sum_j X_j=0,\qquad Y_j=M+v_j+\sum_i K_{j-i}X_i,
         \qquad v=-Ku,                                         \tag{4}
$$
where $M$ is an unknown constant. Set $A=K_1$, $B=K_2$,
$D=2A-B$. We give the estimates needed below in Section 5.

The vector $v$ is a pure harmonic of frequency $\ell$, coprime to
$m$. Assume it has a unique maximum, which holds away from finitely
many rays in the $x_\ell$-plane. After cyclic reindexing and positive
scaling we have
$$
 v_j=(-1)^j\cos(\theta-jh_0),\qquad
 h_0=\pi/m,\qquad -h_0<\theta<h_0.
$$
Prescribe $X_j=0$ except at $0,1,2$, with
$$
 (X_0,X_1,X_2)=(a,b,-a-b),\qquad
 (Y_0,Y_1,Y_2)=\kappa(a,b,a+b).
$$
The latter three equations in (4) give
$$
 a=\frac{v_2-v_1}{D+\kappa},\qquad
 b=\frac{v_0-v_2}{D-\kappa},\qquad
 M=-v_0-(B-\kappa)a+(A-B)b.                                  \tag{5}
$$
Indeed the three convolution entries are $B a+(B-A)b$,
$2A a+A b$ and $B a+A b$. As $D>6.5$ and
$0<3h_0<\pi/2$, both $a,b$ are positive.

For $j=3,\ldots,m-1$ define
$$
 C_j=B-K_j+K_{j-2},\qquad W_j=A-B+K_{j-1}-K_{j-2}.
$$
We must check
$$
 Y_j=v_j-v_0-(C_j-\kappa)a+W_j b<0 .
$$
We have $v_j\le v_0$, and
$$
 \frac b a\le
 \frac{D+\kappa}{D-\kappa}\,
 \frac{\cos h_0-\cos(3h_0)}{\cos(3h_0)+\cos(2h_0)} .
$$
Indeed $v_0-v_2=2\sin(h_0-\theta)\sin h_0$ and
$v_2-v_1\ge\cos(3h_0)+\cos(2h_0)$.
For $m=7,9$, Section 5 gives $D>9,C_j>5,W_j<4$ and the displayed
ratio is less than one. For all odd $m\ge11$ we have
$D>6.5,C_j>3.75,W_j<10.3$ and the ratio is below $.26$.
The two numerical comparisons follow by using $h_0<.449,.286$,
respectively, in the increasing ratio of trigonometric factors.
Use $2\sin(2h_0)\sin h_0$ in its numerator and the Taylor bounds
through degrees five for sine and six for cosine.
These bounds give strict negativity in both ranges.

Thus all sites satisfy (1) and
$$
                      \langle X,Y\rangle=-2\kappa a b <0.
$$
We can also get the opposite sign **for the same input**. First
apply this construction with $v_j$ replaced by $v_{-j}$. Then
reflect back, sending $X_j$ to $-X_{-j}$ and $Y_j$ to $Y_{-j}$.
Since $K$ is odd, (4) holds for the original $v$, and the inner
product changes sign.

For either prescription, the equations defining the lines in (1)
have nonsingular differential in $Y$ when combined with Section 2.
Indeed for zero input the homogeneous system is (4) with $v=0$,
and (5) gives $a=b=M=0$. Reflection covers the second prescription.
Consequently the implicit function theorem gives analytic solutions
of the line equations for small low coefficients. Along any approach
with normalized leading low coefficient $x_\ell$ as above and
other low coefficients of smaller order, the strict ray signs
persist by the differential calculation. In particular all split
critical points are simple.

## 4. The sign and the lift

For the admissible input $P(z)=z^m+\sum_{k=1}^{\ell}a_k z^k$, take
$$
 B_0=|g|^{-1/m}e^{i\pi/(2m)},\qquad
 y_k=B_0^{-k}a_k,\qquad x_k=\tau^{m-k}y_k
$$
for $\tau>0$ small. Here $B_0$ denotes a scale factor. Write $p=\ell/m$, $\delta=\tau^{m-\ell}$.
Perturb the input arbitrarily slightly within the admissible open set
so $y_\ell$ avoids the exceptional rays in Section 3. Then
$X/\delta,Y/\delta$ converge to the linear solution $X^*,Y^*$
for input $x_\ell=y_\ell$ with the chosen prescription, since
$x_k=o(\delta)$ for $k<\ell$. Write $A_*$ for the coefficientwise
limit of $B/\delta$.

Let $S_c$ denote the sum of the real parts of the $m-1$ central
critical values. The [residue formula](multipliers.md), Section 3,
expanded in the coefficients of $B$, has no linear term, so
$$
 \lim_{\tau\to0}\frac{S_c}{\delta^2}
 =\Re\operatorname{Res}_{z=0}\frac{-A_*'(z)^2}{2 Q_0'(z)}
 =\frac{\ell(m-\ell)}{m g}\Re\left(
         i y_\ell [z^{m-\ell}]A_*\right).
$$
Only the powers $\ell,m-\ell$ can contribute, since the low part
of $A_*$ is $y_\ell z^\ell$. Formula (3) for the conjugate of
the second coefficient gives
$$
 \lim_{\tau\to0} S_c/\delta^2
 =\frac{2\ell(m-\ell)d^{-p}D_W}{m g D_J}
      \Re(y_\ell\overline{\hat Y^*_\ell}).
$$
The factor depending on the input satisfies
$$
 m b_p\Re(y_\ell\overline{\hat Y^*_\ell})
   =\langle X^*,Y^*\rangle
$$
by skew-symmetry. Since $b_p,D_W,D_J$ are nonzero, Section 3 lets
us choose the sign making $S_c>0$ for sufficiently small $\tau$.
All critical values sum to zero by Newton's identities, as in
[multipliers.md](multipliers.md). Thus every outer critical level
is $h=-S_c/(6m)<0$.

Now $\tau^{-m}P_B(\tau V B_0 z)\to P(z)$ coefficientwise, since
$ig B_0^m=1$ and each dependent coefficient is $O(\delta)$ multiplying
a power at least $\ell+1$. The unique positive central critical point,
the signs of the others and the slit-circle inequalities persist.
The outward continuation in Section 5 of [multipliers.md](multipliers.md)
uses only reality of $F$ and its critical values. It applies here,
including the relative rotation bound $\pi/(2m)+o(1)$. The same
projection estimates preserve each stated angle budget since $7\ge5$.
This completes the lift.

## 5. Interval checks and inverse kernel bounds

[sevenfold.py](sevenfold.py) uses the $2^{-100}$ mesh arithmetic of
[multipliers.py](multipliers.py). The exact unknowns in Section 1
lie within $10^{-12}$ of the seven entries of `CENTER` divided by
$10^{14}$. Use the seven real equations
$$
 F'(r)=F'(s)=0,\quad F'(x+i)=0,\quad \Im F(x+i)=0,\quad
 F'(d)=F''(d)=0.
$$
At the indicated center evaluate the residual vector. Interval
elimination on the Jacobian over the box of radius $10^{-11}$
shows invertibility and corrections smaller than $10^{-12}$ for
every enclosed matrix. The argument with the segment-averaged
Jacobian and Brouwer's theorem in [multipliers.md](multipliers.md),
Section 1, gives an exact solution in the enclosure. The code checks
the required signs, distinctness and invertible average matrix.

For the four determinants, expand by permutations and group according
to the rows choosing a $W$ column. Such rows contribute a factor
$\exp(-p\log|T|^2)$. Each product before grouping is
$P(p)e^{\lambda p}$ with $|\lambda|<7$, $\deg P\le2$, and sum of
absolute coefficients at most $4\cdot8^7$. These bounds use at most
two affine slope entries, all scalar coefficients of entries bounded
by eight, and the checked sum of absolute logarithms. The logarithms
use the interval series in the earlier replay.

At $p=0$ the $U,W$ columns agree on all but the imaginary value
row and the $J$ row, if present. Hence $D_R$ has rank at most four
in its six-by-six matrix and vanishes to order at least two.
$D_J,D_*,D_W$ all vanish at least once by the same column count
(with one further input column in $D_*$). Therefore the script
divides by those powers of $p$, in particular
evaluating $H(p)/p=(D_R/p^2)/(D_J/p)$ continuously up to zero.
Use Taylor expansion of each determinant through degree 50.
Even after division by $p^3$, for $0<p\le1/2$ the omitted terms
are bounded by
$$
 8\cdot 7!\cdot 4\cdot8^7\cdot2(7/2)^{49}/49!<10^{-12}.
$$
Indeed the omitted exponential powers start no earlier than 49
and the tail is geometric with ratio below $1/2$.

On each of 512 equal intervals covering $[0,1/2]$, interval Horner
evaluation proves nonvanishing of the four normalized determinants
and (2), with the Taylor errors included. It also verifies
$$
 \left|Z(t)-\left(\frac{59}4+\frac{23}2\cos t-2\cos(2t)\right)\right|<2,
 \qquad Z(t)=\frac{2\sin t}{H(p)},\qquad t=2\pi p,              \tag{6}
$$
using $Z(t)=4\pi(\sin t/t)/(H(p)/p)$ at and near zero.
Here $3.1415926535<\pi<3.1415926536$ follows for instance from
$\pi=16\arctan(1/5)-4\arctan(1/239)$ and the alternating series
through exponent 19. For cosine and $\sin t/t$, the Taylor error
after degree 40 on $|t|\le4$ is at most $2\cdot4^{42}/42!<10^{-23}$.
For $m=7,9$ the code also computes $K_j$ directly with these
series, reducing angles modulo $2\pi$, and checks the stronger
bounds $D>9,C_j>5,W_j<4$. The floating-point approximations printed
by the script do not enter comparisons.

For general odd $m\ge7$ let brackets denote the average over
$t=2\pi k/m$, $-\ell\le k\le\ell$. Extend $Z$ evenly and use
the continuous value at zero. Then
$$
 D=\langle Z(t)(1-\cos t)\rangle,\qquad
 C_j=\langle Z(t)(\cos t-\cos((j-1)t))\rangle .
$$
These identities follow by expanding the sines in $K_j$.
In (6) the approximating polynomial gives $9$ for $D$ and at
least $5.75$ for $C_j$, since $2\le j-1\le m-2$.
The respective root mean squares of the factors multiplying $Z$
are $\sqrt{3/2}$ and one, by discrete orthogonality. Thus $D>6.5$
and $C_j>3.75$.

Finally write $U(t)=2\sin(t/2)/H(p)$ with the same extensions.
The identity
$$
 W_j=\langle U(t)(\cos((j-3/2)t)-\cos(3t/2))\rangle
$$
allows us to subtract $15\cos(t/2)$ from $U(t)$ by orthogonality.
For $0\le z=t/2\le\pi/2$, (2) bounds $U(t)$ between
$(2\pi/.54)\sin z/z$ and $(2\pi/.48)\sin z/z$. The function
$\sin z/z-\cos z$ increases from zero to $2/\pi$ on this interval,
by integrating $\cos(rz)-\cos z$ over $0\le r\le1$. Thus
$|U(t)-15\cos(t/2)|\le4/.48$.
The root mean square of the cosine difference is at most $\sqrt{3/2}$.
Indeed the half-integer frequencies give integer frequencies after
taking products. The first cosine has mean square at most one,
the second $1/2$, and the cross term has nonnegative average.
Cauchy–Schwarz gives $W_j<10.3$ as needed.
