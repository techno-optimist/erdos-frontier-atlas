# A sharp obstruction from local quadratic approximation

The [universal lower bound](universal.md) can be raised to the best
quadratic-phase constant for a wider class. The coefficients may
vanish, the curvatures can vary, and the local approximations need
only hold in mean square. The proof uses two observations.
A slowly moving lattice must become rectangular or develop arbitrarily
short vectors. In either case the angles displaying a large hole in
the Gaussian model carry enough of its mean square to survive the
approximation.

Let $2\le p<\infty$, $\beta=1-1/p$, $\gamma=1/2-1/p$. Consider
$$
 f(z)=\sum_{k\ge0} e^{G_k} c_k\,\frac{z^k}{(k!)^{1/p}},
 \qquad G_k\in\mathbb R,\qquad \sup_k |c_k|<\infty .
$$
Use forward differences $\Delta$ and assume $G_k=o(k)$,
$\Delta^2G_k=o(1/k)$. One can simply take $G_k=0$.

Assume there are complex $b_k$ with $0<c\le |b_k|\le C$ and real
$\xi_k,\alpha_k$ such that, for each fixed $A>0$,
$$
 \frac1{\sqrt k}\sum_{|h|\le A\sqrt k}
  \left|c_{k+h}- b_k e^{i\xi_k h+\pi i\alpha_k h^2}\right|^2
                        \longrightarrow0.                         \tag{1}
$$
For instance take $c_k=e^{2\pi i\phi(k)}$ for a real $C^3$ function
with $\phi'''(x)=o(x^{-3/2})$, by Taylor's theorem. This allows a
term of degree $4/3$, or $x\log x$, in addition to a quadratic.
Arbitrary bounded changes on $o(\sqrt k)$ indices per indicated
window are allowed. No Diophantine hypothesis is imposed.

Let $\rho_n$ denote the supremal distance to the zeros of $f^{(n)}$
over the plane. Then $\log M_f(R)\sim R^p/p$ and
$$
 \boxed{\displaystyle
    \limsup_{n\to\infty} n^\gamma\rho_n\ge\sqrt\pi W_p,\qquad
    W_p=\sup_{u>0}\frac{\sqrt{u(1+u/p)}}{(1+u)^{3/2-1/p}}.}        \tag{2}
$$
This is sharp by the eventually all-ones phases of
[the constants note](constants.md). We also give a nonquadratic
equality example with infinitely many omitted coefficients.
The unrestricted case remains open.

## 1. The curvatures vary slowly

For every fixed $d\ge1$,
$$
                  k\|\alpha_{k+d}-\alpha_k\|_{\mathbb R/\mathbb Z}
                       \longrightarrow0 .                         \tag{3}
$$
Indeed compare the two approximations on $1\le h\le3H$ with
$H=\lfloor\sqrt k/4\rfloor$, at common indices $k+h$.
The mean square of their difference tends to zero. Their moduli
differ by $o(1)$ and are bounded below, so the quotient of their
unit phases $u_h$ has mean absolute difference $o(1)$ from 1.
For any $1\le j,l\le H$, the expression
$$
       u_{h+j+l}\overline{u_{h+j}u_{h+l}}u_h
            = e^{\pm 2\pi i(\alpha_{k+d}-\alpha_k)jl}
$$
is independent of $h$. Its distance from 1 is $o(1)$ uniformly
in $j,l$ by averaging the four individual errors over $1\le h\le H$.
If all multiples up to $H$ of a real $v$ have distance at most
$\epsilon<1/4$ from integers, then $\|v\|\le\epsilon/H$,
since the successive representatives in $[-\epsilon,\epsilon]$
differ by the same lift of $v$. Applying this twice proves (3).

The growth formula follows by the Stirling majorant as in the
[universal argument](universal.md). For the lower estimate (1)
gives at least one $|c_{k+h}|\ge c/2$ with $|h|\le\sqrt k$,
so use Cauchy's inequality with $k=\lfloor R^p\rfloor$.
Also $\Delta G_k=o(1)$ by comparing with the mean of the next $k$
first differences, using both hypotheses on $G_k$.

## 2. An approximation averaged over the angle

Take $m=\lfloor nu\rfloor$ for fixed $u>0$, put $k=n+m$ and
$$
 Q=(1/m-\beta/k)^{-1/2},\qquad r=m k^{-\beta}e^{-\Delta G_k},
 \qquad \alpha=\alpha_k .
$$
Thus $m\le Q^2\le pm$ and $n^\gamma r/Q\to W(u)$, the function in
(2). At $z=r e^{i\vartheta+w/Q}$ write
$$
 H_h=G_{k+h}+\beta\log((k+h)!)-\log((m+h)!)+(m+h)\log r .
$$
Normalize by dividing $f^{(n)}(z)$ by
$\sqrt Q\, b_k e^{H_0+i m\vartheta+m w/Q}$. Its zeros in the
chart are unchanged. Put $\omega=\vartheta+\xi_k$ and
$$
 T_\omega(w)=Q^{-1/2}\sum_{h\in\mathbb Z}
      e^{\pi i\alpha h^2+i h\omega} e^{-h^2/(2Q^2)+h w/Q}.
$$
If the normalized function is $T_\omega+E_\vartheta$, then for
each fixed $K$,
$$
    \int_0^{2\pi}\sup_{|w|\le K}|E_\vartheta(w)|^2\,d\vartheta
                         \longrightarrow0.                        \tag{4}
$$

To see this, $\Delta H_0=O(1/m)$ and
$$
 \Delta^2 H_h=\Delta^2 G_{k+h}
   +\beta\log(1+1/(k+h+1))-\log(1+1/(m+h+1)).
$$
Hence $H_h-H_0=-h^2/(2Q^2)+o(1)$ uniformly on bounded ranges of
$h/Q$, by summation. The second differences are strictly negative
for all $h\ge-m$ once $n$ is large, and at most $-c_p/Q^2$ on
$|h|\le m/2$. Thus the amplitudes after division by $e^{H_0}$
are bounded by $C_p e^{-c'_p(h/Q)^2}$ on this last range, with
exponentially small geometric tails farther out. These bounds
allow the factor $e^{(K+1)|h|/Q}$ with a corresponding adjustment
of constants. At each $|w|\le K+1$ apply Parseval in $\vartheta$.
On $|h|\le A Q$ the discrepancy tends to zero in normalized
mean square by (1), $Q\asymp_u\sqrt k$, and the amplitude
approximation. The remaining sum of squares tends uniformly to
zero as $A$ increases by the tail bounds. Integrate also in $w$
and apply the disk submean inequality on unit disks to get (4).

## 3. Detecting large holes

Use the lattice $\Lambda$ generated by $2\pi iQ$ and
$Q^{-1}-2\pi i\alpha Q$, with shortest length $\lambda$ and
covering radius $R$. We divide into two cases along the sampled orders.

**A subsequence has $\lambda\to0$.** Take a shortest primitive vector
$q/Q-2\pi i Q(q\alpha-a)$ with $q>0$, possible for large $Q$.
Put
$$
 A=1-2\pi i(\alpha-a/q)Q^2,\qquad
 D=Q/(q|A|)=1/\lambda,\qquad \omega=\pi a+2\pi(b+\zeta)/q
$$
with $b\in\mathbb Z$, $|\zeta|\le1/2$. The cyclic Fourier and
Poisson computation of [the phase note](phase.md) gives
$$
 T_\omega(w)=\sqrt{2\pi Q/A}\sum_{v\in\mathbb Z}
       b_v'\exp\left(\frac{(w+2\pi i Q(v+\zeta)/q)^2}{2A}\right),
                  \qquad |b_v'|=q^{-1/2}.
$$
On $|w|\le K$ each term including its prefactor has modulus between
$$
 \sqrt{2\pi D}\exp\big(-2\pi^2 D^2(v+\zeta)^2
               \ \pm (2\pi K D|v+\zeta|+K^2/2)\big).
$$
When $|\zeta|\le1/D$, the central term is bounded below by
$c_K\sqrt D$ throughout the disk, and all other terms together
are $o(\sqrt D)$. These angles have measure $4\pi/D$ in one period.
By (4), some such angle therefore gives a zero-free chart for
$f^{(n)}$. It contains the disk of radius $K r/(2Q)$ about its
center for large $n$. Taking $K$ arbitrarily large gives infinite
limsup in (2).

**The shortest length stays bounded below.** Then $R$ is bounded
above and below. The simple zero lattice of $T_\omega$ is a
translate of $\Lambda$ moving by $-iQ\omega$, and the model has
uniform lower bounds off fixed neighborhoods of its zeros, by
[the lattice estimate](spiral.md), Sections 1–2. For each fixed
small $\epsilon>0$, a set of angles of measure bounded below
independently of $n$ brings the origin within $\epsilon$ of a
farthest point of the translated lattice. Indeed choose a disk of
radius $\epsilon$ about such a point at $\omega=0$, embedded in
the torus by the shortest length bound. Its fraction of area
is $\epsilon^2/2$. Uniform area on that torus is sampled by
$$
       X+iY,\qquad 0\le X<1/Q,\quad 0\le Y<2\pi Q
$$
with uniform independent coordinates. Replacing $X$ by zero moves
the sampled point by at most $1/Q$. Thus with probability at least
$\epsilon^2/8$ the vertical sample is within $\epsilon$ of the
point, using the disk of half the radius first.

At these angles the whole chart $|w|\le R-2\epsilon$ is separated
from every model zero by at least $\epsilon$. Use (4) with fixed
$K>\sup R$ to find one such angle with uniformly small error.
Thus $\rho_n\ge (r/Q)(R-2\epsilon-o(1))$ by the local logarithm.

## 4. Rectangles are unavoidable

In the second case interpolate $Q$ and the lifts of $\alpha_k$
linearly between integer samples indexed by $n$, taking a nearest
lift each time. Consecutive $Q$ have ratio tending to one.
Consecutive phases differ by $o(1/n)$ modulo one by (3), since
$k$ changes by a bounded amount. Thus each intermediate lattice
differs from the earlier sample by a linear map tending to the
identity. Its diagonal entries are the ratio of the widths and
its inverse, and its off-diagonal entry is bounded by $2\pi$
times the product of the widths times the change in phase.
The shortest length remains bounded below.

This continuous path encounters an orthogonal basis arbitrarily
late. Otherwise choose a shortest vector $v$ at one late time
and complete it to a basis $v,w$. Subtract an integer multiple of
$v$ from $w$ so that $-|v|^2<v\cdot w<0$.
Equality at an endpoint would give an orthogonal basis.
Since $|w|\ge|v|$, the three vectors $v,w,-v-w$ have all pairwise
inner products strictly negative. Keep their integer coordinates
in the moving basis fixed. Their inner products must stay strictly
negative, since every two of these vectors form a basis. But
their horizontal components all tend to zero, while their lengths
stay bounded away from zero. Two of the three must then have
vertical components of the same sign and positive dot product,
a contradiction.

A rectangular lattice of area $2\pi$ has covering radius at least
$\sqrt\pi$. The vanishing distortion between samples therefore
gives $\limsup R\ge\sqrt\pi$ at the sampled orders. Apply Section 3,
then take $\epsilon\downarrow0$ and the supremum over fixed $u$
to prove (2).

## 5. A nonquadratic example attaining equality

Take $G_k=0$, $\theta$ with continued fraction eventually all ones,
and
$$
        c_k=\mathbf1_{\{k\text{ is not a square}\}}\,
                   \exp(\pi i\theta k^2+2\pi i\sqrt k).
$$
Condition (1) holds by expanding $\sqrt{k+h}$ to first order.
There are only $O_A(1)$ squares in the indicated window.

Here (4) improves to uniform convergence of the chart error to
zero even when $n,m\to\infty$ independently. Indeed use
$\alpha=\theta$ and the same linear expansion for the extra phase.
The [factorial approximation](fock.md), Section 2, handles the
unperturbed sum with this adjusted angle. On $|h|\le m/2$ the
extra phase error is at most $C h^2/k^{3/2}$, costing at most
$O_K(Q^{5/2}/k^{3/2})=o(1)$ in the normalized absolute sum.
The omitted squares cost $O_K(Q^{-1/2})$, since their spacing is
at least a constant times $\sqrt k$ here and the scaled amplitudes
have Gaussian tails. The remaining range is exponentially small.

Thus the [bounded lattice argument](lines.md), Section 1, gives
the matching circle upper bound $(1+o(1))rR/Q$ when $n,m\to\infty$.
Successive log radii have increments $O(1/m)$, so the intervening
radii cost only another $O(r/m)=o(r/Q)$. The region with bounded
$m$ contributes $O(n^{-\beta})$ by moving to a fixed sufficiently
large $m$. Finally $n^\gamma r/Q=W(m/n)$, and the limiting upper
covering radius of this fixed-phase lattice as $Q\to\infty$ is
$\sqrt\pi$ by [the constants note](constants.md). This gives
the matching upper bound.
