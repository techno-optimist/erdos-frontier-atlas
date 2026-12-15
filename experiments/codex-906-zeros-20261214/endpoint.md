# At order two, near equality once forces larger holes later

Let $f$ be transcendental entire with
$0<T=\limsup_{r\to\infty}2\log M_f(r)/r^2<\infty$.
Write $\rho_n$ for the supremal distance to the zeros of $f^{(n)}$
over the plane, and put $R_0=\sqrt{2\pi/(3\sqrt3\,T)}$.

**Claim.** If for any one $n_0\ge0$,
$\rho_{n_0}\le(1+10^{-84})R_0$, then
$$
                  \liminf_{n\to\infty}\rho_n\ge1.02 R_0.          \tag{1}
$$
Consequently every such $f$ satisfies
$$
                  \liminf_{n\to\infty}\rho_n
                       \ge(1+10^{-84})R_0,                       \tag{2}
$$
without a regular-growth assumption. This strengthens the unrestricted
[effective lower bound](patch.md) at $p=2$ by applying the two-cover
argument to a fixed derivative and arbitrarily prescribed later ones.

## 1. Growth from one covering

Dilate the argument so $T=1$. Write $B=\sqrt{4\pi/(3\sqrt3)}$,
so $R_0=B/\sqrt2$. Let $h=f^{(n_0)}$, and put
$\varepsilon=10^{-84}$ and $\delta=10^{-80}$. By Cauchy's inequality
at fixed radius, $\log M_h(r)\le (1+o(1))r^2/2$. The covering
assumption gives the complementary lower bound
$$
         \log M_h(r)\ge\big((1+\varepsilon)^{-2}-o(1)\big)r^2/2 .
                                                                    \tag{3}
$$
Indeed, use the empty circumdisk triangulation of Section 1 of
[the strict estimate](strict.md) at covering radius
$D=(1+\varepsilon)B/\sqrt2$, by scaling. Triangles meeting
$|z|\le r-2D$ have all vertices within $r$ and area at most
$3\sqrt3 D^2/4$. Hence the number of distinct zeros within $r$
is at least $2\pi(r-2D)^2/(3\sqrt3 D^2)$ for $r>2D$, by the
planar triangle count. This equals $(r-2D)^2/(1+\varepsilon)^2$.
Integrate the count with measure $dr/r$ in Jensen's formula, factoring
out any zero at the origin, to get (3).

## 2. Prescribing the next derivative

If (1) fails, there are arbitrarily large integers $N$ with
$\rho_{n_0+N}\le1.02 R_0$. Along such a sequence put
$X=N/.23$ and
$$
 \Phi(v)=e^{2v}/2+\delta v^2,\qquad
             v=\log(|z|/\sqrt X).
$$
Maximize $\log|h(z)|-X\Phi(v)$ on $|v|\le1$ at $z=z_N$ with
parameter $v_N$. Using (3) at $v=0$ and the upper estimate uniformly
on the annulus gives
$$
       \delta v_N^2\le\tfrac12(1-(1+\varepsilon)^{-2})+o(1)
                          \le\varepsilon+o(1).
$$
Pass to a subsequence where $v_N\to v$ with $|v|\le .01$. Set
$$
 m=X\Phi'(v_N),\qquad Q^2=X\Phi''(v_N).
$$
Then
$$
 \begin{aligned}
 c&=\lim N/m=\frac{.23}{e^{2v}+2\delta v}\in[.224,.236],\\
 A&=\lim m/Q^2=\frac{e^{2v}+2\delta v}{2(e^{2v}+\delta)}
                                      \in[.499,.5],\\
 \lim |z_N|/Q&=\big(2(1+\delta e^{-2v})\big)^{-1/2}.
 \end{aligned}                                                    \tag{4}
$$
The functions
$$
       g_N(w)=\frac{h(z_N e^{w/Q})}{h(z_N)}e^{-m w/Q}
$$
have a locally uniform subsequential limit $g$ with $g(0)=1$,
$|g(w)|\le e^{(\Re w)^2/2}$ by maximality and Taylor expansion.
The old covering bound and the last line of (4) give covering radius
at most $(1+\varepsilon)\sqrt{1+\delta e^{-2v}}\,B
\le (1+\delta)B$ for the zeros of $g$.

Use Section 3 of [the strict estimate](strict.md), with $h$ as the
initial function, $l=N$, $c_N=N/m$ and chart
$z_N(1-c_N)e^{w/Q}$. Formula (7) there is unchanged. Its domination
proof applies since $1-2c>.52$ keeps all log radii in $[-1,1]$
for large $N$, $X\Phi'\gg m$ there and $X\Phi'''=O(m)$.
Consequently the normalized $h^{(N)}$ converges locally uniformly
to a nonzero scalar times
$$
       G_s g(w)=\frac1{\sqrt{2\pi}}\int_{\mathbb R}
                         g(w+i\sqrt{s}y)e^{-y^2/2}\,dy,
                 \qquad s=\frac c{A(1-c)}\in[1/2,2/3].
$$
The assumed later covering bound and (4) now imply that the zeros
of $G_s g$ cover at radius at most $(1+\delta)R_*$ with
$$
                    R_*=\frac{1.02 B}{1-c}\in[1.9,2.1].          \tag{5}
$$

## 3. The incompatible lattice

These are exactly the inputs of [the effective proof](patch.md)
starting at the end of its Section 1. Its Sections 2–5 and the first
part of Section 6 use only those two covering bounds, normalization
of $g$ and the indicated ranges of $s,R_*$. For the last comparison
we need that a triangular lattice of covering radius $B$ stretched
horizontally by $1+s$ has covering radius greater than $1.016 R_*$.

Indeed set $X_1=(1-c)(1+s)$ and $Y_1=1-c$, so $X_1\ge1+c$ by
$A\le1/2$, and $X_1/Y_1\le5/3$. Under this diagonal scaling
the empty triangle calculation in Section 2 of
[the absolute improvement](absolute.md) gives covering radius
at least
$$
 B\frac{3X_1^2+Y_1^2}{4X_1}
      \ge B\left(1+\frac{c^2}{1+c}\right)
      >1.04 B > 1.016\cdot1.02 B .
$$
Divide by $1-c$ to obtain the required comparison. Section 6 of
the effective proof now contradicts (5). This proves (1), and (2)
follows whether or not there is any qualifying $n_0$.

The fixed initial derivative matters here. At higher orders of
growth the quadratic lower bound forced by a fixed zero covering
is too small to supply (3) on the $r^p$ scale. Even with regular
growth, an old covering at a fixed positive radius expands without
bound in the rescaled coordinates for a much later order.

## 4. If the initial covering is exactly optimal

There is a sharper consequence of the equality case in
[the strict estimate](strict.md). If $\rho_{n_0}\le R_0$, put
$c_*=2-\sqrt3$. Then
$$
             \liminf_{n\to\infty}\rho_n
                  \ge \left(1+\frac{c_*^2}{1+c_*}\right)R_0 .
$$
Indeed normalize $T=1$ as before and, if the lower limit is finite,
take $N$ along a sequence realizing it at $n_0+N$. Now (3) gives
$\log M_h(r)\sim r^2/2$. Repeat Section 2 for any fixed
$0<c<c_*$ with $X=N/c$ and penalty $\delta_N v^2$ instead of
$\delta v^2$, where $\delta_N\downarrow0$ slowly enough to dominate
the relative error of this growth asymptotic on the annulus.
Then $v_N\to0$, $N/m\to c$, $m/Q^2\to1/2$ and $|z_N|/Q\to1/\sqrt2$.
The logarithmic radii used in the Cauchy integral are still in
$[-1,1]$ since $1-2c_*>e^{-1}$.

The limit $g$ now has a covering at radius $B$. By the rigidity
lemma its zeros are exactly triangular of radius $B$. Those of
$G_sg$ are stretched horizontally by $1+s=(1+c)/(1-c)$.
Consequently the lower limit divided by $R_0$ is at least the
radius ratio of the triangle after diagonal scaling by $1+c,1-c$.
The empty triangle argument remains valid since the ratio of these
scales is below $\sqrt3$, so the radius ratio is at least
$1+c^2/(1+c)$ by Section 3. Let $c\uparrow c_*$.
