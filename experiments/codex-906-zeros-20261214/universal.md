# A bound for every entire function of prescribed type

What price do we pay for restricting to the explicit series with a
quadratic phase? For Euclidean holes we can compare its best constant
with an absolute obstruction, with no assumptions about the phases or
even the magnitudes of individual coefficients.

Let $f$ be transcendental entire, $p\ge2$ finite, and
$$
 T=\limsup_{R\to\infty}\frac{p\log M_f(R)}{R^p}<\infty,\qquad
 \gamma=\frac12-\frac1p,\quad
 \rho_n=\sup_{z\in\mathbb C}\operatorname{dist}(z,Z(f^{(n)})).
$$
Use $\infty$ as the distance to an empty set. Define
$$
 W(u)=\frac{\sqrt{u(1+u/p)}}{(1+u)^{3/2-1/p}},
 \qquad W_p=\sup_{u>0}W(u),\qquad B=\sqrt{\frac{4\pi}{3\sqrt3}} .
$$

**Proposed universal lower bound.**
$$
                   \limsup_n n^\gamma\rho_n\ \ge\ T^{-1/p} B W_p.
                                                                  \tag{1}
$$
Read the right side as infinity for $T=0$. If $T>0$ and the limsup defining
$T$ is a limit, (1) holds with **liminf** on the left. For any $T>0$
the [best quadratic phase](constants.md) with the corresponding
dilation realizes limsup $T^{-1/p}\sqrt\pi W_p$. Thus the best
limsup in the unrestricted class lies between two explicit constants
whose ratio is
$$
                        \sqrt{3\sqrt3/4}<1.14.
$$
For example at $p=2,T=1$ the interval is
$[\sqrt{2\pi/(3\sqrt3)},\sqrt{\pi/2}]$. The [strict lower estimate](strict.md) and the [row construction](better.md) exclude both endpoints for the unrestricted limsup. The [lower limit](attainment.md) behaves differently for $p>2$.

In fact (1) holds already for holes in scaled neighborhoods of a
single circle, with $W(u)$ in place of $W_p$. For fixed $u>0$ and
$\epsilon>0$, restrict the centers to
$$
 \left|n^{-1/p}|z|-T^{-1/p}u/(1+u)^{1-1/p}\right|<\epsilon
                                                                  \tag{2}
$$
when $T>0$. One may even center the neighborhood at a maximum
point of the derivative on that circle.

## 1. Exposing a Taylor coefficient

For $T>0$, dilate the argument by $T^{-1/p}$ to reduce to $T=1$.
Set $\beta=1-1/p$ and write
$$
 f(z)=\sum_{j\ge0} d_j z^j/(j!)^{1/p}.
$$
Cauchy's bound at radius $(j/(1+\delta))^{1/p}$ and Stirling give
$\limsup |d_j|^{1/j}\le1$ on letting $\delta\downarrow0$. In fact
equality holds. If $|d_j|\le C a^j$ with $a<1$, the sum of absolute
terms has log at most $(aR)^p/p+o(R^p)$ by Stirling and a geometric
tail beyond $2(1+aR)^p$, a contradiction.

Choose $k\to\infty$ with $\log|d_k|=o(k)$ and fix $u>0$. Put
$n=\lfloor k/(1+u)\rfloor$ so $k-n\sim un$. In the case of a true
limit $T=1$, for **every** large $n$ we can find a $k$ with
$k=(1+u+o(1))n$ and $\log|d_k|=o(n)$. Indeed put $R^p=(1+u)n$.
Some term at radius $R$ has log at least $R^p/p-o(R^p)$, by the
maximum modulus lower bound, since there are only $O(R^p)$ terms
up to $C R^p$ and the rest have exponentially small sum for $C$
large by $|d_j|\le C_1 2^j$. For $j/R^p=v$ bounded, the log of
the factorial part divided by $R^p$ is
$v(1-\log v)/p+o(1)$ uniformly, with the continuous convention at 0.
This has a strict maximum $1/p$ at 1, and
$\log^+|d_j|=o(R^p)$ uniformly in the indicated range. The claim
follows.

Consider
$$
 v_n(z)=\frac1n\log |f^{(n)}(n^{1/p}z)|-\beta\log n .
$$
On compact ranges $0<r_1\le |z|\le r_2<\infty$ a radial upper
bound is $v_n(z)\le L(|z|)+o(1)$, where
$$
 L(r)=\sup_{x\ge0}\{\beta[(1+x)\log(1+x)-(1+x)]
                        -x\log x+x+x\log r\}.
$$
Indeed the terms of the derivative at $n^{1/p}r$ have moduli
$|d_{n+j}|((n+j)!)^\beta(n^{1/p}r)^j/j!$. Apply Stirling at
$x=j/n$ for $j\le C n$. The larger terms in index have a summable
geometric majorant by using $|d_{n+j}|\le C_1 2^{n+j}$ and the
ratio $2(n+j+1)^\beta n^{1/p} r/(j+1)$, with the first tail
bound arbitrarily small on the exponential scale by increasing $C$.

The maximizer $x$ is determined uniquely by $r=x/(1+x)^\beta$.
At $r_0=u/(1+u)^\beta$ the single term $j=k-n$ realizes the upper
bound to $o(1)$ in $v_n$. Cauchy's coefficient bound gives the same
lower bound at a point $z_n$ of maximum modulus on $|z|=r_0$,
irrespective of cancellations elsewhere. Thus
$$
       v_n(z_n)=L(r_0)+o(1),\qquad
       \Delta L(r_0)=\left.\frac1r\frac{dx}{dr}\right|_{r=r_0}
                     =W(u)^{-2}.                                \tag{3}
$$
Here $r L'(r)=x$, and $\Delta$ is the planar Laplacian.

## 2. Counting near the point of contact

Suppose on a subsequence that every point within a fixed small
distance of $z_n$ in the scaled plane is within $C/\sqrt n$ of
a zero there. This is the original distance bound
$C n^{-\gamma}$. For each sufficiently small fixed $t>0$, let
$N_n(t)$ count zeros in $|z-z_n|<t$ with multiplicity. Then
$$
                   \liminf_n\frac{N_n(t)}n\ge
                      \frac{2\pi t^2}{3\sqrt3\,C^2}.              \tag{4}
$$
Indeed these disks cover every concentric disk of fixed smaller
radius for all large $n$. Apply [Kershner's circle covering
theorem](https://doi.org/10.2307/2371320) to that smaller disk
and increase its radius to $t$.

For completeness the constant can also be seen by covering a square.
Repeat the covering of a square of side $l$ periodically to cover
the plane, including centers from outside the square. Merge coincident
centers. In one period the convex Voronoi cells have mean number of
sides at most six by Euler's formula on the torus, since every
vertex has degree at least three. One may first take a larger period
so that each bounded cell projects injectively. Each cell of $k$
sides is contained in a disk of radius $a=C/\sqrt n$ about its
center, so has area at most $k a^2\sin(2\pi/k)/2$ by concavity of
sine on $[0,\pi]$ applied to the angles at the center. The function
$k\sin(2\pi/k)$ is increasing concave for $k\ge3$. Thus the original
covering uses at least $2l^2/(3\sqrt3 a^2)$ centers. Pack finitely
many squares with positive mutual distance inside the disk and total
area arbitrarily close to its area. For large $n$ their covering
centers are disjoint and inside the disk. This proves (4).

Jensen's formula at $z_n$, (3), (4) and Fatou's lemma give for
small fixed $b>0$
$$
 \begin{aligned}
 \frac{\pi b^2}{3\sqrt3 C^2}
 &\le\liminf_n\int_0^b\frac{N_n(t)}{n t}\,dt\\
 &\le\frac1{2\pi}\int_0^{2\pi} L(|r_0+b e^{i\theta}|)\,d\theta
                                                     -L(r_0)\\
 &=\tfrac14 b^2 W(u)^{-2}+o(b^2).
 \end{aligned}
$$
First $n\to\infty$, then $b\downarrow0$. Therefore $C\ge B W(u)$.
This holds for every subsequence of the selected orders, and hence
gives the limsup assertion, or the liminf for regular growth. Taking
the supremum over fixed $u$ proves (1), even when the best radius
in scaled coordinates tends to infinity as at $p=2$.

## 3. Zero type

If $T=0$ the Cauchy estimate gives $|d_k|^{1/k}\to0$. For each
$s\to\infty$ choose a maximizing index $k$ of $|d_k|s^k$. It tends
to infinity by transcendence. Work with the varying functions
$f(sz)/(|d_k|s^k)$, whose coefficient magnitudes in our convention
are at most one and exactly one at $k$. The proof of (3) and (4)
for $n=\lfloor k/(1+u)\rfloor$ needs only those uniform bounds.
Thus along these orders $n^\gamma\rho_n(f)\ge s(BW(u)-o(1))$,
proving the infinite limsup.

At $p=2$, zero type even forces infinite radius at each fixed
derivative by Section 4 of [the radial theorem](radial.md).
For $p>2$, however, an infinite liminf need not hold at zero type.
In the [subsequence construction](radial.md#5-the-fastest-shrinkage-along-a-subsequence),
replace the block value by
$Q=(N\sqrt{\log N})^{2\gamma}$ for $N=2^{2^m}$.
In the case $tQ<cN\log N$ the same prefix estimate absorbs the
remaining factors, since this only enlarges the bound on $t$
by a power of $\log N$ and the saving there is of order $N\log N$.
In the other case
$$
 \frac{tQ}{t^{p/2}}\le
 \frac{Q^{p/2}}{(cN\log N)^{p/2-1}}
 =O((\log N)^{-(p/2-1)/2})=o(1).
$$
Thus the log of the maximal product $P_X(t)$ in that note is
$o(t^{p/2})$ since bounded blocks cost $O(\log t)$. Apply its
radial theorem with envelope $G(r)=1+P_X(r^2)$ and $V_i=\sqrt{X_i}$.
It gives zero type and $N^\gamma\rho_N\to0$ along these blocks.
