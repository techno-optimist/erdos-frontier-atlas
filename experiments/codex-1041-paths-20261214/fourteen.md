# An iterable even multiplier for Erdős problem 1041

**Claim.** Let $m$ support an admissible pattern as in
[sevenfold.md](sevenfold.md). Assume $m$ is odd and at least seven,
or $m$ is even and at least fourteen with zero middle coefficient.
There is an admissible pattern in degree $14m$ with zero middle
coefficient. In particular, this step can be repeated indefinitely.

Together with the [earlier odd multipliers](near.md), their
[even-input version](neutral.md) and the [sevenfold lift](sevenfold.md)
including [even inputs](evenseven.md), we obtain counterexamples to
[Erdős problem 1041](https://www.erdosproblems.com/1041) in every degree
$$
             m\,14^a\,L\,8^b,\qquad
             a\ge0,\quad b\in\{0,1\},
$$
where $L$ is any product, including repetitions, of
$5,7,9,11,13,15,17,19,21,23$. The empty product is allowed.
For example, one may take $m=7$ or $9$. The last eightfold step, if
used, need not preserve the zero middle coefficient.
The reciprocal completion in the previous arguments supplies monic
polynomials arbitrarily close to $z^N-1$ in each such degree $N$,
with all roots simple and in the open unit disc. Any path or
connected set inside the open unit lemniscate joining distinct
roots has length or one-dimensional Hausdorff measure greater than
two.

For fixed $m$ this family has order $(\log X)^9$ distinct degrees
up to $X$. The bases $5,7,9,11,13,17,19,23,14$ are multiplicatively
independent by unique factorization. Taking all nine exponents up
to a sufficiently small constant times $\log X$ gives the lower
bound. Only nine primes occur in the multipliers, giving the upper
bound. This still has density zero.

The arithmetic replay is

~~~sh
python3 -IB fourteen.py
~~~

It uses Python 3.9+ and the standard library. Keep
[multipliers.py](multipliers.py), [sevenfold.py](sevenfold.py)
and [evenseven.py](evenseven.py) in the same directory. The checks
are independent of the input degree.

## 1. Outer levels with one free middle coefficient

We use the splitting of double critical points from
[sevenfold.md](sevenfold.md), Sections 1 and 2. This time an
additional coefficient must eventually vanish to allow iteration.
The key is that we can control its ratio to the outer level, then
force it to zero by a small change of individual levels.

Take a real
$$
 F(T)=T^{14}+\sum_{j=1}^{6} f_j T^j,\qquad f_6=2.42,\quad g=f_1>0.
$$
Its derivative has three simple real roots $r<0<s<t$, four simple
conjugate pairs with upper members $z_1,\dots,z_4$, and one double
root $d$ with $0<d<s$ and $F'''(d)>0$. All critical values are
real. Section 6 gives exact enclosures. In particular $d$ is about
$.1512$. Throughout, list the eight point groups in the order
$$
                 r,s,t,z_1,z_2,z_3,z_4,d .                    \tag{1}
$$
Their multiplicities are $1,1,1,2,2,2,2,2$.

With $V=e^{i\pi/(28m)}$ use
$$
 P_B(Vz)=Q_B(z)=iF(z^m)+\sum_{j=1}^{7m} B_j z^j,\qquad
 \Im B_m=0,\qquad B_{7m}=M\in\mathbb R .
$$
Thus $P_B$ is monic. We will set $M=0$ after solving for it.
Let $\ell=\lfloor(m-1)/2\rfloor$ and prescribe $B_k=x_k$ for
$1\le k\le\ell$. If $m$ is even impose $\Im B_{m/2}=0$.

Start by imposing the common real level $h$ at the $13m$ outer
critical points. At each copy $d^{1/m}e^{2\pi i j/m}$ of the double
point, first use the mean real level and prescribe $Y_j$ for
the imaginary part of the analytic coordinate $D_j=X_j+iY_j$ in
Section 1 of [sevenfold.md](sevenfold.md). Its differential is
$zB'(z)/m$ there, with $B(z)=\sum B_j z^j$. The squared difference
of the two values is $32iD_j^3/(9d^3 F'''(d))$. Thus the levels
coincide if each site satisfies
$$
    X_j=0,\quad Y_j\le0
    \qquad\text{or}\qquad
    Y_j=\kappa|X_j|,\qquad \kappa=1/\sqrt3.                   \tag{2}
$$

The $13m$ equations with $Y$ prescribed determine the high
coefficients and $h$ locally by the implicit function theorem.
Here are the differential systems. Critical values have differential
$B(z)$, also for the mean of a splitting pair.

* The real mean unknowns $\Re B_m,\ldots,\Re B_{7m},h$ use the
  invertible matrix $G$ with rows
  $((\Re T^j)_{j=1}^7,-1)$ in order (1). The imaginary mean
  unknowns $\Im B_{jm}$ for $2\le j\le6$ use the four conjugate
  differences and the mean imaginary slope at $d$. As in the
  sevenfold case, all real mean unknowns and the mean of $X$
  vanish in the first variation.
* If $m$ is even, write $u_j=B_{jm+m/2}$ for $0\le j\le6$.
  Use the alternating-mode argument of [evenseven.md](evenseven.md),
  Section 1, with rows $\Re(\sqrt T\sum u_j T^j)=0$.
  The real parts use the three positive points and four conjugate
  sums. The imaginary parts for $1\le j\le6$ use the negative point,
  four conjugate differences and the imaginary slope at $d$.
  The real parts vanish in the first variation, so $B_{m/2}$
  and the alternating component of $X$ have no linear term.
* The other modes are described below. All invertibility tests
  are proved in Sections 6 and 7.

## 2. Nonconstant Fourier modes and the choice of rays

For $1\le k\le\ell$ put $p=k/m$, $H_T=|T|^{-2p}$.
Use the complex unknown vector
$$
 w=((B_{jm+k})_{j=1}^6,(\overline{B_{jm-k}})_{j=1}^7)^{\mathsf T}.
$$
As in Section 2 of [sevenfold.md](sevenfold.md) the value rows are
$((T^j)_{j=1}^6,(H_T\bar T^j)_{j=1}^7)$. Call the resulting matrix
$A$ after taking the eight real rows in (1), then the four imaginary
rows at the upper points. This operation takes the half sum and
the difference divided by $2i$ at conjugate points. The right side
is $-x_k e$, where $e$ has eight ones followed by four zeros.
Use the two slope rows
$$
 R=(((j+p)d^j)_{j=1}^6,((j-p)H_d d^j)_{j=1}^7),\qquad
 J=(((j+p)d^j)_{j=1}^6,(-(j-p)H_d d^j)_{j=1}^7).
$$
Write $D_R,D_J$ for the determinants obtained by appending the
respective row to $A$. Use the real vectors $r_p,s_p$ satisfying
$$
 A r_p=-e,\quad J r_p=-p,\qquad A s_p=0,\quad J s_p=1.
$$
With $\hat Y_k=m^{-1}\sum_j Y_j e^{-2\pi i jk/m}$, the first
variation is
$$
 w=x_k r_p+2i d^{-p}\hat Y_k s_p,\qquad
 \hat X_k=iH(p)\hat Y_k+\tfrac12 b_p x_k,
 \quad H(p)=D_R/D_J,\quad b_p=d^p(p+Rr_p).                    \tag{3}
$$
Here $H=Rs_p$ by Cramer's rule. We will use the following bounds.
$$
 \begin{aligned}
 &D_J(p)>0 &&(0<p\le1/2),\\
 &H(p)>0 &&(0<p<1/2),\\
 &b_p\ne0 &&(0<p\le1/14\quad\text{or}\quad3/7\le p<1/2).
 \end{aligned}                                                 \tag{4}
$$
The last bound deliberately omits the intervening interval.

Thus in the linearization $X=u+LY$ with $\hat u_k=b_p x_k/2$
and $L$ skew-symmetric of symbol $iH(p)$ on positive modes, conjugate
on negative modes and zero on the mean and any alternating mode.
For the leading input $x_\ell$ we have $p=\ell/m\ge3/7$.
We can choose the rays in (2) to obtain either sign of
$\langle X,Y\rangle$ at this leading order. Here and below the
input phase avoids finitely many exceptional rays, by an arbitrarily
small perturbation within the admissible open set.

For odd $m$ use the three sites of Section 3 in
[sevenfold.md](sevenfold.md). For even $m$ use the three even sites
and one odd site of Sections 2 and 3 in [evenseven.md](evenseven.md).
The required kernel inequalities for the present $H$ are checked
in Section 5 below. The linear equations for each prescription are
the same and nonsingular for the same reason. In either parity, the
nonzero entries of $X$ at leading order are $a,b,-a-b$ with $a,b>0$,
or their negatives after reflection. Their contribution to
$\langle X,Y\rangle$ is $-2\kappa ab$ or its opposite.

Here is a detail about the extra site in even degree. In the
notation $v=-L^{-1}u$ on the subspace of zero sums on both parity
classes, breaking possible ties at the odd maximum only requires
the two modes $1,m/2-1$ and their conjugates. Indeed one can vary
$v$ by $(1-(-1)^j)\Re(c e^{2\pi i j/m})$ with arbitrary complex $c$,
using (4). This keeps the even entries fixed and separates any two
odd entries. Thus the same finite union of proper linear subspaces
can be avoided as in Section 3 of [evenseven.md](evenseven.md).

## 3. The two quadratic terms

Let the admissible polynomial have low coefficients $a_k$ and put
$$
 B_0=g^{-1/m}e^{-i\pi/(2m)},\qquad
 x_k=\tau^{m-k}B_0^{-k}a_k,\qquad \delta=\tau^{m-\ell}.
$$
We use $B_0$ for a scale factor. As $\tau\downarrow0$, write
$\xi=B_0^{-\ell}a_\ell$, $Y^*=\lim Y/\delta$,
$X^*=\lim X/\delta$ for the selected prescription, and
$$
 p=\ell/m,\qquad \zeta=2d^{-p}\widehat{Y^*}_\ell .
$$
Both mean outputs $M,h$ have zero differential in $(x,Y)$.
Their quadratic terms can therefore be evaluated using just this
limiting first variation. In particular the smaller-order inputs
and the possible $O(\delta^2)$ correction at the extra odd site
do not affect them.

We give the formulas for two real functions $m_2(p),h_2(p)$ such
that for equal outer levels
$$
   (M,h)=\delta^2\Re(\xi\bar\zeta)\,(m_2(p),h_2(p))+o(\delta^2).
                                                               \tag{5}
$$
Split $r_p,s_p$ into blocks of length six and seven, interpreted as
coefficients of $U_r,W_r$ and $U_s,W_s$ in positive powers of $T$.
Add the constant one to $U_r$ alone. The terms of the first variation
in modes $\pm\ell$ are
$$
  z^\ell(\xi U_r+i\zeta U_s)+
  z^{-\ell}(\bar\xi W_r-i\bar\zeta W_s),\qquad T=z^m .
$$
For $a=1,2$ let
$$
 L_{a,r}=(T\partial_T+p)^a U_r,\qquad
 N_{a,r}=(T\partial_T-p)^a W_r,
$$
and similarly for $s$. Define
$$
 C_{ab}=L_{a,r}N_{b,s}-L_{a,s}N_{b,r}.
$$
At each simple $T$ in (1) set $K=T^2 F''(T)$ and
$$
 E_T=\Re(C_{11}/K).
$$
At $d$ put $K=d^3 F'''(d)$, $J_4=6K+d^4 F''''(d)$ and
$$
 E_d=\Re\left(\frac{C_{12}+C_{21}}{K}
                     -\frac{J_4 C_{11}}{3K^2}\right).
$$
Then $m_2,h_2$ are the last two entries of $G^{-1}(-E)$.

To check this calculation, work in $z\mapsto z e^{u/m}$.
Write $A_j$ for the $j$th derivative at $u=0$ of the polynomial
first variation. Apart from the direct second variation in the
coefficients, the quadratic change of a simple critical value is
$iA_1^2/(2K)$. At $d$, the corresponding change in the **mean**
of the two split values is
$$
            i A_1 A_2/K-i J_4 A_1^2/(6K^2).
$$
Indeed the leading displacements satisfy $u^2=2i\delta A_1/K$
to first order in $\delta$. The next displacement cancels out of
the critical value by stationarity. The two remaining terms come
from $\delta A_2 u^2/2$ and $iJ_4 u^4/24$. This computation holds
also at zero first slope by continuity of the analytic mean.

Averaging over each orbit keeps only opposite modes in a product.
For example the product of the two first-derivative factors in
modes $\ell,-\ell$ is
$$
 |\xi|^2 L_{1,r}N_{1,r}+|\zeta|^2 L_{1,s}N_{1,s}
 -i\xi\bar\zeta L_{1,r}N_{1,s}
 +i\zeta\bar\xi L_{1,s}N_{1,r}.
$$
The first two terms disappear on taking the real part after
multiplication by $i/K$ and averaging conjugate points. The two
cross terms give exactly $E_T\Re(\xi\bar\zeta)$. The same expansion
with second derivatives gives $E_d$. All other nonconstant modes
have only the $s$ contribution in (3). The mean and alternating modes
have purely imaginary coefficients. Their direct quadratic effects
therefore disappear by the same conjugate average. This proves (5).
As a check, the critical-value residue formula also gives
$h_2=-p(1-p)(s_p)_7/(13g)$, with one-based indices, because the
real parts of all critical values sum to zero when $M$ is real.

Section 7 proves
$$
        h_2(p)>0,\qquad |m_2(p)|<30 h_2(p)
                  \quad(3/7\le p<1/2).                        \tag{6}
$$
By (3) and skew-symmetry,
$$
 \langle X^*,Y^*\rangle
    =m b_p\Re(\xi\overline{\widehat{Y^*}_\ell})
    =m b_p d^p\Re(\xi\bar\zeta)/2 .
$$
Since we can choose either sign, we can arrange $h<0$ with
$|h|$ of order $\delta^2$.

## 4. Making the middle coefficient vanish

Let $h_0,M_0$ denote the outputs just obtained with equal levels.
Allow new levels $h+\lambda\sigma_j$ at the eight groups, using
the same shift at the two members of each conjugate pair and at
the two split points above $d$. Take $\sigma_j=-1$ everywhere,
adding $13$ at $s$ for the first choice of shifts, or adding
$13/2$ at $d$ for the second. The weighted sum is zero.
The linear response of $(M,h)$ is given by the last two coordinates
of $G^{-1}\sigma$. The response of $h$ is zero by the zero total
first variation of the real critical values. The responses of $M$
are respectively less than $-250$ and greater than $200$.

Let $\lambda$ run from zero to $h_0/5$ in each construction.
Both start at the equal-level solution. The implicit equations
for the rays and levels still apply with the extra parameter.
For even $m$, the first odd-site gaps are at least a constant
times $\tau^{m-1}$ as in [evenseven.md](evenseven.md). Since
$|\lambda|=O(\delta^2)=o(\tau^{m-1})$, the same odd site can be
used throughout. Its scalar equation $t=\kappa|X_{j_*}|$ is still
contractive with $t=O(\delta^2)$, continuously in $\lambda$, because
the linear response to $x,t$ is zero and the shift contributes
$O(|\lambda|)$. Other signs persist by strict leading inequalities.

Consequently $h=h_0+o(|h_0|)$ and $M=M_0+\lambda R+o(|h_0|)$
uniformly, with the indicated response $R$. Indeed $M,h$ have
zero differential in $x,Y$, and the leading $x,Y$ are unchanged.
Every level stays negative since $\sigma_j\ge-1$.
By (5) and (6) the two endpoint ratios $M/h_0$ have opposite
signs. Joining the two parameter intervals at zero therefore
gives a solution with $M=0$.

Now $\tau^{-m}P_B(\tau V B_0 z)$ converges coefficientwise to
the original admissible polynomial. The dependent coefficients
are $O(\delta)$ at powers at least $\ell+1$. The compact-path
continuation, inverse along $iF(u)>0$, projection loss and slit
comparison follow as in the sevenfold lift, since all critical
values of $F$ are real and the relative rotation is at most
$\pi/(2m)+o(1)$. Any unsplit pair has negative level and can be
split by a generic arbitrarily small change of the linear coefficient
preserving the strict conditions. The coefficient of degree $7m$
remains zero. This proves the claim subject to the estimates below.

## 5. Inverse kernel estimates for the two parities

Write $K_j$ now for the inverse convolution kernel
$$
 K_j=\frac2m\sum_{k=1}^{\ell}\frac{\sin(2\pi jk/m)}{H(k/m)} .
$$
For $0<p<1/2$ use
$$
 t=2\pi p,\quad \psi(p)=\frac{p(1/2-p)}{H(p)},\quad
 Z(t)=\frac{2\sin t}{H(p)}.
$$
Section 6 checks that both functions extend continuously and
positively to the endpoints. Extend $Z$ evenly and periodically.
The estimates checked there are
$$
 \begin{aligned}
 |Z(t)-29-24\cos t| &<5,\\
 \left|\frac{Z(t)-Z(\pi-t)}{2} - T_o(t)\right| &<.75,\\
 T_o(t)&=24.35\cos t+1.58\cos(3t)+.56\cos(5t)
                  +.32\cos(7t)+.20\cos(9t),\\
 0<\psi(1/2)&<1/60,\\
 \left|2\pi\operatorname{sinc}(\pi p)
         \frac{\psi(p)-\psi(1/2)}{1/2-p} -25\cos(\pi p)\right|&<15.
 \end{aligned}                                                 \tag{7}
$$
Here $\operatorname{sinc}(x)=\sin(x)/x$ with value one at zero.

### Odd input

Follow Section 5 of [sevenfold.md](sevenfold.md), averaging on
the $m$-point Fourier grid with $|t|<\pi$. For
$D=2K_1-K_2$, $C_j=K_2-K_j+K_{j-2}$ with $3\le j\le m-1$,
the first estimate (7) gives
$$
       D>17-5\sqrt{3/2}>10,\qquad C_j>12-5=7
$$
by the same orthogonality calculation. For
$W_j=K_1-K_2+K_{j-1}-K_{j-2}$ use
$$
 W_j=\left\langle
 \frac{2\sin(t/2)}{H(p)}
     (\cos((j-3/2)t)-\cos(3t/2))\right\rangle ,
$$
where the first factor is extended evenly and brackets denote
the grid average. This factor has a pole at $\pi$.
With $c=4\pi\psi(1/2)$ we have
$$
 \left|\frac{2\sin(t/2)}{H(p)} -25\cos(t/2)
                       -\frac{c}{\cos(t/2)}\right|<15.5 .
$$
Indeed after the last estimate of (7) the remaining term is
$$
 \psi(1/2)\frac{2\pi\operatorname{sinc}(\pi p)
          -4/\operatorname{sinc}(\pi(1/2-p))}{1/2-p}.
$$
The numerator vanishes at $1/2$ and its derivative has modulus
at most $\pi^2+\pi^3/2$ using $|\operatorname{sinc}'|\le1/2$
and $\operatorname{sinc}\ge2/\pi$. Consequently the last display has modulus below $.5$ by
$(\pi^2+\pi^3/2)/60<.5$.

The cosine term has zero contribution by orthogonality. The pole
term contributes at most $2c$, since
$$
 \frac{\cos((q+1/2)t)}{\cos(t/2)}
   =(-1)^q\left(1+2\sum_{k=1}^q(-1)^k\cos(kt)\right)
$$
has grid average $(-1)^q$ for $0\le q<m$. As the cosine difference
has root mean square at most $\sqrt{3/2}$, this gives
$W_j<15.5\sqrt{3/2}+2c<20$.

For $m\ge11$, the bound $b/a<.26$ from Section 3 of
[sevenfold.md](sevenfold.md) gives $C_j-\kappa>W_j b/a$.
For $m=7,9$ the replay checks $C_j>10,W_j<6$ directly by the
sine sum and $b/a<1$ suffices. This proves the odd-input signs.

### Even input

Use Section 4 of [evenseven.md](evenseven.md). For $m=2n$,
$7\le n<16$, the same endpoint test with the new symbol passes.
For $n\ge16$ put $k_j=K_{2j}$. The average $d_j$ of
$Z(t)\cos((2j-1)t)$ on the Fourier grid is now
$$
       d_j=k_j-k_{j-1}+(Z(0)-Z(\pi))/m.
$$
The change to the added constant cancels in all the differences.
Use the second estimate in (7) and orthogonality. With
$\alpha=d_1,\beta=d_2,\gamma=d_3$ we have
$$
 11.425<\alpha<12.925,\quad .04<\beta<1.54,
 \quad -.75<\gamma<1.03,\quad -.75<d_j<1.54
       \quad(j\not\equiv0,1\pmod n).
$$
In the notation there $D_0=\alpha-\beta>9.88$,
$D_1=\alpha-\gamma>10.39$, and $R=1+2\cos(2\pi/n)>2.84$.
For the four endpoint tests the required comparisons become

* $\kappa+\alpha+.75<R(D_0+\kappa)$,
* $2\alpha+1.5<(1+R)(D_0-\kappa)$,
* $R(D_0-\kappa)>D_1+\kappa$ and
  $\kappa+\alpha+\beta+1.5<1.9(D_1+\kappa)$,
* $2\alpha+3.79<R(D_1-\kappa)$.

All follow from the displayed bounds. For the last one use
$.84\alpha>3.79+2.84(1.03+\kappa)$.
This proves the even-input signs.

## 6. Determinants and the Fourier bounds

[The replay](fourteen.py) uses the $2^{-100}$ interval arithmetic
of [multipliers.py](multipliers.py). Displayed decimal approximations
do not enter decisions. The vector `CENTER` divided by $10^{14}$
lists $f_1,\ldots,f_5$, then the three simple real points, real
and imaginary parts at the four upper points, then $d$. The
equations are $F'=0$ at these points, $\Im F=0$ for upper points
and $F''(d)=0$, in 17 real coordinates. The script uses the
segment-averaged Jacobian and Brouwer test of
[multipliers.md](multipliers.md), Section 1. It takes three
successive boxes of radii $10^{-11},10^{-15},10^{-19}$ rounded up,
recentering at the grid midpoint of the preceding corrected
intervals. Each test encloses a solution by checking invertibility
throughout the box and corrections within the radius. The final
enclosure verifies the point types and signs. The static matrices
in Section 1 are checked by interval elimination. As in
[neutral.md](neutral.md), square roots use integer square roots
with outward rounding.

### Normalized determinants

At $p=0$ the first six columns of the second block agree with
the corresponding columns of the first block off the four
imaginary rows and, for $D_J$, the slope row. Thus $D_R$ vanishes
to order at least two, $D_J$ at least once.

At $p=1/2$ write the six and seven unknowns as coefficients $U_j,W_j$
and allow a low constant $U_0$. The three positive rows and four
conjugate sums, after multiplying each value equation by $\sqrt T$
before taking the sums, give the same invertible real block as in
the alternating mode. Its unknowns are $U_j+W_{j+1}$ for $0\le j\le6$.
Indeed $\sqrt T\bar T/|T|=\overline{\sqrt T}$. Thus the combinations
all vanish for the homogeneous value equations, including any
low constant on the left. In particular $D_R(1/2)=0$, since the
real slope is a linear combination of these sums.

Set
$$
 P(p)=\frac{D_R(p)}{p^2(1/2-p)},\qquad Q(p)=\frac{D_J(p)}p .
$$
The code expands both unnormalized determinants through Taylor degree
80 at zero. For any selection of seven rows for the second column
block the exponential factor is $e^{\lambda p}$, with $\lambda$
the sum of $-\log|T|^2$ on the selected rows. The remaining factor
is the signed product of complementary minors. Only the last row
can be affine in $p$. The script computes the minors by expansion
on successive final columns, then sums the Taylor coefficients.
The two determinants differ only by changing the sign of terms
where the last row belongs to the second block.

The sum of absolute logarithms over all rows is below 12, and
powers $|T^j|$ through $j=7$ are below four. Thus before grouping,
the sum of absolute polynomial coefficients in each determinant
is at most $13!\,8\cdot4^{13}$. After dropping the known powers of
$p$, division of a function $V$ vanishing at $1/2$ by $1/2-p$
is implemented by the operation
$$
            V\longmapsto \frac{V(p)-V(1/2)}{1/2-p}.
$$
Apply this also to $P,Q$ themselves to obtain the secants used in
(7). For the truncation error, at most two such operations follow
division by at most $p^2$. An exponential power of order $k\ge80$
therefore contributes at most
$16(k+1)^2 6^k/k!$ times the corresponding absolute coefficient
bound, by applying the operations to monomials on $[0,1/2]$.
The ratio of successive bounds is below $1/2$, and the script checks
$$
        13!\,8\cdot4^{13}\cdot32\cdot81^2\frac{6^{80}}{80!}
        <10^{-14}.
$$

Interval Horner evaluation with this allowance on 1024 equal
intervals in $[0,1/4]$ and their reflections certifies $P,Q>0$
and hence $\psi=Q/P$. For the secant of this quotient use
$(Q^{[1]}P(1/2)-P^{[1]}Q(1/2))/(P(p)P(1/2))$, with $[1]$
denoting the displayed operation. For $0\le p\le1/4$ use
$$
  (Z(2\pi p), Z(\pi-2\pi p))
   =\frac{4\pi\operatorname{sinc}(2\pi p)}{1/2-p}
               (\psi(p),\psi(1/2-p)).
$$
The sine and cosine bounds are those of
[sevenfold.md](sevenfold.md), Section 5. This verifies (7).

## 7. The mixed coefficients on the full interval

It remains to prove the nonvanishing of $b_p$ in (4) and (6).
Use $0<w\le1$. With $p=1/2-w/14$, $D=D_J(p)$,
$b=p+Rr_p$, check the three functions
$$
 10^6 D^2(30h_2\pm m_2)/(1/2-p),
 \qquad -10^3 D b/(1/2-p).
$$
Additionally with $p=w/14$ check $-10^3 D b/p$.
We prove that all four are positive.

### Polynomial approximation

The numerators are exponential polynomials by Cramer's rule.
They vanish at $w=0$. At $p=0$, $Db$ is, up to sign, the
determinant with the input column appended and both slope rows,
so its vanishing follows from the same column count as in Section 6.
At $p=1/2$, the combinations $U_j+W_{j+1}$ vanish for both
$r_p$ and $s_p$, including $U_0=1$ for the former. Thus $b=0$,
and $N_{a,r}=-T L_{a,r}$ and $N_{a,s}=-T L_{a,s}$. This kills
$C_{11}$ and $C_{12}+C_{21}$, proving the other vanishings.

Use a bound on the sum of absolute polynomial coefficients over
all exponential terms, with exponents written $\lambda w$.
For $D$ and every numerator in $Dr_p,Ds_p$, it is at most
$$
              13!\,8\cdot4^{13}e^6<10^{22},
$$
since each row contributes at most one logarithm and the constant
part of $p$ is at most $1/2$. The degree is at most one and
$|\lambda|<1$. The derivative factors $L,N$ through order two
after multiplication by $D$ have degree at most three and
bound $7\cdot4\cdot8^2\cdot10^{22}<10^{26}$.
The code checks $|K|>1/100$ in each formula of Section 3,
$|J_4|<1$, and the entries of the last two rows of $G^{-1}$
bounded by 40. Consequently each $D^2 E_T$ has bound below
$10^{56}$. Combining the eight rows, the scalings and the
factor 14 from the denominators, all four functions have the
form of exponential polynomials divided by $w$, with numerator
bound $10^{72}$, degree at most six and $|\lambda|<2$.

Replace each exponential by its series through order 76.
The zero constant term remains zero, so division by $w$ gives
a polynomial of degree at most 81. The uniform error is below
$$
         2\cdot10^{72}\frac{2^{77}}{77!}<10^{-14}.
$$
The geometric bound also holds after division by $w$, since every
omitted term has a positive power of $w$ left.

### Sampling with a second derivative bound

Take $N=260$. Sample at
$$
 w=\frac12\left(1\pm\frac{N^2-j^2}{N^2+j^2}\right),
 \qquad j=1/2,1,2,\ldots,N.
$$
The code evaluates the original expressions by interval elimination
at these rational arguments, using the exponential series of
[multipliers.md](multipliers.md) for the matrix entries. The
samples of $w=(1+\cos\theta)/2$ have angles within $1/N$ of
every angle in $[0,\pi]$, by the derivative of $2\arctan(j/N)$.

For each function let $a,b$ enclose all its samples below and above,
and put $\epsilon=10^{-12}$ rounded up. The script checks
$$
 a>2\epsilon,\qquad
 2N^2(a-2\epsilon)>82^2(a+b+2\epsilon).
$$
Indeed the smallest sample lower bounds, in the order plus,
minus, high and low slope, exceed $1.85,3.15,6.59,1.20$.
The corresponding upper bounds are less than $22.59,19.53,10.75,1.39$.

Let $U$ denote the approximating polynomial evaluated at
$(1+\cos\theta)/2$. It is a real trigonometric polynomial of degree
at most 82. The trigonometric Bernstein inequality proved in
[multipliers.md](multipliers.md), applied twice, bounds the second
derivative by $82^2\|U\|_\infty$. At every extremum the first
derivative vanishes, including the endpoints by the cosine
parametrization. With $\alpha=82^2/(2N^2)$, Taylor comparison to
the nearest sample gives
$$
 \|U\|_\infty\le(b+\epsilon)/(1-\alpha),\qquad
 \min U\ge a-\epsilon-\alpha\|U\|_\infty>\epsilon .
$$
This proves positivity for the original four functions, giving
the remaining assertions in (4) and (6).
