# More degree multipliers for Erdős problem 1041

**Claim.** Counterexamples exist in every degree
$$
 n=9\cdot 5^a 9^b 11^c 13^d 15^u 17^e 19^v 21^w 23^t 8^f,
 \qquad a,b,c,d,e,u,v,w,t\ge0,\qquad f\in\{0,1\}.
$$
Here the exponents are integers. In each degree there are monic
polynomials arbitrarily close to $z^n-1$, with all zeros in the open
unit disc, for which paths joining distinct zeros inside $\{|P|<1\}$
have length greater than two. The same bound holds for the
one-dimensional Hausdorff measure of connected sets joining such zeros
there.

In particular, for every $\varepsilon>0$, every sufficiently large
interval $[X,(1+\varepsilon)X]$ contains both an even and an odd
counterexample degree. Indeed $\log 9/\log 5$ is irrational, so finitely
many nonnegative multiples of $\log 9$ form an arbitrarily fine net
modulo $\log 5$. Taking one just above the desired residue and adding
a nonnegative multiple of $\log 5$ proves the assertion separately
for the prefactors $9$ and $72$. The displayed family has order
$(\log X)^8$ distinct degrees up to $X$. For the lower bound set $u=f=0$
and use unique factorization on the eight multiplicatively independent
bases $5,9,11,13,17,19,21,23$. For the upper bound, all odd prime
factors belong to $\{3,5,7,11,13,17,19,23\}$ and the exponent of 2
is bounded. Its ordinary density is zero.

We use [the degree-nine example](paths.md) and generalize
[the fivefold lift](lift.md). The even multiplier is used only in
the last step. The numerical bounds below all have one standard-library
replay. The determinant test uses 302 samples of matrices of size at most 22,
independently of the input degree.

~~~sh
python3 -IB multipliers.py
~~~

## 1. Real polynomials with real critical values

For each $q\in\{5,8,9,11,13,15,17,19,21,23\}$ put
$$
 a=\lfloor(q-1)/2\rfloor,\quad b=\lfloor q/2\rfloor,\qquad
 F(T)=T^q+\sum_{j=1}^a f_j T^j .
$$
Here $a,b$ are local indices, independent of the exponents in the claim.
We use a real $F$ with $g=f_1\ne0$, all critical points simple and all
critical values real. Its derivative roots $Z$ consist of
$r=q-1-2(a-1)$ real points and $a-1$ conjugate pairs. Thus $r$ is
two for the odd degrees and three for degree eight.

The integer table `seeds` in [multipliers.py](multipliers.py)
specifies $f_a$ exactly in hundredths, respectively
$-2.6,-2.6,-2.99,1.06,-2.32,1.70,1.58,2.44,-1.23,2.83$ in increasing $q$ order.
The other entries, divided by $10^{14}$, are the approximate vector
$X_0$ of $f_1,\dots,f_{a-1}$, the real derivative roots, then the
real and imaginary coordinates of one upper-half-plane member of
each pair. We use an exact solution within $10^{-12}$ of $X_0$ in
sup norm. The row order of $Z$ is the real roots followed by the
pairs, upper member first in each pair.

Here is the existence check. Write $E$ for the $q+a-2$ real equations
requiring $F'=0$ at the indicated real and upper-half-plane points
and $\Im F=0$ at the latter. The differentials at a point $T$ come
from
$$
 dF'=\sum_{j<a}jT^{j-1}df_j+F''(T)dT,\qquad
 dF=\sum_{j<a}T^j df_j+F'(T)dT .
$$
In both sums $j$ starts at one. To enclose Newton corrections, let
$J$ be any segment average of these differentials in the closed
sup-norm ball of radius $10^{-11}$ about $X_0$. The script eliminates
the root variables first. At each point use interval enclosures
$u,v,V_j,W_j$ for the averages of $F',F'',T^j,jT^{j-1}$, respectively.
With $u_0=F'(T_0)$ and $y_0=F(T_0)$ evaluated at the center data,
the equation $J\Delta=-E(X_0)$ gives
$$
 \Delta T=\frac{-u_0-\sum_{j<a}W_j\Delta f_j}{v},\qquad
 \sum_{j<a}\Im(V_j-uW_j/v)\,\Delta f_j
      =\Im(u u_0/v-y_0).
$$
The second equation is needed only at the upper-half-plane points.
Interval elimination with pivots separated from zero certifies
invertibility and $\|\Delta\|_\infty<10^{-12}$.
In particular this applies to $J(X)=\int_0^1 E'(X_0+t(X-X_0))\,dt$.
Brouwer's theorem gives a fixed point of
$X\mapsto X_0-J(X)^{-1}E(X_0)$ in that ball, solving $E=0$.

Two more enclosure steps use the same equations. Shift the center
by the rounded midpoint of the correction box and take the largest
coordinate width of that box plus one mesh unit as the next radius.
This contains the established solution, so integrating the differential
from the new center to that solution encloses it again. The final
intervals separate the critical points from zero and each other.

Interval endpoints are on the mesh $2^{-100}$ with outward rounding
and divisions checking separation from zero. Floating-point formatting
is used only for display.

## 2. Equal outer levels

Let $m\ge3$ be odd, $n=qm$, $\ell=(m-1)/2$ and $V=e^{i\pi/(2qm)}$.
For small $x\in\mathbb C^\ell$ construct
$$
 P_x(Vz)=Q_x(z)=iF(z^m)+\sum_{j=1}^{\lfloor n/2\rfloor} B_j z^j,
 \qquad B_k=x_k\ (1\le k\le\ell),\qquad \Im B_m=0 .
$$
If $q=8$ impose also $B_{4m}\in(1-i)\mathbb R$. Thus $P_x$ is
monic and its middle coefficient in even degree is purely imaginary.
At $x=0$ all $B_j=0$. The $(q-1)m$ outer critical points $z^m=T$,
$T\in Z$, of $Q_0$ are simple and have imaginary critical values.
Require that their continuations have a common real part $h(x)$ of
the critical value.

There are $(q-1)m-1$ unknown real coefficient parameters plus $h$.
As in [the fivefold lift](lift.md), the real differential of a critical
level is the real part of the polynomial variation at that critical
point. In the homogeneous system with low coefficients zero, averaging
over each $m$-tuple gives real rows
$$
 \big(\Re T,\ (\Re T^j,-\Im T^j)_{j=2}^a,\ -1\big).
$$
In even degree insert $\Re T^b+\Im T^b$ immediately before $-1$.
This square matrix is invertible by the interval pivot test. Thus
all multiples-of-$m$ modes and the level variation vanish.

For $1\le k\le\ell$, set $p=k/m$. In Fourier mode $k$, dividing
by $z^k/2$ gives the matrix $M(p)$ with rows
$$
 \big((T^j)_{j=1}^a,\ (H_T\bar T^j)_{j=1}^b\big),
 \qquad H_T=|T|^{-2p}.
$$
The unknowns are $B_{jm+k}$ for $1\le j\le a$ and
$\bar B_{jm-k}$ for $1\le j\le b$. The factor follows from
$\overline{z^{-k}}/z^k=|z|^{-2k}$.

### A determinant test using a fixed number of samples

Let $D(p)$ be the determinant after replacing paired conjugate rows
by real and imaginary rows. Use the real rows at real and upper
points, then the imaginary rows at upper points. These invertible row
operations preserve the test for singularity even over the complex
numbers. At zero the columns are dependent since
$F(T)-TF'(T)/q=\sum_{j=1}^a (1-j/q)f_j T^j$ is real on $Z$.
Thus the function
$$
 A(p)=e^{-\mu p}D(p)/p
$$
extends analytically across zero. For $L_T=-\log|T|^2$, take
$\mu=\tfrac12\sum_{T\in Z}L_T$ except when $q=8$, where $\mu=-2$.
The replay bounds $\sum |L_T|<12$ (below 10 for $q=8$), $|T|<5/4$.

Each term of $e^{-\mu p}D(p)$ is $d\,e^{\lambda p}$ with
$|\lambda|\le12$. Indeed each row contributes either zero or $L_T$
to the exponent before subtracting $\mu$, counting both rows for
a conjugate pair. Also $\sum|d|\le22!\,12^{22}$ by the size of
the matrix and $(5/4)^{11}<12$. These estimates need no determinant
expansion in the replay. Truncating all exponentials after degree 81
and dividing by $p$ gives a polynomial $B$ of degree at most 80 with
$$
 \max_{0\le p\le1/2}|A(p)-B(p)|
 \le 2\cdot22!\,12^{23}\frac{6^{81}}{82!}<10^{-12}.
$$
Here the constant terms cancel, and the tail is bounded by twice the
first absolute omitted term.

For $q$ in increasing order, take reference constants
$$
 c=0.35,-0.015,0.5,-0.0035,0.5,0.15,0.13,-8,0.0085,-1150 .
$$
Direct interval elimination in the real matrices verifies
$|A(p)/c-1|<0.4$ at the samples
$$
 p=\tfrac14\left(1\pm\frac{150^2-j^2}{150^2+j^2}\right),
 \qquad j\in\{1/2,1,2,\ldots,150\}.
$$
All samples are positive. Writing $4p-1=\cos\theta$, every angle
in $[0,\pi]$ lies within $1/150$ of a sample angle. They are
$2\arctan(j/150)$ and their reflections, and the first sample
is at distance less than $1/150$ from the endpoint.

For a real trigonometric polynomial $U$ of degree at most $d$,
$\|U'\|_\infty\le d\|U\|_\infty$. Indeed, if the derivative somewhere
exceeded that bound, after changing sign if necessary, take a sine
of frequency $d$ and amplitude just above $\|U\|_\infty$ agreeing
with $U$ there on an increasing part, with smaller derivative.
The difference has alternating signs at consecutive extrema of the
sine, with at least three zeros in the increasing gap containing the
chosen point. This contradicts the $2d$ bound on zeros in one period,
obtained by multiplying by $e^{id\theta}$.

Apply this to $U(\theta)=B((1+\cos\theta)/4)/c-1$. Its supremum
$M$ in absolute value satisfies $M\le0.401+(80/150)M$ since the
sample errors are below $0.401$. Thus $M<0.86$ and $|A/c-1|<0.87$
throughout. In particular $D(p)\ne0$ for $0<p\le1/2$.

Logarithms use the first 60 terms of
$2\operatorname{arctanh}((x-1)/(x+1))$ after rescaling by powers
of two, checking that the argument has absolute value at most $1/2$.
The geometric tail is below $2^{-100}$. Exponentials for absolute
arguments at most 5 use the Taylor series through order 54 and the
tail bound $2\cdot5^{55}/55!<2^{-100}$.

This proves invertibility and hence existence and local uniqueness
of the real-analytic functions $B_j(x),h(x)$.

## 3. Central sign and the even middle term

Let $S(x)$ be the sum of the real parts of the $m-1$ central critical
values of $Q_x$, counting multiplicity. It is real analytic by the
residue formula in [the fivefold lift](lift.md). The sum of *all*
critical values is zero for odd $q$ and
$$
 -\frac{n}{8i} B_{4m}^2
$$
for $q=8$. Indeed $Q_x-zQ_x'/n$ has degree at most $n/2$, and by
Newton's identities the sums of powers of the roots of $Q_x'$ vanish
in all positive degrees below $n/2$. In even degree the two remaining
factors are $B_{4m}/2$ and $-n B_{4m}/(4i)$. Rotation by $m$-th roots
of unity leaves $S$ invariant, with $x_k\mapsto\omega^k x_k$, and
the same holds for $B_{4m}$ in even degree by uniqueness. In particular
$B_{4m}=O(\|x\|^2)$.

Through ordinary degree three,
$$
 S(-\bar x)=-S(x)+O(\|x\|^4).
 \tag{1}
$$
Compare $Q_{-\bar x}$ and $-\overline{Q_x(\bar z)}$. They have the same
prescribed low coefficients and satisfy the outer equal-level and
normalization conditions, except possibly for the line constraint on
the middle term in even degree. In odd degree they agree by uniqueness.
In even degree their first variations agree by invertibility since
neither has a first-order middle term. At second order the differences
in all nonconstant Fourier modes vanish by the same invertible matrices
$M(p)$, since the quadratic forcing from the first variation is identical.
Thus the second-order difference only has powers divisible by $m$.

For a real scalar parameter with expansion $Q_0+\epsilon A+\epsilon^2 B+
O(\epsilon^3)$ the central sum has no linear term, and its quadratic
and cubic coefficients are the real parts of the residues at zero of
$$
 -\frac{A'^2}{2Q_0'},\qquad
 \frac{A'^3}{6Q_0'^2}-\frac{A' B'}{Q_0'},
 \tag{2}
$$
respectively, by integration by parts in the logarithmic derivative
as in Section 5 of [the fivefold lift](lift.md). Since $Q_0'$ has
order $m-1$, changing $B$ by multiples-of-$m$ powers with no constant
does not affect the residue. This proves (1).

The only rotation-invariant quadratics are $|x_k|^2$, and (1)
eliminates them. Assigning weight $m-k$ to each $x_k$ and its conjugate
therefore yields
$$
 S((\tau^{m-k}y_k)_k)=\tau^{2m}\mathcal B_m(y)+O(\tau^{2m+1}).
$$
Indeed the only weight-$2m$ terms are pure cubics with indices summing
to $m$ and their conjugates. A mixed cubic has two indices summing to
the third and weight at least $3m-2\ell>2m$. Higher orders have weight
at least $4(m-\ell)>2m$. By (1) the pure cubic coefficients are real.
The sum over all critical values is $O(\tau^{4(m-\ell)})$, so
$(q-1)m h(x)=-\tau^{2m}\mathcal B_m(y)+O(\tau^{2m+1})$.

## 4. Nonzero cubic coefficients

For $m=3$ take $x_1=\epsilon$ real. Write
$$
 A=zU(T)+z^{-1}W(T),\quad T=z^3,\qquad
 U=1+\sum_{j=1}^a r_j T^j,\quad
 W=\sum_{j=1}^b r_{a+j} T^j .
$$
The average modes vanish at first order. The real coefficients $r$
solve $M(1/3)r=-\mathbf 1$, since conjugating the equations only
permutes rows. Set $L=U+3TU'$, $N=-W+3TW'$. Then
$A'=L+z^{-2}N$ and at the outer critical points
$Q_0''=9i z^4 F''(T)$.

The second-order change in a critical value is
$B-A'^2/(2Q_0'')$ there. Apart from average modes write
$$
 B=iz\sum_{j=1}^a s_j T^j-iz^{-1}\sum_{j=1}^b s_{a+j} T^j .
$$
The real vector $s$ solves the same matrix equation with right side
$$
 -\frac{N^2}{18F''(T)T^3}
    +H_T\overline{\left(\frac{L^2}{18F''(T)T}\right)} .
$$
Indeed $z^{-8}=z/T^3$ and $z^{-4}=z^{-1}/T$, and the cross term has
constant mode. Taking the first Fourier coefficient of the real part,
dividing by $iz/2$ and using conjugation gives the displayed system.
The second-order coefficient in degree one is zero.

Using $Q_0'=3iz^2(g+2f_2 z^3+O(z^6))$, (2) gives
$$
 \mathcal B_3(1)=
 -\frac{8r_{a+1}^3+12r_1-4f_2/g}{54 g^2}
 +\frac{2s_{a+1}}{3g}.
$$
The interval replay uses real rows for the real points and real and
imaginary rows at one point of each conjugate pair, with $H_T$
enclosed by the exponential and logarithm tests above. It verifies absolute value
greater than 1 in all ten cases. Approximate signed values in increasing
$q$ order are $15.31,-1054.26,4.50,31813.03,5.81,-1671.46,-15.28,16974.75,-28.91,2798.38$.

For $m=3d$, taking $x_d=\epsilon$ real and all other inputs zero gives
the same construction composed with $z^d$, by uniqueness. Its central
sum is multiplied by $d$ since the extra critical points at zero have
value zero. Hence $\mathcal B_m$ is nonzero whenever $3\mid m$.

## 5. Iteration

Use the sufficient condition in [the fivefold lift](lift.md) with the
projection threshold replaced by $0.3+4/m$, keeping $r<|c|/10$ for
the slit circle. The [degree-nine pattern](paths.md) meets this threshold
since its projection ratio is within $0.001$ of $\sqrt3/2$.

Suppose $P$ meets this condition in odd degree $m\ge9$ divisible by
3, with low coefficients $a_k$. Put
$$
 B_0=|g|^{-1/m}e^{-i\operatorname{sgn}(g)\pi/(2m)},\qquad
 y_k=B_0^{-k}a_k,\qquad x_k=\tau^{m-k}y_k .
$$
The pure cubic terms in $\mathcal B_m(y)$ acquire the factor
$B_0^{-m}=ig$, their conjugates the opposite factor. Since the pure
coefficients are real and not all zero, we can arrange
$\mathcal B_m(y)>0$ by a small change within the admissible open set
and conjugation of $P$ if needed. Thus all outer levels are negative.
We have coefficientwise convergence
$$
 \tau^{-m}P_x(\tau V B_0 z)\longrightarrow P(z)
$$
because $igB_0^m=1$ and every dependent perturbation coefficient is
$O(\tau^{m-\ell})$ multiplying a power at least $\ell+1$.
The central simple critical points and their signs, and the slit
comparison circle of radius $r<|c|/10$ around the unique positive
critical point $c$, persist on this scale by strict inequalities.

For outward continuation take the inverse $iF(u(t))=t>0$
starting at $u(t)\sim-it/g$. It exists on the whole positive axis
since the critical values of $iF$ are imaginary and the polynomial
is proper. It stays in its initial open half-plane since $F$ is real
on the real axis. Its argument tends to $\theta$ in the closure of
that half-plane's argument interval with $e^{iq\theta}=-i$ by
leading-term dominance. In particular the change from
$-\operatorname{sgn}(g)\pi/2$ is less than $\pi/2$.
For either of the two admissible directions $\nu$ lift this path to
$V\nu|u|^{1/m}e^{i\arg(u)/m}$. The initial direction is that of
$V B_0\nu$ and the final direction $V\nu e^{i\theta/m}$ is a
$qm$-th root of unity. The final radial tails remain joined in
$\{\Re P_x>0\}$ by the compact-path and ray argument in
Section 4 of [the fivefold lift](lift.md). On the intervening annulus
$ig z^m$ dominates, with relative errors
$O(1/R)+O(\delta^m)+O_R(\tau)$ for $\tau|B_0|R\le |z|\le\delta$
on the initial rays in the $z$ coordinate.

The relative angles change by at most $\pi/(2m)+o(1)$. The normalized
projection ratio thus drops by at most $\pi/m+o(1)$, and
$\pi<4(1-1/q)$ for every listed $q$. Hence the new threshold
$0.3+4/(qm)$ holds for sufficiently small $\tau$. It exceeds the
normalized slit loss $2r/|c|$ in the new coordinates.

We may therefore iterate the odd multipliers in any order, preserving
divisibility by 3. The optional multiplier 8 finishes the construction
in even degree. For each resulting pattern apply the reciprocal
construction and two-sheet argument in [the fivefold lift](lift.md),
or [the degree-twelve proof](twelve.md) in even degree with its purely
imaginary middle coefficient included once. In each case use
$\rho=1-s^{n+1}$, so all zeros are strictly inside the unit disc.
