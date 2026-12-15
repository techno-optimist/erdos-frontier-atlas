# A large disk containing two vertices

Write $H(K)$ for the least sum of disk radii and $\operatorname{cap}K$ for logarithmic capacity. Consider local minima of $\operatorname{cap}K/H(K)$ on unions of three disjoint nondegenerate continua, with the separate partition active, as in [the ray test](endpoint.md). Normalize the smallest enclosing circle to the unit circle. Suppose $A$ contains the vertex $1$ of an acute supporting triangle, and $C$ contains both other vertices $P_1,P_2$. Use $a,b,c$ for the individual radii of $A,B,C$.

**Claim.** There is an absolute $\delta>0$ such that $c>1-\delta$ implies $2\operatorname{cap}K\ge H(K)$. No explicit $\delta$ is obtained here.

Two ingredients of possible separate interest are a two-point estimate near equality in the diameter bound, and quantitative slack in the near-disk comparison on two rays.

## 1. Two points near the diameter bound

Let $E$ be a continuum of capacity one and $z_0\in E$. Write $G$ for its exterior Green function, extended by zero on the boundary. If $z_1,z_2$ belong to the exterior or its boundary, put
$$
 L_j=2\cosh G(z_j)-2,\quad D_j=4+L_j-|z_j-z_0|,\qquad
 D=L_1+L_2+D_1+D_2 .
$$
Then $D_j\ge0$ and for $D$ sufficiently small
$$
                         |z_1-z_2|=O(D).                         \tag{1}
$$
All constants are absolute. It suffices to prove this for exterior points by continuity.

Take the exterior map $\Phi(w)=w+O(1)$ and use the radial Loewner representation for the normalized univalent function
$$
 f(\zeta)=1/(\Phi(1/\zeta)-z_0).
$$
We use the notation and the same representation theorem as in [the derivative estimate](loewner.md). Start two points at $w_j(0)=1/\Phi^{-1}(z_j)$ in the same flow
$$
 \dot w=-w\int\frac{1+\kappa w}{1-\kappa w}\,d\sigma_t(\kappa),
 \qquad \lim_{t\to\infty}e^t w_j(t)=1/(z_j-z_0),
$$
where $\sigma_t$ are probabilities on the unit circle. Put $r_j=|w_j|$, $a_j=(1-r_j)^2/r_j$, $b_j=|1-\kappa w_j/r_j|^2$. Direct differentiation gives
$$
 \frac{d}{dt}[(a_j+4)e^{-t}]=-(a_j+4)e^{-t} p_j,
 \qquad p_j=\int\frac{b_j}{a_j+b_j}\,d\sigma_t.
$$
The expression in brackets falls from $4+L_j$ to $|z_j-z_0|$. This proves nonnegativity and gives $\int_0^\infty p_j\,dt\le D_j/3$ for $D$ small. Also
$$
              a_j=4(e^t-1)+O(De^t).
$$
More precisely the absolute error is at most $De^t$.

Take $T=10D$ with $2T<1$. Some $t_*\in[T,2T]$ has $p_1+p_2<1/4$. At this time some common $\kappa$ then has $b_j\le a_j$ for both points. Thus the two $u_j=1/w_j$ differ by $O(\sqrt T)$ there, since $a_j=O(T)$ and the two phases are within $O(\sqrt T)$ of the same phase.

Take distinct initial points. The equation for $u$ has integrand $u+2\kappa u/(u-\kappa)$, so
$$
 \frac{d}{dt}\log|e^{-t}(u_1-u_2)|=-2\Re\int X_1 X_2\,d\sigma_t,
 \qquad X_j=\frac{\kappa w_j}{1-\kappa w_j}.
$$
For $t_*\le t\le1$, $a_j$ is comparable to $t$ and $|X_j|\le O(t^{-1/2})$. With $X_j^0=r_j/(1-r_j)$ we have
$$
 |X_j-X_j^0|=\frac{\sqrt{b_j}}{\sqrt{a_j(a_j+b_j)}},\quad
 X_j^0=\frac1{2\sqrt t}+O(1+D/t^{3/2}).
$$
The latter follows from $X_j^0=1/\sqrt{a_j}+O(1)$ and $a_j=4t+O(t^2+D)$. Thus the derivative of the logarithm is
$$
 -\frac1{2t}+O\left(t^{-1/2}+D/t^2+(\sqrt{p_1}+\sqrt{p_2})/t\right).
$$
The error has bounded integral by Cauchy–Schwarz, since $D/t_*\le1$. For $t\ge1$, $a_j\gg e^t$ gives $|X_j|=O(e^{-t})$. Integrating from $t_*$ to infinity gives a factor $O(\sqrt{t_*})$ on the initial difference. The terminal difference equals $z_1-z_2$ after the exponential normalization. This proves (1).

## 2. A consequence for a sequence of counterexamples

Suppose $c\to1$ along counterexamples. Put
$$
 h=a+b+c=1-d,\qquad \epsilon=1-c=a+b+d .
$$
The only possible paired partitions are $AB|C$ and $A|BC$ since $A,C$ together already supply a global support. If $d>0$ both pairs occur and $b>d$ by [separation](structure.md) and [the covering inequality](weights.md). Thus $\max(a,b)\ge\epsilon/4$ in any case.

Recall the radius cost $F(s)=2\sqrt{s(1-s)}\arccos\sqrt s$ for $s\in[0,1]$, with the integral continuation beyond 1. Set $J(t,r)=F(t+r)-F(t)$, $Z(t)=F(t)-F(t+d)$, and $U=-2h\log h$. We use [the scaled ray comparison](diameter.md) and [the near-disk bound](harmonic.md). In particular it suffices to bound each active partition by $U$ on the same mixture of rays. On the ray through $1$, a disk of radius $r$ containing $P_1,P_2$ has center of real part at most $-1+r$ by Section 5 of [the ray test](endpoint.md). Thus the paired costs are at most $Z(h-c)$ and $Z(a)$ respectively, both at most $U$. A global disk, if active, has cost at most zero on every ray through a vertex.

Consequently for the center $d_B=x+iy$ of the individual disk at $B$ we must have
$$
                    x>1-2a-b.                                  \tag{2}
$$
Otherwise the separate cost on the ray through $1$ is at most $Z(h-c)$ by placing $B$ next to $A$. In fact
$$
                         |1-d_B|=O(\epsilon).                     \tag{3}
$$
Indeed by the near-disk bound the separate cost there is at most
$$
              F(a)+b F(L)/L-F(\epsilon),\qquad L=\max(b,|1-d_B|).
$$
For small $\epsilon$, $F(\epsilon)-F(a)\gg (\epsilon-a)/\sqrt\epsilon$ by the derivative at small radii. Since $F(L)/L\le\pi/\sqrt L$, a positive cost implies (3).

Write $m=\operatorname{cap}C$, so $c/2\le m<1/2$. Let $D$ denote the larger-radius component among $A,B$, take its equilibrium probability $\nu$, and put $m_D=\operatorname{cap}D\ge\epsilon/8$. We use the sharp one-continuum bound throughout. Testing capacity with $(1-t)\omega_C+t\nu$ gives
$$
 O(\epsilon)\ge \log(\operatorname{cap}K/m)
   \ge 2t(1-t)\int G_C\,d\nu +t^2\log(m_D/m).
$$
Take $t=\sqrt{\epsilon/|\log\epsilon|}$. Some $z\in D$ then satisfies
$$
       |z-1|=O(\epsilon),\qquad G_C(z)=O(\sqrt{\epsilon |\log\epsilon|}).     \tag{4}
$$
Here $D$ lies in the exterior of $C$ by [the tree structure](structure.md), and (3) gives the first bound.

Pass to limits of the vertices and to a Hausdorff limit $C_*$ of $C$. It has enclosing radius one and capacity $1/2$ by the one-continuum bound and the lower semicontinuity argument in [the existence proof](structure.md). It is a diameter segment. Indeed the equilibrium centroid disk has radius one and hence center zero, and equality in the second coefficient theorem at any unit contact forces a segment, as in [the two-continuum proof](two.md). Moreover $1\in C_*$. Otherwise the equilibrium probabilities of $C$ converge weakly to that of $C_*$ by compactness, upper semicontinuity of logarithmic energy and uniqueness. At $z\to1$ away from $C_*$ their potentials converge to the limiting potential, contradicting (4). Thus $C_*=[-1,1]$.

At least one of $P_1,P_2$ tends to $-1$ because the triangle contains zero. In fact **both do**. Otherwise label them $P_1\to1$, $P_2\to-1$ and let $s=|1-P_1|$. Write $P_1=-e^{i\theta_1}$, $P_2=-e^{-i\theta_2}$ after reflection, where $\theta_j>0$ and $\theta_1+\theta_2<\pi$. Then
$$
 |1-P_2|\ge 2-O(s^2),\qquad |P_1-P_2|\ge 2-O(s^2)
$$
since $\theta_2\le\pi-\theta_1=O(s)$. But $|P_1-P_2|\le2c$, so $s\gg\sqrt\epsilon$. Apply (1) to $C/m$ with base point $P_2/m$ and the two other points $P_1/m,z/m$. Since $m<1/2$, the distance lower bounds and (4) give
$$
                    s\le O(s^2+\epsilon |\log\epsilon|),
$$
a contradiction. This proves $\theta_1,\theta_2\to0$.

## 3. Quantitative near-disk slack

Give the ray through $P_j$ weight proportional to $1/\sin\theta_j$. Denote the resulting weighted average by $\mathbb E_P$ and put
$$
       V=\mathbb E_P(\Im P)^2=\sin\theta_1\sin\theta_2>0,
       \qquad \mathbb E_P\Im P=0 .
$$
For any selected disk of radius $r\ge c$ (hence $r\to1$) with center $d_0$, we claim the averaged cost is at most
$$
                             F(r)-k V                           \tag{5}
$$
for some absolute $k>0$ along the sequence.

Use [the triangle reduction](harmonic.md), including the one-pair version for a diameter. The cost on a ray is at most $r\mathbb E_\mu[F(R)/R]$ where $R$ is the mean of the distances from $P$ to a pair of contacts, $0<R\le2$. The weights $\mu$ obey $\mathbb E_\mu(1/R)\le1/r$, and $\mathbb E_\mu R=\mathbb E_\lambda|P-W|$, where $W=d_0+rZ$ is the random contact under the original probabilities. This last identity follows since the pair weights incident to each vertex sum to twice its original weight.

For $u=1/R\ge1/2$ let $v(u)=F(R)/R=2\int_0^1(u-1)/(1+(u-1)t^2)\,dt$. At $u_0=1/r\in[1,2]$,
$$
 v(u_0)+v'(u_0)(u-u_0)-v(u)
 =2(u-u_0)^2\int_0^1
 \frac{t^2\,dt}{(1+(u_0-1)t^2)^2(1+(u-1)t^2)}
 \gg (u-u_0)^2/u .
$$
Since $v'(u_0)\gg1$ and $\mathbb E_\mu u\le u_0$, the difference $v(u_0)-\mathbb E_\mu v(u)$ is at least a positive absolute constant times $\mathbb E_\mu R-r$. Indeed
$$
 u_0^2(1/u-1/u_0)=u_0-u+(u-u_0)^2/u.
$$

Put $p=P-d_0$. The inequality
$$
 |P-W|=|r-\bar Zp|\ge r-\Re(\bar Zp)+\tfrac14(\Im(\bar Zp))^2
$$
uses $|P-W|\le2$. Since $\mathbb E_\lambda Z=0$, it remains to lower-bound the average of the squared imaginary part. We have $|d_0|^2+r^2\le1$ by averaging contact norms squared, so $d_0=o(1)$. Regarding $p$ as a real two-vector, the determinant of $\mathbb E_P pp^T$ is the product of the two weights times the squared determinant of $P_1-d_0,P_2-d_0$. The latter determinant in absolute value is
$$
                  (1+o(1))(\sin\theta_1+\sin\theta_2),
$$
since $|P_1-P_2|=O(\sin\theta_1+\sin\theta_2)$. Hence the matrix has determinant $(1+o(1))V$ and bounded trace. Its smallest eigenvalue is at least a positive constant times $V$. This applies to the unit vector perpendicular to each $Z$, proving (5).

## 4. The final comparison

Use this mixture of the two $C$ rays. A far disk of radius $t$ containing $1$ (either $A$ or $AB$) has cost at most
$$
 J(1-t-(1+\Re P)/2,t).
$$
Indeed its projected center is at most $\Re P+t$. Its average is at most $-F(1-t)+O(tV)$ by Taylor's theorem, since $1+\Re P=O((\Im P)^2)$ and the first two derivatives of $J(x,t)$ in $x$ are $O(t)$ near $x=1$.

For $B$, (2) gives a gap at least
$$
 c+d-\tfrac12[x(1+\Re P)+y\Im P].
$$
The bracket has mean $O(V)$ and second moment $O(V)$. The gaps in this comparison tend to 1, so monotonicity and Taylor's theorem give average cost at most $J(c+d,b)+O(bV)$. Combining with (5) absorbs all $O((a+b)V)$ terms for large indices. The bounds for the three possible partitions are therefore
$$
 AB|C:\ Z(c),\qquad A|BC:\ Z(h-a),\qquad A|B|C:\ Z(c).
$$
For the last equality use $c+d+b=1-a$.

These suffice if $d=0$ or $a\ge d/4$ by [the diameter estimates](diameter.md). Otherwise $d>0$, $a<d/4$, $b>d$. The same estimates give $Z(c)\le U-.95d^2$, $Z(h-a)\le U+.38d^2$, and $Z(a)\le U-\sqrt d$ for small $d$. On the ray through $1$ the paired costs are $\le U$ and $\le Z(a)$ respectively. The separate cost there is at most $F(a)+F(b)-F(\epsilon)\le F(a)\le (\pi/2)\sqrt d$, since $F$ is increasing on a neighborhood of zero. Give this ray mass $.38d^{3/2}$ and the two-ray mixture the remaining mass. For small $d$ all three weighted costs are at most $U$, including the separate one since $.38\pi/2<.95$.

The ray comparison contradicts the assumed counterexample. This finishes the proof by contradiction.

## 5. An angular restriction

In fact for every $c_0>0$ there is $\eta>0$ such that counterexamples under the same hypotheses with $c\ge c_0$ must satisfy
$$
                        |P_1-P_2|\ge\eta.                      \tag{6}
$$
Suppose otherwise. By acuteness $\theta_1,\theta_2\to0$, and we may take $c\to c_*\in[c_0,1)$ by the result just proved, and $d$ convergent.

First suppose $d\to0$. Inequality (2) still holds since the paired partitions have acceptable bounds on the ray through $1$. The averaging of Section 4 works with the far disk gaps now bounded below by $c_0/2$ eventually. In particular all Taylor constants can depend on $c_0$, and we need a gain larger than any fixed multiple of $V$ in (5).

Here is the stronger gain. For disks of radius $r\ge c_0$, the averaged cost is at most $F(r)-M V$ for each fixed $M$ along the sequence, once the index is large enough. Suppose not. Passing to a subsequence we may take limits of the radii, centers and selected contact probabilities, with at most three atoms. The tangent inequality of Section 3 remains uniform up to constants depending on $c_0$. Thus
$$
          \mathbb E_{P,\lambda}\big[|r-\bar Zp|-r+\Re(\bar Zp)\big]
                           =O(V).
$$
The limiting integrand vanishes at each positive-weight contact. In the limit $P=-1$ and $p=P-d_0\ne0$ since $|d_0|^2+r^2\le1$. Therefore the limiting support of $Z$ consists of the two opposite directions parallel to $p$ and $|p|\le r$ by the sign condition in the vanishing integrand. Since the two corresponding points $W$ lie in the unit disk and $P$ is extreme there, $|p|=r$ and one contact is $P$. Its direction satisfies $|\Re Z|\ge r$ since the opposite contact $P-2rZ$ lies in the unit disk.

Choose one atom approaching that contact with weight bounded below. For this atom on both rays,
$$
 (\Im(\bar Zp))^2=
 (|r-\bar Zp|-r+\Re(\bar Zp))(|r-\bar Zp|+r-\Re(\bar Zp)).
$$
The second factor tends to zero. But the average of the left side is at least its underlying variance
$$
 \Pr(P_1)\Pr(P_2)[\Im(\bar Z(P_1-P_2))]^2\gg V,
$$
using $|\Re Z|\ge c_0/2$ eventually and $\Re(P_1-P_2)=o(\sin\theta_1+\sin\theta_2)$. This contradicts the displayed $O(V)$ bound.

Section 4 now applies as written except in the final small-$a$ adjustment, where $F(b)-F(\epsilon)=O(d)$ since $a<d/4$ and $\epsilon\to1-c_*>0$. This does not affect the strict final estimate.

Finally suppose $d\to d_*>0$. Pass to limits of the radii and middle projections, now with $b\ge d_*$ and $0<d_*\le1/2$. The horizontal comparison bounds on the rays from $1,P_1$ converge to, or improve upon, the diameter bounds with endpoints in $A,C$. Indeed for the near disk use $F$, for the opposite disk use the projection from one vertex, and for the middle disk use the nonnegative part of its projected gap as in [the separate case](separate.md). These are continuous bounds even for zero gap or zero radius.

At these limiting parameters [the diameter argument](diameter.md) yields a strictly favorable mixture for every partition. We detail the strictness. In that proof use $d=d_*$ and its notation $E,D$ after interchanging endpoints if needed. We have $E>0$ since $2d-U_{\rm target}\ge d^2$, where $U_{\rm target}=-2(1-d)\log(1-d)$, and
$$
 2d-F(1-d)\le (2/3)d^2+(4/15)d^3/(1-d)<d^2 .
$$
Its bound $Z(h-d/4)\le U_{\rm target}$ is strict by (4) there. When the far end radius $a<d/4$, use its weight $E/D$. For $A|BC$ this gives strictness since $Z(a)<Z(d/4)$. The slack for $AB|C$ still works for $b\ge d$ since the weight is below $1/4$. For the separate partition in case (3) there the same strict inequality of weights suffices. In case (2) the final comparison is strict since $0.56(3+3d)>2$ on the second range and $\sqrt t+\sqrt u<(2/5)(4(t+u)-1)$ for $u\ge1$ on the first. Thus a fixed mixture works for all sufficiently large indices, a contradiction. This proves (6).

There is a strengthening of (6). For $c\ge c_0$ each $P_j$ must also stay uniformly away from $-1$. Suppose $P_2\to-1$. By (6) and $|P_1-P_2|\le2c$ with $c$ bounded away from 1, the limiting $P_1$ is different from both $-1,1$. If $d$ tends to a positive limit the preceding strict diameter argument applies unchanged with $P_2$ in place of $P_1$.

Take $d\to0$ and again use the same weights, now tending to unit mass at $P_2$. For each near disk of radius $r\ge c_0$ containing $P_1,P_2$ with limiting radius below 1 there is a fixed strict improvement on $F(r)$ on the ray through $P_2$. Indeed otherwise the same limiting contact argument as above gives a diameter with one endpoint at $P=-1$. Equality in the [through-endpoint comparison](endpoint.md) requires this diameter to be radial. To pass to the limit in that comparison if the original supports were triangles, use the contact bound via pairs, retaining the actual integrals for pairs with two distinct limiting contacts of positive weight. Such integrals converge by dominated convergence (the two limiting contacts are separated, so at most one pole is close to the endpoint). The total pair weight on such pairs tends to one. In detail, vanishing of the tangent slack in Section 3 forces $R\to r$ for each pair with limiting positive weight. Hence its two limiting contacts must be the two distinct endpoints, one at $P$ and the other at distance $2r$. Thus the weighted integral loses a fixed positive amount in the nonradial case. But a radial disk of radius less than 1 through $-1$ cannot contain any other point of the unit circle, a contradiction.

For clarity regarding a possible zero limiting contact weight in this argument, the endpoint support conclusion for the original $\lambda$ concerns only atoms with positive limiting weight. The incidence identity for $\mu$ implies that any pair of positive limiting weight has both endpoint weights positive in $\lambda$. All other pairs may be bounded by the tangent bound itself.

Consequently the averaged separate and $AB|C$ costs have fixed slack for all large indices. On the dominant ray, use the continuous gap bounds and (2) as before, and on the other ray use the uniform upper bound 3. The same holds for $A|BC$ unless $a\to0$. In this last case $r=b+c\to1$ and the determinant argument of Section 3 still gives a gain $kV$ since $\theta_1$ stays away from $0,\pi$. The far disk has average cost at most $-F(1-a)+O(aV)$ as $1+\Re P=O((\Im P)^2)$ on both rays, with the gap uniformly positive since $P_1$ stays away from 1. Thus the bound $Z(h-a)$ still holds. The final weighting in Section 4 works again with the fixed slacks. This contradiction proves the strengthening.
