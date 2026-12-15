# Three continua need three tight individual disks

**Reduction.** If $2c(K)<H(K)$ is possible for a union of at most
three nondegenerate plane continua, there is a minimum of $c/H$ in
that class. Every such minimum has three disjoint components and
satisfies both of the following conditions.

1. The smallest enclosing circle has no supporting diameter.
2. The sum of the three individual enclosing radii equals $H(K)$.

In fact the partition into three singletons must have positive
weight in **every** [variational identity](endpoint.md) constructed
from selected diameters and acute triangles. No local minimum
with these remaining properties is asserted to exist.

## 1. The reduction to two paired partitions

Use [existence and separation](structure.md). A minimizing
counterexample of smallest component count has the indicated local
variation property. One component is excluded by the continuum
bound from Section 1 of [the two-component note](two.md). For two, both possible partitions must have positive weight.
A supporting diameter is handled by [the diameter comparison](diameter.md).
For an acute triangle exactly two contacts are in one component and
the third in the other. On the ray through the isolated contact the
far disk has the required projection by Section 5 of
[the ray test](endpoint.md). The near disk is handled by
[arbitrary contacts](harmonic.md). This gives a second proof of
the disk-cover consequence in [the two-component note](two.md).
The stronger comparison with the sum of capacities there uses
a separate argument.

For three components the diameter case is also excluded. Normalize
the smallest enclosing disk to the unit disk, supported by an acute
triangle. Write $h=H(K)$ and $d=1-h$. Suppose the three-singleton
partition has zero weight, including the case in which it costs too
much. If $d=0$ the [two-ray estimate](acute.md) handles the case
of distinct contact components. If two contacts are in one component,
every positive-weight two-disk partition puts them on the same side
and the remaining contact on the other. Use the ray through the
isolated contact as for two components. A single component cannot
contain all three contacts in any positive-weight two-disk partition.
At least one such partition occurs by separation.

For $d>0$, only $AB|C$ and $A|BC$ need be considered, and both
must occur by [separation](structure.md) and the
[three-component inequality](weights.md). As in
[the diameter comparison](diameter.md), use $a,c$ for the radii of
$A,C$, and $b=h-a-c>d$, whence $0<d<1/2$. Here $b$ need not be the
enclosing radius of $B$. Either there is one contact per component,
or one of $A,C$ has two contacts and the other one. Indeed $AB,BC$
each fit in a disk of radius below one.

Use $I,Z,T,D,E$ from [the diameter comparison](diameter.md). In
particular $T=-2h\log h$ is the required upper bound on a weighted
average of the scalar costs. We recall consequences of (4)–(5)
there,
$$
 \begin{aligned}
 E=Z(h)-T&\le .38d^2,\qquad D=Z(h)-Z(d/4)\ge .79\sqrt d,\\
 Z(h-y)&\le T &&(y\ge d/4),\\
 Z(h-y)&\le T-.95d^2 &&(y\ge d).
 \end{aligned}                                                   \tag{1}
$$
Here $0\le y\le h$. We extend $I$ beyond 1 by its integral formula
$F$ in [the two-ray estimate](acute.md). The projection comparison
by horizontal intervals works there as well by the same Schwarz
bound and subtraction of kernels.

## 2. Three different contact components

Write $\alpha,\beta,\gamma$ for the corresponding angles, and use
weights $w_A=\cos^{3/2}\alpha,\ w_C=\cos^{3/2}\gamma$ on the rays
from the respective vertices. Normalize by their sum. Check $AB|C$.
Write $S(t)$ and $D_\beta(t)$ for $S$ and $D$ of
[the two-ray estimate](acute.md), evaluated at $t$. Its calculation
applies to any $0<t\le 1-\sin\gamma$. Since $AB$ contains a chord
of length $2\sin\gamma$, we may take $t=c+d$.

On the $C$ ray the bound for the cost of this partition is
$Z(c)-S(c+d)$. Indeed the near disk contributes at most $I(c)$,
whereas the far disk of radius $1-(c+d)$ has the comparison from
that calculation with $t=c+d$. On the $A$ ray the bound is
$Z(h-c)+D_\beta(c)$ by using the far radius $c$ and near radius $h-c$.
The comparison in that note gives
$$
                w_A D_\beta(c)\le w_A D_\beta(c+d)\le w_C S(c+d),
$$
using also the monotonicity of $D_\beta$ from its integral.

For the remaining two terms $Z(c)\le T$ since $h-c>d$. The bound
$Z(h-c)\le T$ holds unless $c<d/4$. In that case
$$
 \frac{w_C}{w_A}\ \ge\ d^{3/4},
 \qquad T-Z(c)\ge D-E\ge .65\sqrt d.
$$
The weight inequality uses $\sin\gamma\le1-d$, and the last
comparison follows from (1) and $d<1/2$. Thus the weighted slack
at $C$ covers the possible excess $w_A E$ at $A$. Interchange
$A,C$ for the other partition with the same weights.

## 3. Two contacts in one component

Assume $C$ contains both contacts opposite the isolated vertex in
$A$. The ray from $A$ gives the bounds $Z(h-c)$ for $AB|C$
and $Z(a)$ for $A|BC$, since the disk containing both opposite
vertices has projection at most $-1$ plus its radius by Section 5
of [the ray test](endpoint.md). If $c\ge d/4$ these suffice.

Take $c<d/4$. Use the ray from either vertex in $C$ as a second ray.
The squared half-distance of that vertex from the vertex in $A$ is
$1-w$ where $0\le w\le c^2$. Indeed if the angle at $A$ is
$\alpha$ and the angle opposite the chosen chord is $\beta$, then
$\cos\beta<\sin\alpha\le c$ by acuteness and the chord within $C$.
For far radius $t$, equal to $h-c$ or $a$, the cost on this ray is
bounded by
$$
 Z(h-t)+I(1-t)+I(1-w)-I(1-w-t).
$$
This is the horizontal comparison with gap $1-w-t$ for the far disk.
The excess over $Z(h-t)$ equals
$$
              \int_0^w\int_{1-t-u}^{1-u} -I''(r)\,dr\,du
  \ \le\ \frac{8w}{3\sqrt{d-w}}
  \ \le\ .18d^{3/2}.
$$
Here $-I''(r)\le (4/3) r^{-3/2}$ on $(0,1]$ by the integral in
[the two-ray estimate](acute.md), $t\le1-d$ and $w\le d^2/16$.

Give this second ray weight $d$ and the original ray weight $1-d$.
For $AB|C$ the resulting excess over $T$ is at most
$$
                  E-dD+.18d^{5/2}<0
$$
by (1) since $c<d/4$. For $A|BC$ the excess is at most
$$
           -(1-d)\,.95d^2 + d(E+.18d^{3/2}) <0
$$
by (1) with $h-a>d$. This proves the required common comparison.

In every case the ray test would give $2c(K)\ge H(K)$, contrary
to the hypothetical counterexample. This proves the reduction.
