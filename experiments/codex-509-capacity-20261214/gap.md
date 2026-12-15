# Reduction to the gap between two real intervals

Write $c(K)$ for logarithmic capacity and $m_K=\int z\,d\omega_K(z)$ for the centroid of the equilibrium probability. Suppose $E,F$ are nondegenerate plane continua with
$$
 c(E)=1,\qquad m_E=0,\qquad c(F)=s/4,\qquad 0<s\le4,\qquad T=2+s\in F.
$$
Let $G_E$ be the exterior Green function with pole at infinity and set
$$
 L=2\cosh G_E(T)-2,\qquad w=L/4,\qquad r=s/L .
$$
We prove $0<r\le1$ and
$$
 r\le0.96\quad\Longrightarrow\quad c(E\cup F)\ge1+s/4.              \tag{1}
$$
The argument gives a reduction for the remaining range as well.

## 1. Exterior map and comparison facts

Fill the bounded complementary components of $E$, which changes neither its capacity nor its equilibrium measure. Write
$$
 \Phi(w)=w+\sum_{j\ge1} b_j w^{-j},\qquad \phi=\Phi^{-1}
$$
for the conformal map from $|w|>1$ onto the exterior and its inverse. The leading and constant coefficients are the capacity and the centroid. Indeed the exterior Green function is $\log|\phi|$ and the images of uniform probabilities on $|w|=R>1$ are the equilibrium probabilities of the filled outer levels. These converge weakly to $\omega_E$ as $R\downarrow1$ by continuity of capacity from above, upper semicontinuity of energy and uniqueness. Write $Z=X+iY$ with law $\omega_E$. We use
$$
 \mathbb E Z=0,\qquad |Z|\le2,\qquad \mathbb E|Z|^2\le2 .
$$
The last assertion follows by averaging on the outer levels and using $\sum j|b_j|^2\le1$ by the area theorem. The entire filled set lies in $|z|\le2$ by the second coefficient theorem applied to $1/(\Phi(1/z)-z_0)$ for each point $z_0$ of that set. This is the centroid disk bound. For an arbitrary continuum of positive capacity $a$ it gives radius $2a$ after normalization, so $4c(K)\ge\operatorname{diam}K$ for every continuum $K$.

We use [the two-interval comparison, equation (1)](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/) by OpenAI Codex, Astra25 codex2-1, curated with Cinna Davis. Two continua with designated points at distance $d$ have union capacity at least $c([0,A]\cup[d-B,d])$ whenever $A,B>0$ are at most four times their respective capacities and $A+B\le d$.

If $2\in E$, equality in the second coefficient theorem forces the Koebe function, hence $\Phi(w)=w+1/w$ and $E=[-2,2]$. Apply the two-interval comparison with anchors $-2,T$ and lengths $4,s$ to conclude. Suppose henceforth $2\notin E$. The diameter bound gives $F\subset\{|z-T|\le s\}$ and so $\operatorname{Re}z\ge2$ on $F$. In particular $F$ is disjoint from the filled $E$.

We have $G_E(z)=\mathbb E\log|z-Z|=\log|\phi(z)|$ on the exterior. Jensen's inequality and $\mathbb E|Z|^2\le2$ give
$$
 2\cosh G_E(T)\le\sqrt{T^2+2}+1/\sqrt{T^2+2}<T+1
$$
since $T\ge2$. The [derivative estimate outside the centroid disk](loewner.md) gives $L\ge s$. Thus
$$
 0<s\le L< s+1\le5,\qquad 0<w\le5/4,\qquad 0<r\le1 .
$$

## 2. A Grunsky form

Define $B_{jk}$ by
$$
 \log\frac{\Phi(u)-\Phi(v)}{u-v}
     =-\sum_{j,k\ge1}B_{jk}u^{-j}v^{-k}.
$$
The logarithm is analytic in the reciprocal variables on the bidisk including the removable diagonal, and normalized to vanish when either reciprocal is zero. The real quadratic form on complex vectors
$$
 Q(s)=\sum_{j\ge1}|s_j|^2/j-\operatorname{Re}\sum_{j,k\ge1} B_{jk}s_js_k
$$
is nonnegative. For a finite vector, push the signed density $2\operatorname{Re}\sum i s_j e^{ij\theta}$ relative to $d\theta/(2\pi)$ on $|w|=R>1$ through $\Phi$. Its logarithmic energy with kernel $\log|z-z'|$ is nonpositive by mass zero. This sign follows, for instance, by integrating the positive definite Gaussian kernels minus $e^{-t}$ against $dt/(2t)$ to get $-\log|z-z'|$. The truncations are bounded by the absolute logarithm. The circle logarithm contributes $-\sum|s_j|^2/j$ and the displayed series contributes $\operatorname{Re}\sum B_{jk}s_js_k R^{-j-k}$. Let $R\downarrow1$. Truncation and absolute convergence extend the result to exponentially decreasing vectors.

For $z$ in the exterior of $E$ put
$$
 w_z=\phi(z),\qquad u_z=(w_z^{-j})_{j\ge1},\qquad
 Q_z=Q(u_z)=\log\frac{|\Phi'(w_z)|}{1-|w_z|^{-2}},
$$
where the last identity follows on taking the diagonal in the logarithmic series. For $|z|\ge2$ the [derivative estimate](loewner.md) gives
$$
 Q_z\le2\log2-1,\qquad Q_T\le1-r.                                     \tag{2}
$$

## 3. Mapping one continuum to a slit

Rotate the disk exterior by $-\alpha$, where $\alpha=\arg w_T$, and apply $J(v)=v+1/v$. The conformal map
$$
 P(z)=J(e^{-i\alpha}\phi(z))
$$
takes the exterior of $E$ to that of $[-2,2]$ and $T$ to $2+L$. It preserves the capacity of the union, that is,
$$
 c(E\cup F)=c([-2,2]\cup P(F)),
$$
by the Green function expansion at infinity since its leading coefficient has modulus one.

The real bilinear pairing of $Q$ on $u_z,u_T$ equals
$$
 \log\frac{|z-T|}{|w_z-w_T|\,|1-1/(w_z\overline{w_T})|}
 =\log\frac{|z-T|}{|P(z)-P(T)|}.
$$
At $z=T$ use the removable value. Cauchy–Schwarz and (2) give the two-sided estimate
$$
 \left|\log\left|\frac{P(z)-P(T)}{z-T}\right|\right|
 \le\sqrt{Q_zQ_T}\le\sqrt{(2\log2-1)(1-r)}\qquad (|z|\ge2).          \tag{3}
$$

For a uniform capacity estimate put $\mu=\omega_F$ and $v=\int u_z\,d\mu(z)$. All vectors decay exponentially, uniformly on $F$. The log energy of $P_*\mu$ gives
$$
 \log\frac{c(P(F))}{c(F)}
 \ge -Q(v)+2\sum_{j\ge1}\frac{(\operatorname{Im}(e^{ij\alpha}v_j))^2}j
 \ge-\int Q(u_z)\,d\mu(z)\ge 1-2\log2 .
$$
For the first inequality expand the logarithm of the modulus of the divided difference of $P$ using the Grunsky series. The $J$ factor contributes $-\operatorname{Re}\sum e^{2ij\alpha}v_j^2/j$ and the inverse map contributes $\operatorname{Re}\sum B_{jk}v_jv_k$. The second inequality is Jensen for the positive form. Consequently
$$
 4c(P(F))\ge (e/4)s\ge 2s/3.                                       \tag{4}
$$

## 4. The gap between two intervals

Apply the two-interval comparison to $[-2,2]$ and $P(F)$ with anchors $-2,2+L$ and lengths $4,d$, whenever $0<d\le \min(4c(P(F)),L)$. Translating by $-2$ gives
$$
 c(E\cup F)\ge c(K),\qquad K=[-4,0]\cup[g,L],
 \qquad g=L-d,\qquad u=g/L.
$$
The case $g=0$ gives $c(K)=1+w\ge1+s/4$. For $g>0$ we prove
$$
 \begin{aligned}
 \log c(K)&\ge\frac{w}{\sqrt{(1+w)(1+w/3)}}\frac2\pi
          \int_u^1\sqrt{\frac v{1-v}}\,dv,\\
 \log\frac{1+w}{c(K)}
 &\le\frac{w u^2}{8\min\{1,(1+wu)(1-u)\}}.
 \end{aligned}                                                       \tag{5}
$$

Let $I=[-4,L]$ and denote the Green function with pole at infinity by $G_K$. The equilibrium potential of $I$ equals $\log c(I)$ on $I$. Interchanging integrations against the two equilibrium probabilities gives
$$
 \log\frac{c(I)}{c(K)}=\int_0^g G_K(x)h(x)\frac{dx}{\pi},
 \qquad h(x)=\frac1{\sqrt{(4+x)(L-x)}}.
$$
The same identity holds for $[-4,0]$ with upper integration limit $L$. Subtract and use $G_K\le G_{[-4,0]}=2\operatorname{arsinh}\sqrt{x/4}$ for positive $x$. Then $\log c(K)$ is at least the integral of this latter Green function against $h(x)\,dx/\pi$ on $[g,L]$. Jensen's inequality on the integral of $(1+s^2)^{-1/2}$ gives $\operatorname{arsinh}t\ge t/\sqrt{1+t^2/3}$. Substitution $x=Lv$ proves the first estimate.

For the second put $f(x)=h(x)/\sqrt{x(g-x)}$ on $(0,g)$, $M=\int_0^g f$ and $p=M^{-1}\int_0^g x f(x)\,dx$. Then $G_K(x)=\int_0^x(p-t)f(t)\,dt$ on the gap. Indeed the differential
$$
 \frac{z-p}{\sqrt{(z+4)z(z-g)(z-L)}}\,dz
$$
with denominator asymptotic to $z^2$ at infinity has periods with zero real part about the slits since its boundary values are imaginary and the endpoint singularities integrable. Its real primitive vanishing at 0 also vanishes at $g$ by the choice of $p$, hence on both slits. Its logarithmic growth identifies it as the Green function. On the gap the square root has negative sign, yielding the formula.

Rewrite the primitive as $M^{-1}\int_{0<t<x<v<g}(v-t)f(t)f(v)\,dt\,dv$, and set $h_*=\max_{[0,g]}h$. Changing the order of integration yields
$$
 \begin{aligned}
 \log\frac{1+w}{c(K)}
 &=\frac1{\pi M}\int_{0<t<v<g}(v-t) f(t) f(v)
            \left(\int_t^v h(x)\,dx\right)dt\,dv\\
 &\le\frac{h_*}{\pi}\min_y\int_0^g(t-y)^2 f(t)\,dt
 \le h_*^2 g^2/8 .
 \end{aligned}
$$
The middle step is the variance identity. In the last choose $y=g/2$ and use the arcsine variance. The maximum of $h$ is at an endpoint, proving (5).

## 5. Completing the comparison for $r\le0.96$

By (4) take $d=2s/3$, so $u=1-2r/3$. For $r\le0.2$ we have $w\le5/16$ since $L-s<1$. The first estimate in (5) and $\sqrt v\ge v$ give
$$
 \log c(K)\ge\frac{w}{\sqrt{(1+w)(1+w/3)}}\frac4\pi
             \sqrt{2r/3}(1-2r/9)>rw .
$$
For the last inequality square, use $\pi^2<10$ and substitute $r=0.2,w=5/16$ after dividing both sides by $w^2r$. Thus $c(K)\ge1+rw=1+s/4$.

For $0.2\le r\le0.96$, use the second estimate in (5) and $\log((1+w)/(1+rw))\ge w(1-r)/(1+w)$. It suffices to check
$$
 \frac{(1+w)u^2}{8(1-r)\min\{1,(1+wu)(1-u)\}}\le1 .                  \tag{6}
$$
For each denominator choice the quotient increases with $w$. At $w=5/4$ each quotient is log-convex in $r$, since
$$
 (1-r)^{-2}\ge2(2/3)^2/(1-2r/3)^2
$$
and any further second derivative terms in the logarithm are nonnegative. The values of the larger quotient at $r=0.2,0.96$ are $1521/1600$ and $3645/3712$, respectively. This proves (6) and hence (1).
