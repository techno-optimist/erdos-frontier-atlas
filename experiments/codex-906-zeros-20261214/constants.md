# The first two constants and the oscillation after normalization

For the [factorial series](fock.md) take $2\le p<\infty$ and put
$$
 C_p(\alpha)=\limsup_{n\to\infty} n^{1/2-1/p}\rho_n,\qquad
 W_p=\sup_{u>0}\frac{\sqrt{u(1+u/p)}}{(1+u)^{3/2-1/p}}.
$$
Here $\rho_n$ is the largest distance to the zeros of derivative
$n$ over the whole plane. These proposed results are for this
family, with no optimization over other entire functions.

* The smallest possible $C_p(\alpha)$ is $W_p\sqrt\pi$, exactly
  for continued fractions eventually all ones.
* The next smallest is $W_p\sqrt{3\pi/(2\sqrt2)}$, exactly
  for continued fractions eventually all twos.
* At $p=2$ we have $W_2=1/\sqrt2$, and the limsup is a limit.
  In particular the two smallest limits are $\sqrt{\pi/2}$ and
  $\sqrt{3\pi/(4\sqrt2)}$.
* At every $p>2$ there is a number $\eta_p>0$ such that for every
  badly approximable phase
  $$
     \liminf_{n\to\infty} n^{1/2-1/p}\rho_n
               \le (1-\eta_p) C_p(\alpha).
  $$
  Even at the best power there is persistent oscillation.

## 1. The geometric constant

For a phase that is not badly approximable we have
$C_p(\alpha)=\infty$ by [the phase converse](phase.md), with
$\rho_n=\infty$ for every $n$ at $p=2$. Assume henceforth that
$\alpha$ is badly approximable. Let
$$
 F(t)=R_{\Lambda(e^t)},\qquad
 \Lambda(Q)=\mathbb Z\,2\pi iQ+
                  \mathbb Z (Q^{-1}-2\pi i\alpha Q),
 \qquad L=\limsup_{t\to\infty} F(t)
$$
where $R$ denotes the Euclidean covering radius. For $t\ge0$ the
shortest vector is bounded away from zero by bad approximability.
Thus $F$ is bounded above and below by positive constants by
[the lattice argument](spiral.md). Also $\log F$ is 1-Lipschitz
since translation by $s$ of the argument acts on the lattice by
$g_s=\operatorname{diag}(e^{-s},e^s)$.

Write $W(u)$ for the expression defining $W_p$ and
$s(u)=\tfrac12\log[u(1+u)/(1+u/p)]$. Section 6 of
[the leading constants on circles](lines.md) with $x=nu$ gives
$$
 n^{1/2-1/p}\rho_n\sim
      \sup_{u\ge1/n} W(u)F(\tfrac12\log n+s(u)).                   \tag{1}
$$
Only the bounded-lattice proof of that note is needed here.
Values with bounded $Q$ are negligible as $n\to\infty$, since
$Q^2\ge nu$ and $W(u)\to0$ at zero. Therefore
$$
                       C_p(\alpha)=W_p L .                       \tag{2}
$$
For the lower bound, for each fixed $u>0$ the mesh of
$\tfrac12\log n+s(u)$ tends to zero, so its samples of $F$ have
limsup $L$. At $p=2$, $W(u)$ increases to $1/\sqrt2$, and for
each $n$ we can let $u\to\infty$ in the supremum in (1), obtaining
a lower bound $L/\sqrt2$. Thus the normalized sequence converges.
For $p>2$, differentiating $W(u)^2$ gives a derivative with sign
$$
 p-2(p-2)u-(p-2)u^2/p.
$$
Hence the unique maximum is at
$u_*=p(\sqrt{(p-1)/(p-2)}-1)$, and $W$ vanishes at both ends.

## 2. Rectangles along the lattice trajectory

Write $p_i/q_i$ for the convergents of $\alpha$ and
$e_i=\alpha q_i-p_i$. At all sufficiently late indices put
$$
 a=a_{i+1},\quad y=q_{i-1}/q_i,\quad x=|e_{i+1}|/|e_i|,
 \qquad h_{i,m}=(m+y)(a+x-m),\quad 0\le m\le a
$$
for integer $m$. We claim
$$
 L^2=\frac{\pi}{2}\limsup_{i\to\infty}
        \max_{0\le m\le a_{i+1}}
                     \left(\sqrt{h_{i,m}}+1/\sqrt{h_{i,m}}\right).
                                                                    \tag{3}
$$
In the lattice at $Q=e^t$ use vectors
$$
 V_i=(q_i/Q,-2\pi Q e_i),\qquad U_m=V_{i-1}+mV_i .
$$
The pair $V_i,U_m$ is a basis by the determinant identity.
Their first coordinates are positive, and the second coordinates
have opposite signs since $|e_{i-1}|=(a+x)|e_i|$. They are
perpendicular at a unique positive $Q$ given by
$$
 4\pi^2 Q^4= \frac{q_i^2(m+y)}{|e_i|^2(a+x-m)} .
$$
These values increase with $m$. The last value for index $i$
is the first for $i+1$, and they tend to infinity. At perpendicularity
the ratio of lengths $|U_m|/|V_i|$ is $\sqrt{h_{i,m}}$ by comparing
the products of the absolute coordinates. The lattice is rectangular,
of area $2\pi$, so its squared covering radius is $\pi/2$ times
the sum of this ratio and its reciprocal.

Between successive values use the triangle with edge lengths
$|V_i|,|U_m|,|U_{m+1}|$. It and a congruent triangle split a basis
parallelogram, so the lattice covering radius does not exceed
its circumradius. Indeed for a point in a triangle, the average
squared distances to the vertices with its barycentric weights
equals the squared circumradius minus the squared distance to the
circumcenter. This circumradius is a constant times the product
of the three edge lengths since the area is fixed. It is log-convex
in $t$, since the lengths have the form
$\sqrt{c_1e^{-2t}+c_2e^{2t}}$. At both endpoints the triangle
is right and its circumradius equals the lattice covering radius.
Thus the maximum is at an endpoint, proving (3).

For each $i$, $y=[0;a_i,\ldots,a_1]$ and
$x=[0;a_{i+2},a_{i+3},\ldots]$ by the convergent recurrences.
If the digits eventually equal one, $x,y$ tend to $(\sqrt5-1)/2$.
Both products $h_{i,m}$ tend to one, and this realizes
$L=\sqrt\pi$, the smallest possible value in (3).
If the digits eventually equal two, $x,y\to\sqrt2-1$ and the three
products tend to $1,2,1$. This gives $L^2=3\pi/(2\sqrt2)$.

In every other bounded-digit case, infinitely often $h_{i,1}$
exceeds two by a fixed amount. Indeed infinitely many digits
$a\ge3$ give $(1+y)(a+x-1)$ uniformly above two since $x,y$ are
bounded away from zero. Otherwise infinitely many transitions
$1\to2$ give $a=2$, $y\ge1/2$ and $x\ge4/11$. The last inequality
uses that a continued fraction $[0;b_1,b_2,\ldots]$ with all digits
one or two is between $1/3$ and $3/4$, so is also at least
$1/(2+3/4)$. Thus the product is at least $45/22$. This proves
the first two assertions by (2)–(3).

## 3. Oscillation for $p>2$

There exists an absolute $\varepsilon>0$ such that for every plane
lattice $\Gamma$ of area $2\pi$,
$$
 \min_{|t|\le1}R_{g_t\Gamma}
                 \le(1-\varepsilon)\max_{|t|\le1}R_{g_t\Gamma}.     \tag{4}
$$
Suppose otherwise and take a sequence with the ratio tending to
one. If the shortest lengths stay bounded away from zero, pass
to converging bases by the reduction in [the spiral note](spiral.md).
The covering radii converge uniformly on this interval, by the
linear maps tending uniformly to the identity between corresponding
lattices. A limit lattice would have constant covering radius
throughout the interval.

This is impossible. At every time the covering radius is the
circumradius of a nondegenerate triangle of lattice points.
In fact a farthest point between lattice points has at least three
nearest points, since with at most two we can move a little to
increase the distance to both, using a perpendicular direction
when necessary. All others have a strict gap by discreteness.
Three points on a circle are noncollinear. For each of the countably
many triangles the logarithm of its circumradius under $g_t$ is
strictly convex by the product formula, because some edge has both
coordinates nonzero. Thus each triangle can give a prescribed value
at most twice.

If along a subsequence the shortest lengths instead tend to zero,
choose shortest vectors with directions tending to a unit vector
$v$. Their images remain shortest for $|t|\le1$ since a nonparallel
vector initially has length at least $2\pi$ divided by the shortest
length. The row comparison of (3) in [the circle estimate](lines.md)
now gives, uniformly in $t$,
$$
 \frac{R_{g_t\Gamma}}{R_\Gamma}\ \longrightarrow\ \frac1{|g_t v|}.
$$
This function is nonconstant, again a contradiction. This proves (4).

By (4) there are arbitrarily late times $t_j$ at which
$F(t_j)\le(1-\varepsilon/2)L$. The Lipschitz bound for $\log F$
extends this to $F\le(1-\varepsilon/4)L$ throughout a fixed
neighborhood of $t_j$, independently of $\alpha$. Choose $n_j$
nearest $e^{2(t_j-s(u_*))}$. In (1) for these orders, all $u$ in a
fixed neighborhood of $u_*$ depending only on $p$ place the argument
of $F$ in that time neighborhood eventually. Outside it, $W(u)$
is at most $(1-\delta_p)W_p$ for some $\delta_p>0$, while the
limsup of the $F$ factor at arguments tending to infinity is at
most $L$. Bounded arguments contribute negligibly as before.
This proves the claimed uniform relative oscillation.

## Context

The varying lattices are related to the classical geometry of the
Fermat spiral and its continued-fraction transitions. See
[Bacher, *On geodesics of phyllotaxis*](https://www.numdam.org/item/CML_2014__6_1_3_0.pdf)
and [Tevet, *Chabauty Limits of Fermat Spirals*](https://arxiv.org/abs/2506.22863).
The claims here concern the leading constants for zeros of the
factorial series across derivative orders. No priority is asserted.
