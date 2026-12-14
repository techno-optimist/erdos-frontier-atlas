# Centroid separation does not imply superadditivity of capacity

Let $c$ denote logarithmic capacity and $m_K$ the equilibrium centroid of a continuum $K$. Even for $a=c(E)\ge b=c(F)>0$ and disjoint continua, the implication
$$
 |m_E-m_F|\ge 2(a+b)\quad\Longrightarrow\quad c(E\cup F)\ge a+b
$$
is false. It remains false for strict separation and for a smallest enclosing circle supported by an acute triangle with two vertices in the larger component.

## The disk and the interval

Take $F$ to be the closed unit disk and $E=[2,B]$ with $B=400$. Then $b=1$, $a=(B-2)/4$ and the centroid distance is exactly $(B+2)/2=2(a+b)$. The exterior map $z\mapsto z+1/z$ of the unit disk onto the exterior of $[-2,2]$ has derivative one at infinity. It maps the complement of the union conformally onto the complement of
$$
 K=[-2,2]\cup[5/2,T],\qquad T=B+1/B.
$$
Thus $c(E\cup F)=c(K)$ by the Green function expansion at infinity.

Let $I=[-2,T]$, $\sigma=\omega_I-\omega_K$, where $\omega$ denotes equilibrium probability. In the energy norm of [the two-contact argument](cover.md), the equilibrium potential of $I$ is constant on $K$, giving
$$
 \|\sigma\|^2=\log\frac{c(I)}{c(K)}.
$$
For $r=1/4$ put $\phi(z)=(1-|z-9/4|/r)_+$. If $\tau_s$ denotes the uniform probability on the circle of radius $s$ centered at $9/4$, define
$$
 \mu=r^{-1}\int_0^r\tau_s\,ds-\tau_r .
$$
Its logarithmic potential is $-\phi$, by averaging $\log\max(s,|z-9/4|)$, and $\|\mu\|^2=1/2$ by integrating $\phi$ against $\mu$. The energies are finite by the same circle formulas. Consequently
$$
 \log\frac{c(I)}{c(K)}\ge 2\left(\int\phi\,d\omega_I\right)^2
 \ge \frac1{36\pi^2 T}.
$$
Indeed on the gap the arcsine density is $1/(\pi\sqrt{(x+2)(T-x)})\ge1/(\pi\sqrt{(9/2)T})$ and the tent integrates to $1/4$ on the real line. But
$$
 \log\frac{c(I)}{a+b}
 =\log\left(1+\frac1{B(B+2)}\right)
 <\frac1{B(B+2)}
 <\frac1{36\pi^2 T}
$$
since $\pi^2<10$ and $B=400$. Hence $c(E\cup F)<a+b$.

## Strict separation and acute support

First translate the interval to $[2+\varepsilon,B+\varepsilon]$ with $\varepsilon>0$ sufficiently small. Capacity of the union is upper semicontinuous under this change by outer approximation, so the strict deficit persists. The separation is now strict. Adjoin to the translated interval the short vertical segment joining $H\pm i\tau$ with $H=B+\varepsilon$. As $\tau\downarrow0$ the resulting continua decrease to the translated interval. Their capacities converge by outer continuity, and their equilibrium measures converge weakly by upper semicontinuity of the energy and uniqueness of the equilibrium probability. Thus the deficit and strict centroid separation both persist for small positive $\tau$.

The circumcircle through $-1,H\pm i\tau$ has center $x=(H-1)/2+\tau^2/(2(H+1))$ on the real axis and radius $x+1$. It contains the disk and the enlarged interval. Its center is inside the triangle for small $\tau>0$, so this is the smallest enclosing circle and the triangle is acute.

These examples concern a proposed intermediate inequality in the two-component covering problem. They do not contradict the desired bound of two for the disk cover. The single enclosing disk already costs less than twice the union capacity in the initial example. Apply the [two-interval comparison](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/) with anchors $-1,B$ and lengths $3,B-2$ to get $c(E\cup F)\ge(B+1)/4$. In fact the inequality is strict. The same comparison applies on replacing $F$ by the smaller closed disk internally tangent at $-1$ and of radius $3/4$. Its Green function is strictly positive on an open arc of the original unit circle, so adjoining the unit disk strictly increases capacity. The enlarged-interval perturbation can thus also be taken sufficiently small to preserve a strict one-disk bound.
