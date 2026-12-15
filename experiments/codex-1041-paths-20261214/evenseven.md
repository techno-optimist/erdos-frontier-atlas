# The sevenfold lift for an even input

Let $m=2n\ge14$ have an admissible pattern with **zero middle
coefficient**. Then $7m$ has one too. The admissibility and angle
budgets are as in [the odd-input lift](sevenfold.md), which supplies
the notation and the outer polynomial. Thus one can also use the
sevenfold lift in the even-degree families of
[neutral.md](neutral.md) and [interval.md](interval.md), before
any final eightfold step.

Run these checks with [multipliers.py](multipliers.py) in the
same directory.

~~~sh
python3 -IB sevenfold.py
python3 -IB evenseven.py
~~~

## 1. The alternating mode

Use Sections 1 and 2 of [sevenfold.md](sevenfold.md), now with
$B_{7m/2}=0$ and free inputs $x_k=B_k$ only for $1\le k<n$.
The mean and the modes $1\le k<n$ are unchanged. Mode $n$ is real
and alternating. It has three complex unknowns
$u_j=B_{jm+n}$ for $j=0,1,2$. The five value equations are
$$
        \Re\left(\sqrt T\sum_{j=0}^2 u_j T^j\right)=0
        \qquad(T=r,s,x\pm i,d).
$$
Take square roots positive at positive real points and conjugate
on the nonreal pair. Since $d>0$, the imaginary-slope equation is
$$
    \sqrt d\, \Im\sum_{j=0}^2 (j+1/2)u_j d^j=\hat Y_n.
$$
These equations split into two invertible real systems of order
three. The real parts use $s,d$ and the sum on the conjugate pair,
and the imaginary parts use $r$, the difference and the slope.
The script checks both by interval elimination. The real parts all
vanish to first order. In particular $B_n$ has purely imaginary
first variation and $\hat X_n$ vanishes to first order.

The linearized equation $X=u+LY$ of Section 3 in the odd-input
proof now has two missing frequencies, 0 and $n$. Here $u$ denotes
the real forcing vector, with
$\hat u_k=b_{k/m}x_k/2$ for $1\le k<n$ and the conjugate negative
modes. Since every $b_{k/m}\ne0$, it ranges over all vectors with
sum zero on each parity class. Take the inverse on this subspace,
extended by zero on its orthogonal complement, with kernel
$$
 K_j=\frac2m\sum_{k=1}^{n-1}
       \frac{\sin(2\pi jk/m)}{H(k/m)} .
$$
For $v=-Ku$ the linearized equations become
$$
 \sum_{j\text{ even}}X_j=\sum_{j\text{ odd}}X_j=0,\qquad
 Y_j=M_{j\bmod 2}+v_j+\sum_l K_{j-l}X_l.                      \tag{1}
$$
In particular $v$ too ranges over the entire subspace.

## 2. Three active even indices

Take first the leading input $x_{n-1}$ alone.
Write $h=\pi/n$ and $V_j=v_{2j}$. After translating by an even
index and positive scaling,
$$
        V_j=\cos(\theta-2jh),\qquad -h<\theta<h,\quad \theta\ne0.
$$
This follows from the frequency $n-1$ of the forcing. The excluded
phases are avoided by a generic small perturbation of the input.
Set $i=0$ if $\theta<0$ and $i=1$ if $\theta>0$. The ordered
triple $T=(i,i+1,-1)$ has $V_i>V_{-1}>V_{i+1}$, by the choice
of phase. In (1) put all X entries zero except
$$
 (X_{2i},X_{2i+2},X_{-2})=(a,b,-a-b),\quad
 (Y_{2i},Y_{2i+2},Y_{-2})=\kappa(a,b,a+b),
 \qquad\kappa=1/\sqrt3 .
$$
Let $k_j=K_{2j}$, $A=k_1$, $B=-k_{i+1}$,
$D_i=k_1+k_{i+1}-k_{i+2}$. Substitution gives
$$
 a=\frac{V_{-1}-V_{i+1}}{D_i+\kappa},\qquad
 b=\frac{V_i-V_{-1}}{D_i-\kappa},\qquad
 M_0=-V_i-(B-\kappa)a+(A-B)b.
$$
Both $a,b$ are positive since $D_i>4$ by Section 4 below.
The remaining even entries are
$$
 Y_{2j}=V_j-V_i+(\kappa-B+k_{j-i}-k_{j+1})a
                   +(A-B+k_{j-i-1}-k_{j+1})b.                \tag{2}
$$
Section 4 verifies $Y_{2j}<0$ for all $j\notin T$. Thus the even
sites use the required three rays. As in [sevenfold.md](sevenfold.md),
the inner product $\langle X,Y\rangle=-2\kappa ab$ can be given
the opposite sign, for the same input, by first using the prescription
on the reflected $v$ and then reflecting back with $X$ negated.

## 3. Choosing the odd sites and passing to the exact equations

Let the input polynomial have low coefficients $a_k$,
$1\le k<n$. Use the same scaling as in the odd case,
$$
 x_k=\tau^{m-k}B_0^{-k}a_k,\qquad
 B_0=|g|^{-1/m}e^{i\pi/(2m)},\qquad \delta=\tau^{n+1}.
$$
The leading order is $\delta$. For either chosen prescription
solve the linearized even equations with the **full** input.
The formulas of Section 2 are linear in the three indicated
entries of $V$ and still apply. The odd entries of $X$ are all
zero. The odd entries of $Y$ are
$$
 M_1+w_j,\qquad w_j=v_j+\sum_l K_{j-l}X_l,\qquad j\text{ odd}.
$$
By arbitrarily small perturbation of the input, keeping the chosen
leading sector, the largest of the $w_j$ is unique for sufficiently
small $\tau$. Indeed each pairwise difference is a real polynomial
in $\tau$ of degree at most $m-1$ with coefficients linear in
the real and imaginary parts of the input. None is identically
zero as a function of the input. At fixed $\tau>0$ one can
vary $v$ arbitrarily on the odd class with sum zero, keeping its
even entries fixed, so $X$ remains fixed. Avoiding finitely many
proper linear subspaces suffices. Let $j_*$ be the maximizing odd
index, constant for small $\tau$. The gaps are then at least
a positive constant times $\tau^{m-1}$.

In the exact analytic equations of Section 1 require the chosen
three oblique line equations on the even class and $X_j=0$ at
all remaining sites except $j_*$. At $j_*$ prescribe $Y_{j_*}=t$.
The differential in $Y$ is invertible. In fact for the homogeneous
input, the parity sums in (1) force $X_{j_*}=0$ and give the
three-entry pattern on the even sites. The formulas for $a,b,M_0$
then give zero and the prescribed $t=0$ forces $M_1=0$.
Thus these equations have analytic solutions in $x,t$. For all
first variations, the odd parity sum always gives $X_{j_*}=0$
to first order. Hence
$$
                     X_{j_*}=O((\|x\|+|t|)^2).
$$
Set $t=\kappa |X_{j_*}|$. This equation has a solution
$t=O(\delta^2)$ by contraction, since the partial derivative of
$X_{j_*}$ in $t$ vanishes at the origin. This enforces equal levels
at $j_*$ too. Elsewhere on the odd class $Y_j=w_j-w_{j_*}+O(\delta^2)<0$
by the gap estimate. The strict even signs persist by their leading
terms.

The central real residue calculation of Section 4 in
[sevenfold.md](sevenfold.md) now uses the pair $n-1,n+1$.
The only other possible term in the quadratic residue comes from
$n,n$. It contributes zero to the real part because $B_n$ is
purely imaginary to first order. Thus the same nonzero factor
times $\langle X,Y\rangle$ controls the sign, and we choose the
prescription giving positive central sum. All critical values
sum to zero by the missing middle coefficient, so every outer
level is strictly negative. The central scaling still works
since $B_n=O(\tau^{n+1})$. The path and projection estimates are
unchanged. If the pair at $j_*$ stays double, an arbitrarily small
change of the lifted linear coefficient makes all critical points
simple, preserving the zero middle coefficient and all strict sign,
path and slit conditions. This proves the lift.

## 4. Even-site inequalities

For fixed $i$, the right side of (2) is linear in $\cos\theta$
and $\sin\theta$. Thus it suffices to check the two endpoints of
the relevant angle interval, with weak inequality at both and
strict inequality at one, by positive sine interpolation.
At the four endpoints the following table gives the only possible
additional equalities for $j\notin T$.

| $i$ | $\theta$ | zero variable | additional equality $j$ |
|---|---|---|---|
| 0 | $-h$ | $b$ | $-2$ |
| 0 | $0$ | $a$ | none |
| 1 | $0$ | $b$ | $-2$ |
| 1 | $h$ | $a$ | $0$ |

These equalities are exact by reflection about the midpoint of the
two surviving opposite entries of $X$. The cosine values and the
convolution with the odd kernel are symmetric under that reflection,
which matches the listed index with the third, vanishing entry.
For $7\le n<16$ the [replay](evenseven.py) checks $D_i>4$ and all
strict inequalities directly, using the trigonometric and interval
bounds of [sevenfold.py](sevenfold.py).

For $n\ge16$ use $Z(t)$ from (6) of the odd-input argument, even
on $[-\pi,\pi]$ and extended periodically. Let $d_j$ be the average
of $Z(t)\cos((2j-1)t)$ on the $m$-point Fourier grid. Then
$$
 d_j=k_j-k_{j-1}+Z(0)/m,\qquad d_{1-j}=d_j .
$$
This follows by differencing the kernel formula, with the zero term
added and $Z(\pi)=0$. Only the odd-frequency part of $Z$ contributes.
On $[0,\pi/2]$ the replay checks
$$
 \left|\tfrac12(Z(t)-Z(\pi-t))
 -11.6\cos t-.6\cos(3t)-.25\cos(5t)-.15\cos(7t)\right|<.3
$$
on 512 equal intervals, reducing cosine arguments modulo $2\pi$.
The bound extends by symmetry. With
$\alpha=d_1$, $\beta=d_2$, $\gamma=d_3$, discrete orthogonality
therefore gives
$$
 5.5<\alpha<6.1,\qquad 0<\beta<.6,\qquad -.3<\gamma<.425,
 \qquad -.3<d_j<.6\quad(j\not\equiv0,1\pmod n).
$$
We have $D_0=\alpha-\beta$ and $D_1=\alpha-\gamma$.
Write $R=1+2\cos(2h)>2.84$.

* At $i=0,\theta=-h$, outside the stated equality the loss
  $V_0-V_j$ is at least $R(V_0-V_1)$, by comparing distances
  $h,3h,5h$ from the cosine maximum. The coefficient of $a$
  is $\kappa+\alpha-d_{j+1}<7<R(D_0+\kappa)$.
* At $i=0,\theta=0$, the loss $V_0-V_j$ is at least
  $(1+R)(V_0-V_{-1})$. The coefficient of $b$ is
  $2\alpha-d_j-d_{j+1}<2\alpha+.6<(1+R)(D_0-\kappa)$.
* At $i=1,\theta=0$, for $j=0$ the gain is $V_0-V_1$ and
  the coefficient of $a$ is $-(D_0-\kappa)$.
  As $V_1-V_2=R(V_0-V_1)$ and $R(D_0-\kappa)>D_1+\kappa$,
  the result is negative. For $3\le j\le n-3$ the loss
  $V_1-V_j$ is at least
  $2\cos(h)\sin(4h)(V_1-V_2)/\sin(3h)>1.9(V_1-V_2)$.
  The coefficient $\kappa+\alpha+\beta-d_j-d_{j+1}$
  is less than $8<1.9(D_1+\kappa)$.
* At $i=1,\theta=h$, outside the stated equality the loss
  $V_1-V_j$ is at least $R(V_1-V_{-1})$. The coefficient of
  $b$ is $2\alpha+\beta-d_{j-1}-d_j-d_{j+1}$
  and is below $2\alpha+1.5<R(D_1-\kappa)$.

This proves all required strict signs.
