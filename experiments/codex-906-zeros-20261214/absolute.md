# A single improvement factor for all finite orders

The $\epsilon_p$ in [the strict universal estimate](strict.md)
may be replaced by an absolute $\epsilon>0$. The argument uses a
fixed derivative shift and an exact triangle comparison. It gives no
numerical value for $\epsilon$.

## 1. Uniformity of the limiting argument

If the absolute bound fails, take a sequence $p_j\ge2$ and functions
of type 1 satisfying (5) there with the left side and $W_p$ using
$p_j$. Indeed $W_p$ stays bounded above and below by positive
constants, by comparison with $W_2$ and evaluation at 1. At indices
with $p_j=2$ use $u_j=j$ as before. Otherwise use the optimizer
$u_j=u_*(p_j)$. Pass to a subsequence where $p_j$ has a limit,
possibly infinite. The exposed coefficient is still chosen for
each fixed $j$, so uniformity of its approximation is unnecessary.

For $p_j$ in a bounded interval the estimates for $\ell_j$ on
$[-1,1]$ remain uniform since $1\le x'/x\le p_j$.
If $p_j\to\infty$, then $u_j\to1/2$ and $r_j\to1/3$.
Consequently $r_j e^v$ remains in a compact subinterval of $(0,1)$
for $|v|\le1$. The inequalities
$x/(1+x)\le x/(1+x)^{\beta_j}\le x$ then keep $x$ in a compact
subinterval of $(0,\infty)$, and the same derivative estimates
follow from the formulas there. Thus the local limit in Section 2
is unchanged, with the second limit in (6) interpreted as
$n^{\gamma_j}|z_j|/(QW_{p_j})\to1$.

In Section 3 take $c=1/4$. The same proof works since
$|D|\ge1/2-o(1)$ and $|D|\le1+o(1)$, keeping all log radii in
$[-1,1]$. Set
$$
 a_j=\frac{1+u_j}{1+u_j/p_j}-1,\qquad
 d_j=(1+c u_j)^{\gamma_j},\qquad a=\lim a_j,\quad d=\lim d_j .
$$
At $p_j=2$ we have $d_j=1$ and $a_j\to1$ along such indices.
At $p_j>2$ the identities of Section 4 give
$$
 \tfrac12<a_j<1,\qquad
 \gamma_j u_j=(1-a_j)/2,\qquad
 \gamma_j u_j^2/2=(a_j^2+2a_j-1)/4 .
$$
In particular $d_j\le e^{c/4}$, so we may assume convergence after
extraction. The effective multiplier $((n+l)/n)^{\gamma_j}$ has
the same limit since $m/(nu_j)\to1$ and $l/m\to c$.
We have $1/2\le a\le1$ and $A=1/(1+a)$. Therefore the conclusion
to contradict is still the same. The triangular lattice after
diagonal scaling by $X=d(1+a c)$ and $Y=d(1-c)$ must have covering
radius at most $B$.

## 2. A fixed deformation

Here $X/Y\le5/3<\sqrt3$. Every elementary equilateral triangle
remains acute after scaling. Indeed the inner product of two unit
sides at an angle of $\pi/3$ after applying the diagonal map is at
least $(3Y^2-X^2)/4$ by subtracting the squared lengths of their
difference from that of their sum and dividing by four. Moreover the
new circumdisk is empty. Write the three vertices after translation
as $0,v,w$ and put $t=v\cdot w$. The squared distance of
$iv+jw$ from the circumcenter minus the squared circumradius is
$$
 i(i-1)(|v|^2-t)+j(j-1)(|w|^2-t)+(i+j)(i+j-1)t .
$$
For integer $i,j$ this is nonnegative by acuteness, and $v,w$
generate the scaled lattice.

Put $m_0=(X+Y)/2$, $k_0=(X-Y)/2$. The length multiplier in
direction $\theta$ is $|m_0+k_0 e^{2i\theta}|$. The three directions
are spaced by $\pi/3$, so the product of their length multipliers
is $|m_0^3+k_0^3 e^{6i\theta}|$. Dividing by the area multiplier
$XY$, the ratio of circumradii is at least
$$
 \frac{m_0^3-k_0^3}{XY}
    =\frac{3X^2+Y^2}{4X}
    =d(1-hc+v_0 c^2),\qquad
 h=\frac{1-a}{2},\qquad v_0=\frac{(1+a)^2}{4(1+a c)} .
$$

Set $q=(a^2+2a-1)/4$. By $\log(1+x)\ge x-x^2/2$ for $x\ge0$
and $e^x\ge1+x$, the identities in Section 1 give
$d\ge 1+h c-qc^2$. This also holds when $a=1$.
We have $q\le1/2$, $v_0\le1$, and
$$
 v_0-q-h^2\ge (1+a)^2/5-a^2/2\ge3/10
$$
by checking the endpoints of the concave quadratic. Therefore the
ratio is at least
$$
 (1+h c-qc^2)(1-h c+v_0 c^2)
         \ge 1+\tfrac3{10}c^2-\tfrac12c^4 >1.016 .
$$
This contradicts the required upper bound, proving absolute
strictness. The factor $1.016$ concerns a deformation of the
exactly triangular limit, not the ratio in the original theorem.
