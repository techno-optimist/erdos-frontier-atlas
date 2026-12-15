# Strict improvement of the unrestricted lower bound

Here is a rigidity argument for the lower end of the interval in
[the universal bound](universal.md). Fix $2\le p<\infty$ and put
$$
 \beta=1-1/p,\quad \gamma=1/2-1/p,\quad
 B=\sqrt{4\pi/(3\sqrt3)},\qquad
 W_p=\sup_{u>0} W(u),\qquad
 W(u)=\frac{\sqrt{u(1+u/p)}}{(1+u)^{3/2-1/p}} .
$$
For a transcendental entire function $f$, write $\rho_n$ for the
supremal distance to the zeros of $f^{(n)}$ over the plane.

**Proposed strict bound.** There exists $\epsilon_p>0$ such that
every such function of finite positive type
$T=\limsup_{r\to\infty}p\log M_f(r)/r^p$ satisfies
$$
              \limsup_n n^\gamma\rho_n
                \ \ge\ (1+\epsilon_p)T^{-1/p}B W_p .             \tag{1}
$$
No effective value of $\epsilon_p$ is obtained. This is a statement
about the limsup because it involves two derivative orders.
After dilation it suffices to treat $T=1$.

The argument has three parts. At a point of near-maximal growth
the local limit has Gaussian growth. An optimal covering by its zeros
forces an equilateral triangular lattice. Passing to a later derivative
stretches that lattice, producing a hole that is strictly too large.

## 1. Rigidity at the covering density

**Lemma.** Suppose $g$ is entire with $g(0)=1$ and
$$
                |g(w)|\le\exp((\Re w)^2/2).
$$
If every point is within $B$ of a zero of $g$, the zeros are simple
and form a translate of an equilateral triangular lattice of area
$2\pi$ per point. For every period $\lambda$ of this lattice,
$$
        g(w+\lambda)=C_\lambda e^{(\Re\lambda)w}g(w)
                    \quad(C_\lambda\ne0).                        \tag{2}
$$

For $L_r(w)=\log^+(r/|w|)$, Jensen's formula gives
$$
  2\pi\sum_{v}m_v L_r(v)\le \pi r^2/2=\int_{\mathbb C} L_r\,dA,    \tag{3}
$$
where $v$ runs over distinct zeros with multiplicities $m_v$.
In particular the count in $|w|\le r$ is $O(r^2)$ by using $2r$.

Triangulate the distinct zeros by empty circumdisks, allowing other
zeros on their boundaries. Each circumradius is at most $B$. Here
are details for a locally finite triangulation. For large $R$
use the zeros in $|w|\le3R$. Their convex hull contains $|w|\le R$
by the covering assumption applied at radius $2R$ in every direction.
Project the lower faces of the convex hull of the lifts
$(\Re v,\Im v,|v|^2)$ and triangulate each polygon. The supporting
planes give empty circumdisks by completing the square, and every
point occurs as a vertex by strict convexity. A triangle meeting
$|w|\le R$ at $w_0$ has circumcenter at distance at most $2B$ from
$w_0$. Otherwise moving $2B$ from $w_0$ toward the center gives a
point whose closed $B$-disk is strictly inside the circumdisk,
contradicting the covering since this smaller disk lies in $|w|\le3R$.
Now covering at the circumcenter gives radius at most $B$.
Thus the triangles meeting a fixed compact disk are drawn from
finitely many possibilities. Pass to a stabilizing diagonal subsequence.

Every triangle $P$ has area $|P|\le 3\sqrt3 B^2/4=\pi$.
Write $\delta_P=\pi-|P|$, let $b$ be its barycenter and
$\theta_i$ its angles at vertices $v_i$. For any function $U$ put
$$
           E_P(U)=\sum_{i=1}^3\theta_i U(v_i)-\int_P U\,dA .
$$
Its constant moment is $\delta_P$. Its first moment about $b$ and
the trace-free part of its second moment about $b$ are both
$O(\sqrt{\delta_P})$, with absolute constants. Indeed the area at
circumradius $a$ is $2a^2\prod_i\sin\theta_i$. Since
$(\log\sin t)''\le-1$,
$$
 \frac{|P|}{\pi}\le
 \frac{a^2}{B^2}\exp\left(-\tfrac12\sum_i(\theta_i-\pi/3)^2\right).
$$
Thus for small $\delta_P$ the radius and angles differ from those
of the maximal equilateral triangle by $O(\sqrt{\delta_P})$.
The vertices after rigid motion do too, by the arcs they cut on
the circumcircle. The moments depend smoothly on these data
(use an affine image of a fixed triangle for the integrals).
The specified moments vanish at the equilateral triangle by
rotation symmetry. For $\delta_P$ bounded below, bounded diameter
suffices.

To use (3), smooth its outer boundary by setting
$$
                   U_R=R^{-1}\int_R^{2R} L_t\,dt .
$$
The angle sum around each vertex is $2\pi$, so
$$
          \sum_P E_P(U_R)+2\pi\sum_v (m_v-1)U_R(v)\le0.          \tag{4}
$$
For every fixed triangle,
$E_P(U_R)=\delta_P\log R+O_P(1)$ as $R\to\infty$.
The origin presents no difficulty since no vertex is zero and
the logarithm is locally integrable.


We show that the total negative contribution from all triangles
is $O(1+\log\log R)$. The number meeting a disk of radius $r$
about zero, $r\ge1$, is $O(r^2)$ by (3), bounded diameter and the
planar triangle count on the vertices within $r+2B$.
For $r=|b|$ between a large absolute constant and $R/2$,
$U_R$ is harmonic near $P$, with derivatives of orders $j=1,2,3$
bounded by $O(r^{-j})$ there. Taylor expansion about $b$ and the
two moment estimates give
$$
 E_P(U_R)\ge\delta_P U_R(b)
        -O(\sqrt{\delta_P}/r+r^{-3})
    \ \ge -O\left(\frac1{r^2\log(R/r)}+r^{-3}\right).
$$
The trace of the quadratic term vanishes by harmonicity. The last
bound follows by completing a square and using $U_R(b)\ge\log(R/r)$.
Summing on dyadic annuli gives $O(1+\log\log R)$, since on
$R/2^{j+1}\le r\le R/2^j$ the first term costs $O(1/j)$.

For $R/2\le r\le 3R$ the gradient is Lipschitz on each triangle
with constant $O(R^{-2})$, and
$|\nabla U_R(b)|\le C\sqrt{U_R(b)}/R$. Indeed the radial profile
at $t=|w|/R$ is $\int_1^2\log^+(s/t)\,ds$, with derivative
$-1/t$ up to 1, $-(2-t)/t$ from 1 to 2 and zero thereafter.
The profile vanishes quadratically at 2 from the left.
First-order Taylor expansion therefore gives
$$
 E_P(U_R)\ge\delta_P U_R(b)
      -O(\sqrt{\delta_P U_R(b)}/R+R^{-2})\ge-O(R^{-2}).
$$
This region costs $O(1)$ after summing. All farther triangles
contribute zero, and the finitely many near zero have bounded
negative parts. This proves the claimed bound.

By (4) any one positive $\delta_P$ or any multiple zero would now
give a contradiction as $R\to\infty$. Thus every triangle is
equilateral of area $\pi$, and the triangulation is the regular
one by continuation across edges.

The periodicity in (2) follows by comparison with a theta function.
Rotate the lattice so a primitive vector is vertical.
Its generators can then be written $2\pi iQ,\ Q^{-1}-2\pi i\alpha Q$
for $Q>0$, $\alpha$ real. The calculation in Section 1 of
[the lattice estimate](spiral.md) gives a theta function with
simple zeros in one translate of that lattice and modulus periodic
after multiplication by $e^{-(\Re w)^2/2}$. Only the periodicity
and cell count are needed, valid for any such $Q,\alpha$.
Multiplying the function itself by $e^{-w^2/4}$ changes the weight
to $e^{-|w|^2/4}$. We can now rotate freely and translate by $v$
using $F(w-v)e^{\bar v w/2-|v|^2/4}$ to align the zero sets.
Multiply back by $e^{w^2/4}$. The quotient of $g$ by this aligned
function is entire and bounded off fixed small disks about the zeros
by the growth bound and periodicity. It is bounded inside too by
the maximum principle. Thus it is constant. Periodicity of the
weighted modulus gives (2) by taking the modulus of the quotient
of its two sides. This proves the lemma.

## 2. A local limit selected at a maximum

Suppose (1) fails. Choose $f_j$ of type $T=1$ with
$$
               n^\gamma\rho_n(f_j)\le BW_p+2/j
                         \quad(n\ge n_0(j)).                     \tag{5}
$$
For $p>2$ take $u_j=u_*=p(\sqrt{(p-1)/(p-2)}-1)$, the maximizer
of $W$. For $p=2$ take $u_j=j$. In either case $W(u_j)\to W_p$.
Put $r_j=u_j/(1+u_j)^\beta$, and let
$$
       \ell_j(v)=L(r_j e^v),\qquad
       \Phi_j(v)=\ell_j(v)+(u_j/j)v^2
$$
with $L$ from Section 1 of [the universal estimate](universal.md).
Its formulas give
$$
 \ell'_j=x,\qquad \ell''_j=x(1+x)/(1+x/p),\qquad
             r_j e^v=x/(1+x)^\beta .
$$
Thus $x(0)=u_j$, and on $|v|\le1$ we have $x\asymp_p u_j$ and
$|\ell_j'''|=O_p(u_j)$ by differentiation.

For each fixed $j$ use the exposed Taylor coefficient in that
section to choose an arbitrarily large $n=n_j\ge n_0(j)$ with
$n_j\to\infty$, such that for $|v|\le1$,
$$
 \frac1n\log |f_j^{(n)}(z)|-\beta\log n
 \le\ell_j(v)+u_j/j^3,\qquad |z|=n^{1/p}r_j e^v,
$$
with the reverse estimate using $-u_j/j^3$ at some point on the
circle $v=0$. No uniform error estimate in $j$ is needed.
Maximize the left side minus $\Phi_j(v)$ over this annulus at
$z=z_j$, with radial parameter $v=v_j$. Then $|v_j|\le\sqrt2/j$.
Put
$$
 m=n\Phi_j'(v_j),\qquad Q^2=n\Phi_j''(v_j),\qquad
                 A=\lim_j m/Q^2 .
$$
Here $m$ is real, $m/(nu_j)\to1$, and
$$
 A=\lim_j\frac{1+u_j/p}{1+u_j}>0,\qquad
                 n^\gamma |z_j|/Q\longrightarrow W_p .           \tag{6}
$$

The entire functions
$$
       g_j(w)=\frac{f_j^{(n)}(z_j e^{w/Q})}{f_j^{(n)}(z_j)}
                          e^{-mw/Q}
$$
equal 1 at zero. Maximality and Taylor expansion of $\Phi_j$ give
$|g_j(w)|\le\exp((\Re w)^2/2+o(1))$ on fixed disks, by the
third-derivative bound above. Take a locally uniform subsequential
limit $g$. Every point of the $w$-plane is within $B$ of a zero
of $g$. Indeed apply (5) at the corresponding point of the chart.
The local logarithm and (6) give a zero of $g_j$ at chart distance
at most $B+o(1)$, and a cluster point of such zeros is a zero of
$g$. The lemma applies.


## 3. The next derivative on a macroscopic scale

Fix $0<c<1/10$, take $l=\lfloor cm\rfloor$ and write $c_j=l/m$.
Consider $f_j^{(n+l)}$ in the chart $z_j(1-c_j)e^{w/Q}$.
By Cauchy's formula on a circle of radius $c_j |z_j|$ around
that point, after multiplication by a nowhere-zero holomorphic
factor, the new function is
$$
 \frac{\sqrt m}{2\pi}\int_{-\pi}^{\pi}
  g_j(Q\log D)\exp\{m\log D-i l t-m(1-c_j)w/Q\}\,dt,
     \qquad D=(1-c_j)e^{w/Q}+c_j e^{it}.                          \tag{7}
$$
The logarithm is principal on each fixed $w$-disk for large $j$.
The factor multiplying the derivative is
$\sqrt m(c_j z_j)^l e^{-m(1-c_j)w/Q}/(l!\,f_j^{(n)}(z_j))$.

For $t=y/\sqrt m$ with bounded $y$ the two arguments converge to
$$
 Q\log D\to (1-c)w+i c y/\sqrt A,\qquad
 m\log D-i l t-m(1-c_j)w/Q\to
                \tfrac12 c(1-c)(\sqrt A w-i y)^2 .
$$
The integrand after this change is dominated by $C_K e^{-a_c y^2}$
on $|w|\le K$, with $a_c>0$. To see it put $a=(1-c_j)e^{\Re w/Q}$.
Then
$$
 |D|^2=(a+c_j)^2-2a c_j(1-\cos(t-\Im w/Q)).
$$
All log radii $v_j+\log|D|$ stay inside $[-1,1]$. Also
$\log|D|\le\log(a+c_j)-b_c(t-\Im w/Q)^2$ for fixed $b_c>0$.
Apply maximality directly to the derivative ratio in (7), using
$n\Phi_j'\gg_p m$ throughout this range. At $\log(a+c_j)$ the
change in $n\Phi_j$ is $m(1-c_j)\Re w/Q+O_K(1)$ and the first
term is canceled by the normalization. This gives the majorant
since $\sqrt m/Q$ stays bounded.

Thus (7) converges locally uniformly. In the limiting integral
translate $y$ by $-i\sqrt A w$ and use the bound on vertical
strips for $g$ to discard the two ends. Up to a positive scalar this
gives
$$
 G_s(w)=\frac1{\sqrt{2\pi}}\int_\mathbb R e^{-y^2/2}
          g(w+i\sqrt s\,y)\,dy,\qquad s=\frac{c}{A(1-c)} .
$$
This entire function is nonzero as a function. If it vanished on
the imaginary axis, the bilateral Laplace transform of
$e^{-t^2/(2s)}g(it)$ would vanish for all real arguments, hence
identically. Fourier uniqueness would contradict $g(0)=1$.

For every period $\lambda$ in (2), with $a=\Re\lambda$, completion
of the square in this integral using (2) gives
$$
             G_s(w+\lambda+s a)=C'_\lambda e^{aw}G_s(w).
$$
The contour shift again uses boundedness on vertical strips.
Consequently the zeros are a translate of the lattice obtained
by stretching the real coordinate by $1+s$. Indeed, for a positive
basis $\lambda_1,\lambda_2$, write $a_i=\Re\lambda_i$ and
$\omega_i=\lambda_i+s a_i$. The integral of $G_s'/G_s$ around
a cell avoiding zeros on its boundary equals
$a_1\omega_2-a_2\omega_1=2\pi i$. Thus there is exactly one zero
per cell, counted with multiplicity.

## 4. A contradiction from the deformed triangle

Applying (5) at order $n+l$ and passing to the limit in (7) as
in Section 2, the covering radius of this stretched lattice
multiplied by
$$
               (1-c)d,\qquad
       d=\begin{cases}
              (1+u_* c)^\gamma & p>2,\\
              1 & p=2
          \end{cases}
$$
is at most $B$, by (6). Equivalently the original triangular lattice,
whose radius is exactly $B$, has covering radius at most $B$ after
diagonal scaling by
$$
     X=d(1+a c),\qquad Y=d(1-c),\qquad a=A^{-1}-1.
$$
We show this is impossible for sufficiently small positive $c$,
regardless of the initial orientation.

Take one elementary equilateral triangle. At zero deformation
its circumcircle contains no further lattice point even on the
boundary. This remains true for small $c$ by continuity and
discreteness, since the singular values of the scaling stay
bounded away from zero. Its deformed circumradius is therefore
a lower bound on the new covering radius. Put $t=\frac12\log(X/Y)$.
The log ratio of the two circumradii is
$$
       \tfrac12\log(XY)+\tfrac32 t^2+O(t^3).
$$
Indeed the uniform scale is $\sqrt{XY}$. The remaining diagonal
map preserves area, so the circumradius scales by the product of
the three length ratios. Each log length ratio at direction
$\theta$ is
$$
 \tfrac12\log(\cosh 2t+\cos(2\theta)\sinh 2t)
 = \cos(2\theta)t+(1-\cos^2(2\theta))t^2+O(t^3).
$$
For the three directions spaced by $\pi/3$ the cosines sum to
zero and their squares sum to $3/2$.

For $p=2$ we have $a=1$ so the log ratio is $c^2+O(c^3)$.
For $p>2$ the value of $u_*$ gives
$$
 a=p-1-\sqrt{(p-1)(p-2)}\in(1/2,1),\qquad
 2\gamma u_*=1-a,\qquad a^2=(p-1)(2a-1).
$$
Thus the linear term in the log ratio vanishes. Its quadratic
coefficient is
$$
 \frac38(1+a)^2-\frac{1+a^2}{4}-\frac{\gamma u_*^2}{2}
            =\frac{3+2a-a^2}{8}>0 .
$$
In either case a strictly larger radius follows. This contradicts
(5) and proves (1).
