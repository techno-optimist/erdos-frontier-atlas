# Combining two rays when a single disk costs too much

**Proposed theorem.** Let $K$ consist of at most three disjoint
nondegenerate plane continua. Suppose $c(K)/H(K)$ has a local minimum
under small Lipschitz perturbations of the identity, and the smallest
enclosing disk of $K$ is supported by a diameter. Then
$2c(K)\ge H(K)$, even if that disk is more expensive than an optimal
cover. Here $c$ is logarithmic capacity and $H$ is the infimum of
sums of radii of finite disk covers.

This restricts a hypothetical minimizing counterexample. The
perturbations need not preserve the supporting diameter.

## 1. The cost on a ray

Normalize the smallest enclosing disk to the unit disk and take the
diameter endpoints to be $-1,1$. Write $h=H(K)$ and $d=1-h$.
Use the notation of [the ray test](endpoint.md). In (1) there the
right side must now be divided by $h$, by scaling or differentiating
$\log H$. Thus on either outgoing ray, with coordinates chosen so
the endpoint in question is $+1$, we have
$$
 \log(2c(K))\ge -\frac1{2h}\sum_\pi\tau_\pi j_\pi,\qquad
 j_\pi=\sum_{D\in\pi}r_D J(D).
$$
The coefficients $\tau_\pi$ are the same on both rays, since they
come from the identity on all vector fields before picking a ray.
Consequently it suffices to find **one mixture of the two rays**
on which every positive-weight partition has average $j_\pi$ at most
$$
                        T=-2h\log h.
$$

Put $I(s)=2\sqrt{s(1-s)}\arccos\sqrt s$ on $[0,1]$. We use two facts.

* A disk of radius $r$ contributes at most $I(r)$ on either ray,
  by [the contact reduction](harmonic.md) with its
  [two-contact inequality](focal.md). This works even for a disk
  missing the endpoint.
* If the center has real part at most $1-2s-r$, $0\le s\le1-r$,
  the contribution is at most $I(s+r)-I(s)$. Indeed use the
  horizontal interval $[1-2s-2r,1-2s]$ by Section 4 of
  [the ray test](endpoint.md). The kernel times $r$ is half
  the difference of the two simple fractions at its endpoints, so
  subtracting two right-anchored intervals gives the formula.

For $d=0$ the conclusion follows immediately. Every two-disk
partition has one disk at each endpoint. Put the intervals next to
one another and use the first fact for the near disk, the second for
the other. In the unique possible three-disk partition the middle
center is on the favorable side of its assigned midpoint on at least
one ray. Use that ray throughout. The global disk contributes at most
$I(1)=0$ in the ray test.

## 2. The two competing partitions

Suppose $d>0$. By [the separation argument](structure.md) there are
three components and two positive-weight pair partitions. By
[the strict radius inequality](weights.md) there cannot be three.
Label the partitions $AB|C$ and $A|BC$. The two diameter endpoints
must lie in $A,C$ since each of the paired disks has radius below
one. Take $-1\in A$, $1\in C$. Write $a,c$ for their individual
enclosing radii and $b=h-a-c$, so the paired radii are $a+b,b+c$.
By merging the two disks containing $B$ we have $h+b>1$, hence
$$
                   b>d,\qquad 0<d<1/2.
$$
If the separate partition is active the radius of $B$ is $b$.

Write $Z(s)=I(s)-I(s+d)$ for $0\le s\le h$. A two-disk partition
with near radius $s$ costs at most $Z(s)$ on the ray in question.
Indeed the far disk is placed against the opposite endpoint. This
gives the following bounds.

| Partition | Ray from $C$ | Ray from $A$ |
|---|---:|---:|
| $A\mid BC$ | $Z(h-a)$ | $Z(a)$ |
| $AB\mid C$ | $Z(c)$ | $Z(h-c)$ |

For the separate partition write $x$ for the real part of the center
of the middle disk, in the $C$-ray coordinates. By reflection choose
the labeling so that $x\le a-c$. If there is no separate partition
either labeling will do. On the ray from $C$ we can place $B$ next
to $C$ since $x\le a-c+d$, giving $Z(h-a)$.

We will use that $Z$ is increasing and
$$
                      Z(h-d/4)\le T.                         \tag{1}
$$
If $a\ge d/4$ the ray from $C$ therefore suffices. In what follows
take $a<d/4$.

If $x\le a-c-d$, the separate partition costs at most $Z(c)$ on
the ray from $C$ by packing $A,B$ against the left endpoint. On
the ray from $A$ an upper bound even without a placement is
$$
                  I(a)+I(b)-I(1-c)\le I(a)+I(b).       \tag{2}
$$
If instead $a-c-d<x\le a-c$, on the ray from $A$ we can place $B$
next to $A$, giving $Z(h-c)$. On the ray from $C$ pack $A$ on the
left and give $B$ a gap $d/2$ in the radius coordinate from $C$.
This improves $Z(h-a)$ by
$$
 [I(c+b)-I(c+b+d/2)]-[I(c)-I(c+d/2)] .                        \tag{3}
$$

## 3. The scalar estimates

Put $U(s)=2s-I(1-s)$. Integration of the horizontal kernel gives
$$
 U(s)=2s^2\int_0^1\frac{t^2}{1-s(1-t^2)}\,dt
     =\sum_{n\ge2}u_n s^n,\qquad
 u_2=\tfrac23,\qquad u_{n+1}/u_n=\frac{2(n-1)}{2n+1}.
$$
This proves concavity of $I$ and monotonicity of $Z$. Moreover
$u_n>2/(n(n-1))$ for $n\ge5$ by checking $5$ and comparing ratios.
For $E=Z(h)-T$ it follows by expanding the logarithm that
$$
 E\le d^2(1/3+d/15+d^2/70),\qquad
 Z(h)-Z(h-y)=U(y+d)-U(y)-U(d)
   \ge yd(4/3+4(y+d)/5).                                      \tag{4}
$$
If $E\le0$, any favorable placement suffices, so take $E>0$.
In particular the last difference is at least $4Ey/d$, proving
(1), and is at least $(4+3d)E$ when $y\ge d$. The latter follows
from $4/3+8d/5\ge(4+3d)(1/3+d/15+d^2/70)$ on $[0,1/2]$.

In (3) the gain is at least $2bd/3$ by $-I''\ge4/3$, hence at
least $5E/3$ by (4). Thus in this case on the ray from $C$ the
separate partition beats $T$ by at least $2E/3$. On the other ray
it costs at most $T+E$ by its favorable placement.

## 4. The mixture

Set $D=Z(h)-Z(d/4)$. We use
$$
 D\ge(2\pi/5)\sqrt d\quad(0<d\le1/4),\qquad
 D\ge0.56\quad(1/4\le d\le1/2).                              \tag{5}
$$
In fact $I(s)=\pi\sqrt{s(1-s)}-I(1-s)$ and (4) give
$$
 D\ge \pi\left[\sqrt{(5d/4)(1-5d/4)}
                    -\sqrt{(d/4)(1-d/4)}\right]+d^2/3.
$$
For small $d$ use $\sqrt{55/16}>1.8$. On the second range this
lower bound is concave. The second derivative of the bracket is at
most $-(\sqrt5-1)/(8d^{3/2})$ by differentiation. Both endpoint values
of the full expression exceed $0.56$, by squaring and $\pi>3.14$.

Give the ray from $A$ mass $E/D$, in $(0,1/4)$ by (4)–(5), and use
the ray from $C$ for the rest. This brings $A|BC$ down to at most $T$
since $a<d/4$. For $AB|C$, on the ray from $C$ the slack $T-Z(c)$ is
at least $(3+3d)E$ by (4) with $y=a+b>d$. The cost on the other
ray is at most $T+E$. In the case (3) the separate partition likewise
has sufficient slack.

It remains to treat (2) when $x\le a-c-d$. Put $m=E/D$.
We need $m(I(a)+I(b)-T)\le (1-m)(T-Z(c))$. Since $T\ge0$,
it suffices that
$$
 I(a)+I(b)\le (D-E)\,(T-Z(c))/E .
$$
When $d\ge1/4$ the right side is at least
$(0.56-0.38d^2)(3+3d)>2$ by concavity and the endpoint values.
We have $I(s)\le1$. For this last inequality put $v=2\arccos\sqrt s$.
Then $2I(s)=v\sin v$. Use $\sin v\le1$ up to $v=2$, and the tangent
line at $2\pi/3$ thereafter, whose product with $v$ has maximum
$(\sqrt3/2+\pi/3)^2/2<2$.

For $d\le1/4$ set $t=a/d$ and $u=b/d\ge1$. In the proof of (5)
use $\sqrt{55/16}>1.84$ to get $D\ge .42\pi\sqrt d$. By (4),
$E\le .38d^2\le .02\pi\sqrt d$. Thus the right side is at least $(2\pi/5)\sqrt d\,(4(t+u)-1)$. The left side is at
most $\pi\sqrt d(\sqrt t+\sqrt u)$. But
$\sqrt t+\sqrt u\le(2/5)(4(t+u)-1)$, by minimizing the difference
at $u=1$ and $\sqrt t=5/16$. This completes the proof.
