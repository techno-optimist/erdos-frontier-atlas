# An explicit gain in the unrestricted lower bound

Here is an effective version of the [absolute improvement](absolute.md).
Use the notation of [the strict estimate](strict.md), with
$B=\sqrt{4\pi/(3\sqrt3)}$. For every $2\le p<\infty$ and every
transcendental entire function of finite positive type
$T=\limsup p\log M_f(r)/r^p$,
$$
 \boxed{\displaystyle
 \limsup_n n^{1/2-1/p}\rho_n(f)
 \ \ge\ (1+10^{-80}) T^{-1/p} B W_p .}                           \tag{1}
$$
The small number is chosen for slack in the estimates. The key is to
keep the mean log loss as well as the triangle area losses in Jensen's
formula. We can then move to a large region where the two losses are
simultaneously controlled. The local analytic comparison there is
only needed up to an affine exponential, since such factors translate
the zeros after the Gaussian transform.
[The arithmetic replay](patch.py) runs with `python3 -IB patch.py`.
It checks the main numerical inequalities and four negative controls.
The argument itself does not require a computer.

## 1. Two coverings

Normalize $T=1$ by dilation. Put
$$
 \delta=10^{-80},\qquad \nu=(1+\delta)^2,\qquad
 R=10^{40},\qquad L=10^{10},\qquad c=1/4 .
$$
Suppose (1) fails. Apply Sections 2 and 3 of [the strict estimate](strict.md)
to this fixed function, replacing (5) there by the eventual bound
$(1+\delta)BW_p$. Take the indicated $u_j$ and arbitrarily large $n_j$
as there. The choice $c=1/4$ is valid by Section 1 of
[the absolute improvement](absolute.md). Use the local limit there
without applying the rigidity lemma. The resulting entire function
$g$ satisfies
$$
 g(0)=1,\qquad |g(w)|\le e^{(\Re w)^2/2}.
$$
For an entire $H$ of at most exponential growth on each bounded
vertical strip, write
$$
 G_t H(w)=\frac1{\sqrt{2\pi}}\int_{\mathbb R}
                    H(w+i\sqrt t\,y)e^{-y^2/2}\,dy.
$$
The zeros of $g$ cover the plane at radius $(1+\delta)B$, and
those of $G_sg$ do so at radius $(1+\delta)R_*$, where
$$
 s=\frac{c(1+a)}{1-c}\in[1/2,2/3],\qquad
 R_*=\frac B{d(1-c)}\in[1.9,2.1].
$$
Here $a,d$ are as in the absolute improvement, with
$1\le d\le e^{1/16}$. Indeed the chart for order $n_j+l$ scales
distances by an additional $(1-c)d$ in the limit, and (7) of
the strict estimate converges to a nonzero scalar times $G_sg$.

Set $h(w)=g((1+\delta)w)$ and $t=s/\nu$. Now $h$ has covering
radius at most $B$ and $G_t h$ at most $R_*$. Both conditions
are preserved under translating the argument of $h$ and multiplying
it by the exponential of an affine function, since
$$
 G_t(e^{b\,\cdot} H)(w)
     =e^{bw-t b^2/2}(G_t H)(w-tb) .                               \tag{2}
$$
Completing the square and shifting the contour prove this even for
complex $b$, by the strip bounds.

## 2. Selecting a region

Write $u(w)=\nu(\Re w)^2/2-\log|h(w)|\ge0$.
Use the triangulation and notation $U_S,E_P,b,\theta_i,v_i,m_v$
of Section 1 of [the strict estimate](strict.md) for the distinct
zeros of $h$, with $\Delta_P=\pi-|P|$. Here $b=b_P$ is the barycenter,
$U_S=S^{-1}\int_S^{2S}\log^+(r/|w|)\,dr$. We claim for $S=R,8R$ that
$$
 .3\left(\sum_{|b_P|\le S/2}\Delta_P+
               \sum_{|v|\le S/2}(m_v-1)\right)
 +\frac1S\int_S^{2S}\int_0^{2\pi}u(r e^{i\theta})\,d\theta\,dr
 \ \le\ 3\cdot10^7 .                                             \tag{3}
$$
In fact Jensen gives the exact identity
$$
 \sum_P E_P(U_S)+2\pi\sum_v(m_v-1)U_S(v)
 +\frac1S\int_S^{2S}\int_0^{2\pi}u(r e^{i\theta})\,d\theta\,dr
 =(\nu-1)\int_{\mathbb C} U_S\,dA\le 12\delta S^2.
$$
The number of vertices within distance $r$ of zero is at most $4r^2$
by Jensen at $2r$. Thus the number of triangles with $|b|\le r$
is at most $8(r+4)^2\le20r^2$ for $r\ge10$, by diameter $<4$ and
planarity.

We give the losses in (3) explicitly. For $\Delta=\Delta_P$ the
angle inequality in the strict estimate gives
$|\theta_i-\pi/3|\le3\sqrt\Delta$ by taking logs when $\Delta<1$,
and trivially otherwise. Hence $|E_P(w-b)|\le36\sqrt\Delta$,
since the integral and unweighted sum of $w-b$ vanish. Put $r=|b|$.

* For $r<10$, $E_P(U_S)\ge\Delta\log S-\pi\log14-\pi/2$.
  Indeed $U_S$ there is $\log S+2\log2-1-\log|w|$ and the integral
  of $\log^+(1/|w|)$ over the plane is $\pi/2$.
* For $10\le r\le S/2$, the gradient at $b$ has length $1/r$ and
  the Hessian norm on $P$ is at most $3/r^2$. Taylor expansion gives
  $$
    E_P(U_S)\ge\Delta U_S(b)-36\sqrt\Delta/r-48\pi/r^2
              \ge .3\Delta-1100/r^2
  $$
  by retaining half the first term and using $U_S(b)\ge\log 2$.
* For $S/2<r\le3S$, the gradient has Lipschitz constant at most
  $20/S^2$ on $P$ and length at most $10\sqrt{U_S(b)}/S$ at $b$.
  Use the radial derivative given in the strict estimate and
  $U_S(b)\ge(2-r/S)^2/4$ when $S\le r\le2S$. Thus
  $$
   E_P(U_S)\ge\Delta U_S(b)-360\sqrt{\Delta U_S(b)}/S-320\pi/S^2
              \ge -70000/S^2.
  $$
  Farther triangles contribute zero.

The first range loses at most $20000$. The middle one loses at most
$88000$ per dyadic annulus $S/2^{j+1}\le r\le S/2^j$, fewer than 140
annuli. The last loses at most $180\cdot70000$. This proves (3),
since $U_S(v)\ge\log2$ on the inner half disk.

Choose $z$ uniformly by area on $R\le |z|\le 2R$. The mean of $u(z)$
is at most $2\cdot 10^7/\pi$ by (3) for $R$. The mean of
$$
 D(z)=\sum_{|b_P-z|\le10L}\Delta_P+\sum_{|v-z|\le10L}(m_v-1)
$$
is at most $10^8(10L)^2/(3R^2)$ by (3) for $8R$. By Markov's
inequality we can choose $z$ with
$$
                u(z)\le2\cdot10^7,\qquad D(z)\le10^{-50}.         \tag{4}
$$
Now translate to
$$
 f_0(w)=h(w+z)e^{-\nu (\Re z)w-\nu (\Re z)^2/2}.
$$
Thus $|f_0(w)|\le e^{\nu(\Re w)^2/2}$, $|f_0(0)|\ge e^{-2\cdot10^7}$.
In the translated coordinates the zeros within $10L$ are simple,
and the total triangle deficit for barycenters within $10L$ is at
most $10^{-50}$. By (2) the two covering bounds still hold.

## 3. Fitting the zeros

Write $\ell=\sqrt3 B$. There is a translated triangular lattice
$\Lambda$ of side $\ell$, area $2\pi$ per point, such that every
$\lambda\in\Lambda$ with $|\lambda|\le 2L$ has a corresponding zero
$v_\lambda$ of $f_0$ with
$$
 |v_\lambda-\lambda|\le 2\cdot10^{-21}(1+|\lambda|)^{3/2}
                      \le10^{-5}.                               \tag{5}
$$
Moreover in the union of the closed Voronoi hexagons centered at
these points the listed zeros are all the zeros.

To see this, fix a triangle containing zero. Use one vertex as a
lattice point and an incident edge for the direction. Every triangle
under consideration has circumradius between
$B\sqrt{1-\Delta/\pi}$ and $B$, so each side differs from $\ell$
by at most $12\sqrt\Delta$ by the angle bound. For any vertex $v$
with $r=|v|\le5L$, take a chain of adjacent triangles from the
initial triangle to one incident to $v$, by following a line segment
with endpoints perturbed into their interiors to miss other vertices.
All triangles in the chain are within distance 5 of $[0,v]$, have
area greater than 3, and have their barycenters within $10L$.
Thus their number $N$ is at most $40(1+r)$ by the area of that
neighborhood. Along this chain edge directions modulo $\pi/3$
differ from the initial one by at most $3\sum_P\sqrt{\Delta_P}
\le3\sqrt N\,10^{-25}$. Following at most $2N$ edges, each within
$21\sqrt N\,10^{-25}$ of a lattice step, gives a lattice point
within
$$
           42N^{3/2}10^{-25}\le 1.2\cdot10^{-21}(1+r)^{3/2}
                    <.001
$$
of $v$. Distinct vertices map to distinct points, since each
vertex star here contains the unit disk about the vertex with
all other vertices outside the disk, by the side and angle bounds.

Conversely for any lattice point within $3L$ take an actual triangle
containing it. The matching three lattice vertices form an elementary
equilateral triangle by the side bounds and the gap to the next
lattice length $\sqrt3\ell$. The given lattice point is within
$.001$ of this triangle. Hence it is one of its vertices, since all
other lattice points are at least the triangle altitude away.
This gives (5) by replacing $r$ by $|\lambda|+.001$. The Voronoi
hexagons have inradius $\ell/2>1$ and circumradius $B$, so the
claim about all zeros in the union follows.

## 4. Normalized theta functions

For any translated lattice of area $2\pi$ and shortest vector
length in $[2,3]$ use a theta function $\Theta$ with simple zeros
on this lattice, with periodic weighted modulus
$N(w)=e^{-(\Re w)^2/2}|\Theta(w)|$, normalized so that
$$
       .05\min(1,\operatorname{dist}(w,\text{lattice}))
               \le N(w)\le3,\qquad \sup N\ge1.                  \tag{6}
$$
Here are details for the constants. Rotate a shortest vector to
$i b$, write a second generator $h_0-i\alpha b$, where
$h_0=2\pi/b\in[2.09,3.15]$, and start with
$$
 \Theta_0(w)=\sum_{j\in\mathbb Z}
   \exp(\pi i\alpha j^2-h_0^2j^2/2+h_0 jw).
$$
The two translations give multipliers $1$ and
$\exp(h_0 w+h_0^2/2-\pi i\alpha)$ by reindexing. They imply
weighted periodicity and exactly one zero per cell by integrating
$\Theta_0'/\Theta_0$ around a cell avoiding zeros on its boundary.
Pair $j$ with $1-j$ to see the zero at
$\zeta=h_0/2+i\pi(1-\alpha)/h_0$. The weighted upper bound is
$1+\sqrt{2\pi}/h_0<3$ by the Gaussian sum, and the mean of
$\Theta_0$ over a period on the imaginary axis is one.

By evenness and translation take $x=\Re w\in[0,h_0/2]$. When
$x\le h_0/2-.2$, the terms with $j=0,1$ together have modulus
$\ge1-e^{-.2h_0}>.34$. The sum of the other absolute values is
$<.14$ by summing $e^{-h_0^2j^2/2}$ for $j\le-1$ and
$e^{-h_0^2j(j-1)/2}$ for $j\ge2$. When $x\ge h_0/2-.2$, choose
the vertical translate of $\zeta$ with
$|\Im(w-\zeta)|\le\pi/h_0$. The same two terms give
$$
   |1-e^{h_0(w-\zeta)}|\ge
   (2h_0/\pi)e^{-.1h_0}|w-\zeta|\ge |w-\zeta|
$$
by the absolute square of the hyperbolic sine. The remaining sum
vanishes at $\zeta$ and its derivative on that strip is bounded by
$$
 h_0\sum_{j\ge1}(j e^{.2h_0j}+j+1)e^{-h_0^2j(j+1)/2}<.2 .
$$
For example bound the prefactor by $3.15$, the positive exponent
by $.63j$, and the negative exponent by $-2.18 j(j+1)$, and
sum the geometric majorant after the first term. Since
$e^{-x^2/2}>.28$, this proves the lower bound. Rotate back and
translate using the isotropic weight $e^{-|w|^2/4}$ as in
Section 1 of [the strict estimate](strict.md). This preserves (6).

## 5. Removing an affine exponential

Take $\Theta$ for the lattice $\Lambda$ in (5). We will normalize
$f_0$ by an affine exponential to a function $F$ satisfying
$$
 |G_t F(w)-G_t\Theta(w)|\le2\cdot10^{-7} e^{(\Re w)^2/2}
                      \qquad (|w|\le5).                          \tag{7}
$$
In the union of hexagons from Section 3 put
$$
 P(w)=\prod_{|\lambda|\le2L}\frac{w-\lambda}{w-v_\lambda},
                  \qquad U=\frac{f_0 P}{\Theta}.
$$
By the matching, $U$ is holomorphic and nonvanishing in a
neighborhood of the union, which contains $|w|\le L$.
On the boundary all relevant distances $|w-\lambda|$ are at
least one. For use here and below the number of lattice points
within $r$ of any point is at most $(r+1)^2$, by disjoint unit
disks. Thus for $p'>0$, $A\ge1$,
$$
 \sum_{1\le|w-\lambda|\le A}|w-\lambda|^{-p'}
       \le 4A^{2-p'}+4p'\int_1^A x^{1-p'}\,dx                   \tag{8}
$$
by partial summation. In particular for $|w|\le 2L+B$ at distance
$\ge.01$ from the listed points the sum of the reciprocal distances
is at most $400+8(4L+B)<40L$. This and (5) give
$|\log|P||\le 2\cdot10^{-5}\cdot40L=8\cdot10^6$ there, also for
any subproduct, using $|\log(1-z)|\le2|z|$ for $|z|\le1/2$.

Thus $\log|U|\le10^7$ by the maximum principle, (6), and
$\exp((\nu-1)(2L+B)^2/2)<2$. Also $\log|U(0)|\ge-3\cdot10^7$,
since $\Theta/P$ has modulus at most $e^{8\cdot10^6+4}$ at zero.
For the latter bound, if necessary apply the maximum principle to
$\Theta/P$ on a circle of radius $.01$ around a lattice point
within $.01$ of zero. On $|w|<L$ choose a holomorphic $\log U$.
The bound on its real part gives for every $j\ge1$
$$
            |[w^j]\log U|\le 10^8 L^{-j} .                       \tag{9}
$$
Indeed take Fourier coefficients of the nonnegative harmonic
function $10^7-\log|U|$ on circles approaching radius $L$.

Split $P=P_0P_1$, with $P_0$ from the points $|\lambda|\le40000$.
Set $K=U/P_1$, $\kappa=K(0)$, $b=K'(0)/K(0)$. On $|w|\le25000$
this is a nonvanishing holomorphic $K$, and
$$
 |\kappa|\ge e^{-4\cdot10^7},\qquad |b|<1,\qquad
 \left|\log(K(w)/\kappa)-b w\right|\le 3\cdot10^{-12}|w|^2,      \tag{10}
$$
with the logarithm zero at zero. In fact (9) bounds the derivative
of $\log U$ at zero by $.01$ and its remainder beyond degree one
by $2\cdot10^{-12}|w|^2$. For a pair with $r=|\lambda|>40000$
in $P_1$, put $\eta_\lambda=|v_\lambda-\lambda|$. Its log derivative
at zero has modulus at most $2\eta_\lambda/r^2$. The second
derivative of its log on this disk is bounded by
$50\eta_\lambda/r^3$, since both distances are at least $.37r$.
Sum by (8) using $\eta_\lambda\le10^{-5}$ for the first bound,
$\eta_\lambda\le3\cdot10^{-21}r^{3/2}$ for the second. This gives
$|(\log P_1)'(0)|<.004$ and $|(\log P_1)''|<4\cdot10^{-13}$.
The earlier subproduct bound proves the estimate for $\kappa$.

For $P_0$, (5) gives $\eta_\lambda\le1.7\cdot10^{-14}$. Whenever
$|w|\le25000$ and the distance to the lattice is at least $.01$,
there is a logarithm of $P_0(w)$ of modulus at most
$2\cdot1.7\cdot10^{-14}(400+8\cdot65000)<2\cdot10^{-8}$
by (8). Put $F(w)=e^{-bw}f_0(w)/\kappa$. Since $F/\Theta=
e^{-bw}K/(\kappa P_0)$, (6) and (10) give on that same set
$$
 e^{-(\Re w)^2/2}|F(w)-\Theta(w)|
             \le 3(\exp(2\cdot10^{-8}+3\cdot10^{-12}|w|^2)-1).
$$
On $|\Re w|\le5$ the left side is therefore at most $10^{-7}$
for $|w|\le29$, and $.01$ for $|w|\le24999$, including inside
the $.01$ disks. Indeed use the maximum principle on the
unweighted difference in such disks, allowing $|w|$ to reach
$30,25000$ respectively and a factor $<1.12$ for the weight change.

For $|w|\le5$ now split the Gaussian integral at $|y|=25$ and
$|y|=30000$. The two bounds just obtained apply in order up to
those cutoffs. The last tail contributes less than $10^{-8}$ even
without the weight. Use (6), (10), and
$|F(w+i\sqrt t\,y)|\le e^{4\cdot10^7+20+|y|}$.
This proves (7).

## 6. A surviving hole

Let $H(w)=G_t\Theta(\sqrt{1+t}\,w)$. This function is nonzero since
$$
 \Theta(w)=\frac1{\sqrt{2\pi}}\int_{\mathbb R}
                 (G_t\Theta)(w+\sqrt t\,y)e^{-y^2/2}\,dy .        \tag{11}
$$
Indeed the double integral is absolutely convergent by (6) and
$t<1$, and taking the angular average of the isotropic Gaussian
gives (11). As in Section 3 of [the strict estimate](strict.md)
the zeros of $G_t\Theta$ form a translate of the lattice stretched
horizontally by $1+t$, one simple zero per cell. The weighted
modulus of $H$ with weight $e^{-(\Re w)^2/2}$ is periodic. To
check this, a period $\lambda$ before stretching, $a=\Re\lambda$,
has multiplier $C e^{aw}$ for $\Theta$ with $|C|=e^{a^2/2}$. By
(2) the period $\lambda+ta$ for $G_t\Theta$ has multiplier
$C e^{aw+ta^2/2}$. The claimed weight follows on rescaling.

The zero lattice of $H$ has area $2\pi$ per point and its shortest
vector length lies between $\ell/\sqrt{1+t}>2$ and $\sqrt8<3$,
the upper bound by packing. Thus $H$ is a scalar times the theta
function from (6) for this lattice, by weighted periodicity and
Liouville applied to the quotient. The scalar has modulus at least
$1/4$, since a scalar of modulus $C_0$ would give
$$
                  |\Theta(w)|\le
              3C_0\sqrt{1+t}\,e^{(\Re w)^2/2}
$$
by (11), while the original weighted supremum is at least one.

By Section 2 of [the absolute improvement](absolute.md) the
covering radius of the triangular lattice stretched horizontally by
$1+s$ exceeds $1.016 R_*$. Replacing $s$ by $t$ reduces distances
by a factor at worst $(1+t)/(1+s)$, so the covering radius of the
zeros of $G_t\Theta$ exceeds $1.015 R_*$. It is at most
$(1+t)B<2.6$. Choose a center attaining this radius and translate
it by a lattice period to have modulus $\le2.6$. On the closed disk
of radius $R_*$ around that center, $|w|\le5$ and the distance of
$w/\sqrt{1+t}$ to the zeros of $H$ is greater than
$.015R_*/\sqrt{1+t}>.02$. By (6) we have throughout the disk
$$
 |G_t\Theta(w)|\ge .00025\, e^{(\Re w)^2/(2(1+t))}
         >2\cdot10^{-7}e^{(\Re w)^2/2},
$$
using $t\le2/3$. Thus $G_tF$ has no zero there by (7), contradicting
its covering bound from (2). This proves (1).
