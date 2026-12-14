# Vanishing middle coefficient in even degree

With the notation of [the multiplier proof](multipliers.md) and
[the near-thirds calculation](near.md), the degree family can be enlarged to
$$
 n=7\cdot 5^a 9^b 11^c 13^d 15^u 17^e 19^v 21^w 23^t 8^f,\qquad
 a,b,c,d,e,u,v,w,t\ge0,\qquad f\in\{0,1,2\}.
$$
The new case is $f=2$. The additional structural result is an admissible
pattern of degree 56 with **zero coefficient of degree 28**. More
generally, any even admissible pattern with $m\ge12$, vanishing middle coefficient,
$|\xi+\eta|\le1/2$ and the angle and radius conditions in [near.md](near.md), Section 4,
admits all nine odd lifts preserving this vanishing, and then an optional
final eightfold lift. The geometry and angle budget used here are those in [near.md](near.md),
Section 4. Perform the first eightfold lift from seven, then any odd
multipliers, then a final optional eightfold lift. Numerical tests below use only the rational interval arithmetic of
the two earlier scripts. In the same directory run

~~~sh
python3 -IB neutral.py
~~~

## 1. Starting from an even degree

Take an even $m\ge 12$, put $\ell=m/2$, and prescribe
$B_k=x_k$ only for $1\le k<\ell$ in the outer equations of
[multipliers.md](multipliers.md), Section 2. Keep $\Im B_m=0$.
If $q$ is odd set $B_{qm/2}=0$. If $q=8$ retain
$B_{4m}\in (1-i)\mathbb R$ and impose $\Im B_\ell=0$.
At paired Fourier modes $1\le k<\ell$ and at the average mode
the matrices are unchanged. The remaining mode is $k=\ell$.
For a point $T\in Z$, the values of $z^\ell$ on $z^m=T$ alternate
between $\sqrt T$ and $-\sqrt T$. Thus its real homogeneous equations are
$$
 \Re\left(\sqrt{T}\sum_{j=0}^{b-1}u_j T^j\right)=0,\qquad T\in Z,
 \qquad u_j=B_{jm+\ell},\qquad b=\lfloor q/2\rfloor .
$$
Here $u_0$ is real for $q=8$ and otherwise complex. The square roots
used for nonreal conjugate points are conjugate to one another. The square system has
$q-1$ real unknowns and is invertible in every case by the interval
replay. The choice of square-root signs just changes row signs.
Consequently the implicit function theorem applies as before.

These normalizations preserve the $m$-th-root rotation symmetry,
including the sign change in the extra Fourier mode. The extra
coefficients have no linear term in the inputs since their Fourier
forcing vanishes at first order. For odd $q$ the sum of all critical values
vanishes exactly since the middle term is zero. For $q=8$ the estimate
and reflection argument through cubic order in Section 3 of the multiplier
proof continue to apply. In particular the possible second-order difference
between reflected solutions has no self-frequency part, by invertibility
above. The weight bounds there only improve, since now $m-k\ge \ell+1$.

The cubic from Section 1 of the near-thirds calculation is unchanged:
the relevant triple of indices is strictly below $\ell$, and only its
three Fourier modes contribute. Taking $k$ nearest $m/3$ gives
$1\le k,m-2k<\ell$ and $2/7\le k/m\le 2/5$. Thus the existing
nonvanishing proof applies. One may perturb the seed within the open
set of admissible coefficients **in the zero-middle subspace** and
conjugate to choose the required sign. Convergence on the central scale
follows as before since every dependent coefficient is $O(\tau^{\ell+1})$
and multiplies a power at least $\ell$. All outer levels are negative.
This gives the claimed even-input version of the lift.

## 2. An eightfold lift with unequal levels

We now construct the zero-middle seed of degree 56. In the
[degree-seven construction](seven.md) replace the perturbation by
$$
 D(T)=100T-29T^2-16T^3.
$$
Its sign on the four real root intervals is unchanged. On the nonreal
pair with $T^2+T+417/40=0$, the real part is $-35/8$. At the
distinguished root it is positive, so the same ray, slit and projection
arguments hold. **Conjugate** the resulting monic polynomial coefficientwise
and call its coefficients $a_k$, $k=1,2,3$.

Apply the $q=8$ outer construction with $m=7$, but choose $B_{28}$
real at this intermediate stage. The average equations still have an
invertible matrix. Indeed the real parts of the coefficients at
degrees $7,14,21,28$ and the common level are determined by the
five rows
$$
 (\Re T,\Re T^2,\Re T^3,\Re T^4,-1)
$$
at the three real points and two upper-half-plane points. The imaginary
parts at 14 and 21 are determined by the two conjugate differences.
This is the same block triangular test as for the original line
$(1-i)\mathbb R$, since only the lower left block changes.

First set all outer levels equal, and write $h$ for that level
and $M=B_{28}$. Both are exact invariants of the rotation of the
inputs, and both change sign on $x\mapsto-\bar x$ by uniqueness,
since $M$ is now real. Neither has a constant, linear or quadratic
term. As in the multiplier proof their lowest possible weighted terms
are real multiples of $\Re(y_1 y_3^2)$ and $\Re(y_2^2 y_3)$ times
$\tau^{14}$ when $x_k=\tau^{7-k}y_k$. Denote the coefficients on
the **real restriction** by $(M_{133},h_{133})$ and $(M_{223},h_{223})$.

Let $a,b,c$ now denote the three coefficients of the real degree-seven polynomial
$h(T)$ in [seven.md](seven.md) in ascending order, and $d_j$ those of
our new $D$. With $B_0$ from Section 5 of [multipliers.md](multipliers.md),
use $y_k=B_0^{-k}a_k$. For example,
$$
 \Re(y_1 y_3^2)=-g\lambda(d_1c^2+2acd_3)+O(\lambda^3).
$$
Indeed, before conjugation the coefficients on powers $k$ are
$i^{-k}(-i h_k+\lambda d_k)$, where $(h_1,h_2,h_3)=(a,b,c)$.
Conjugation and $B_0^{-7}=ig$ give the stated sign. The other product
has the analogous coefficient $-g(2bcd_2+b^2d_3)$. Thus
$$
 (M,h)=\tau^{14}\{\lambda (M_*,h_*)+O(\lambda^3)\}
          +O_\lambda(\tau^{15}),
$$
where the starred pair is the sum of the two coefficient pairs with
the indicated weights. The replay certifies
$$
 h_*<0,\qquad 60<M_*/h_*<80.
$$

Let $\sigma=(-1,6,-1,-1,-1)$ in the same order of point groups,
assigning the same entry to each conjugate mate. Its sum with these
multiplicities is zero. Vary the outer conditions from a common level
to levels $h_{\rm new}+\delta\sigma_j$, with $\delta$ a new parameter.
The implicit solution is real analytic in $(x,\delta)$. At the origin
the derivative of $h_{\rm new}$ in $\delta$ is zero, either by averaging
the critical-value differentials or by the zero total first variation.
The derivative $R$ of $M$ is the fourth coordinate of the solution of
the five average equations with right side $\sigma$. The replay gives
$R<-200$.

Fix $\lambda>0$ small, then $\tau>0$ sufficiently small, and vary
$\delta$ from zero to $h/2$, with $h<0$ the original equal level.
Uniformly $h_{\rm new}=h+o(|h|)$ and the new middle coefficient is
$M+\delta(R+o(1))$. All levels stay negative since $\sigma_j\ge-1$.
The ratio of the new middle coefficient to the original $h$ changes
from positive to negative. Choose a parameter at which the middle
coefficient vanishes. This additional perturbation is $O_\lambda(\tau^{14})$
and does not affect central convergence or any geometric condition.
The resulting lift has vanishing middle coefficient, as required.

## 3. Computing the two pairs of cubic coefficients

We give the details of the finite test in Section 2. Use
$T=z^7$, $p=i_0/7$ for an input index $i_0\in\{1,2,3\}$, and set
$\mathcal D=z\partial_z/7$. In this section write $i,j,k$ for the
three input indices, and $\mathrm i$ for the imaginary unit.
All computations are for real inputs. For each point $T$ put
$$
 K=T^2 F''(T),\qquad J=3K+T^3 F'''(T).
$$
At every outer point $\mathcal D Q_0=0$,
$\mathcal D^2 Q_0=\mathrm i K$, $\mathcal D^3 Q_0=\mathrm i J$.
In the notation of [near.md](near.md), Section 1, write
$L_i=L_{i/7},N_i=N_{i/7}$. Then
$$
 \mathcal D A_i=z^i L_i+z^{-i}N_i,\qquad
 \mathcal D^2 A_i=z^i U_i^{(2)}+z^{-i}W_i^{(2)}
$$
where the latter two polynomials are obtained by multiplying each
coefficient on $T^d$ in $U_{i/7},W_{i/7}$ by $(d+i/7)^2,(d-i/7)^2$
respectively.

When $i+j+k=7$, take the **whole** solution vector to the system
defining $Y(i/7;j/7,k/7)$ in that same section. Split it into the
positive and negative modes of lengths three and four. Multiply the
coefficients on $T^d$ in those parts by $d+i/7,d-i/7$ respectively,
obtaining polynomials $X_i,Y_i$ with no constant terms. Thus the
part of $\mathcal D B_{jk}$ in modes $\pm i$ is
$\mathrm i(z^i X_i-z^{-i}Y_i)$.

For the local coordinate $z\mapsto z e^{t/7}$, the first displacement
is $u_i=\mathrm i\,\mathcal D A_i/K$. The cubic contribution to a
critical value, apart from the direct cubic coefficient variation, is
the sum over ordered triples of
$$
 (\mathcal D B_{jk})u_i
 +\tfrac12(\mathcal D^2 A_i)u_j u_k
 +\tfrac{\mathrm i J}{6}u_i u_j u_k.
$$
The second displacement terms cancel by stationarity. Averaging over
the seven points with $z^7=T$ retains just
$$
 \frac{-X_i N_i+Y_i L_i}{K}
 -\frac{T U_i^{(2)}L_j L_k+T^{-1}W_i^{(2)}N_j N_k}{2K^2}
 +\frac{J(T L_i L_j L_k+T^{-1}N_i N_j N_k)}{6K^3}.
$$
For either $(1,3,3)$ or $(2,2,3)$ there are three distinct ordered
triples. Use minus the real part of their sum on the right side of
the five average equations. The fourth and fifth entries of the
solution give exactly the claimed $(M,h)$ coefficients. The script
also checks the self-frequency determinants by enclosing square roots
with integer square roots of scaled rational endpoints. The printed
decimals are only for readability.
