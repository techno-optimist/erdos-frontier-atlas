# Equality examples for the exterior derivative bound

The upper function of $\eta$ in [the derivative estimate](loewner.md) is attained for every $0\le\eta\le1$. In fact each $0<L\le1/20$ is also possible.

Fix such $\eta,L$. Put $\Lambda=(1+\sqrt\eta)^2$, and choose $0<\zeta<1$ with $(1-\zeta)^2/\zeta=L$. We use the variables of the derivative estimate. First construct the real flow starting at $\zeta$, with angle $\theta=0$, by choosing the driving probability to give equal weight to the points $e^{\pm i\varphi}$. Choose $\varphi$ so that
$$
 b=2(1-\cos\varphi)=a(\lambda-1),\qquad
 \lambda=\max(1,\sqrt{\Lambda/R}).
$$
To justify the choice, solve
$$
 \dot a=\frac{a+4}{\lambda},\qquad
 R=e^{-t}a/L,\qquad a(0)=L
$$
until $R=\Lambda$. While $1\le R\le\Lambda$ and $a\le1$, we have $0\le b\le a\le1$ and
$$
 \frac{\dot R}R=\frac{4-b}{a+b}\ge\frac32,\qquad
 \frac{d\log a}{d\log R}=\frac{a+4}{4-b}\le\frac53.
$$
Consequently $a\le L\Lambda^{5/3}<1$ throughout, and $R$ reaches $\Lambda$ at a finite time $t_*$, possibly zero. Thereafter set $b=0$, taking the driving point 1.

With this driving probability fixed as a function of time, solve the radial equation on the disk. The solution maps remain holomorphic and injective by analytic dependence and uniqueness of the ODE, and stay in the disk because each nonzero trajectory has decreasing modulus. On the positive trajectory starting at $\zeta$ the prescribed values $a,R$ are exactly those of the flow by (2) of the derivative estimate. After $t_*$ the flow satisfies
$$
 \frac{d}{dt}\left(e^t\frac{w}{(1+w)^2}\right)=0,
$$
so $e^t w(t,\cdot)$ converges locally uniformly to the normalized univalent function
$$
 f=e^{t_*}\frac{w(t_*,\cdot)}{(1+w(t_*,\cdot))^2}.
$$
Here $w/(1+w)^2$ is injective on the disk by direct multiplication.

Let $z_0$ be the second Taylor coefficient of $f$. Then $\Phi(v)=1/f(1/v)+z_0=v+O(1/v)$ maps the exterior unit disk onto the complement of a compact continuum of capacity 1 and centroid zero. It omits $z_0$, which is real by symmetry. Put $x=\Phi(1/\zeta)$. The identities of the derivative estimate through (4) hold with $x$ real even before we check $x\ge2$.

Since $\theta=0$, we have $C_\kappa/\dot R_\kappa=y=\lambda-1$. Thus
$$
 1-\frac{x-2}{L}=\int_1^\Lambda(\sqrt{\Lambda/R}-1)\,dR
 =(\sqrt\Lambda-1)^2=\eta.
$$
In particular $x\ge2$. Finally
$$
 Q_x=\int_1^\Lambda (1-\sqrt{R/\Lambda})\frac{dR}{R}
 =\log\Lambda-2+\frac2{\sqrt\Lambda}
 =2\log(1+\sqrt\eta)-\frac{2\sqrt\eta}{1+\sqrt\eta},
$$
as claimed.
