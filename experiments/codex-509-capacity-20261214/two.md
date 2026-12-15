# The sharp disk bound for two continua

**Proposed theorem.** Let $E,F$ be two disjoint nondegenerate compact
connected subsets of the plane. Write $a=c(E)$, $b=c(F)$ for their
logarithmic capacities and $R$ for the smallest enclosing radius of
their union. Then
$$
 \boxed{\displaystyle c(E\cup F)\ge\min\{a+b,R/2\}.}                 \tag{1}
$$
Consequently one or two closed disks suffice to cover the union
with total radii at most $2c(E\cup F)$. For a monic unit lemniscate
with two connected components this gives 2 in [Erdős #509](https://www.erdosproblems.com/509).
The proof does not handle an arbitrary number of components.

The [two-interval comparison](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/)
already proves (1) for support by a diameter. The difficulty is a
common enclosing circle supported by three vertices of an acute triangle.
Here we give a reduction based on the equilibrium centroid, and prove
the comparison it needs by controlling the effect of a conformal change
of variables on the second continuum. The proof is for review.

## 1. A point opposite an equilibrium centroid

Let $m_E=\int z\,d\omega_E(z)$ where $\omega_E$ is the equilibrium
probability. The individual disk of center $m_E$, radius $2a$ covers
$E$ by the second coefficient theorem. Indeed if $\Phi$ maps $|w|>1$
conformally onto the exterior of $E$ with expansion
$\Phi(w)=a w+m_E+O(1/w)$, use $a/(\Phi(1/z)-z_0)$ for $z_0\in E$.
The same applies to $F$, giving the covering consequence of (1).
Our main comparison is
$$
 \boxed{\displaystyle
 b\le a,\quad B\in F,\quad |B-m_E|\ge2a+4b
       \quad\Longrightarrow\quad c(E\cup F)\ge a+b .}              \tag{2}
$$
The aligned intervals of lengths $4a,4b$ meeting at an endpoint
give equality when a common endpoint is allowed. The range matters.
The [disk and long interval](centroids.md) show failure for some $b>a$
with the disk playing the role of $E$ here.

To reduce (1) to (2), normalize $R=1$ and put the common center at
0. We may assume $a,b<1/2$ by monotonicity. The center lies in the
convex hull of the contacts by minimality, so two or three contacts
suffice. Support by a diameter gives (1) by the cited comparison for
distinct components, or by $4a\ge\operatorname{diam}E$ for the same
component. Three contacts in one component would already force its
enclosing radius to be 1. We are left with an acute supporting
triangle. Call the component with two vertices $E$, relabeling if
necessary, and rotate the vertex in $F$ to $B=-1$.

If $a\le1/4$, use the [two-contact estimate](cover.md), which exploits
both vertices in $E$ through separate nested chains of measures. Thus
assume $1/4<a<1/2$. We claim
$$
 |B-m_E|\ge2-2a .
$$
Both vertices in $E$ have positive scalar product with $m_E$, since
they are within $2a<1$ of it. A positive combination of the two vertices
is real and positive since the triangle contains 0 in its interior.
Thus $x=\operatorname{Re}m_E>0$. Take a vertex whose imaginary part
has sign opposite to that of $m_E$ (either if the latter is real).
Its squared distance from $m_E$ is at least $(1-x)^2$. Hence
$x\ge1-2a$ and the claim follows.

Take $b'=\min(b,1/2-a)$. Then $0<b'\le a$ and $2a+4b'\le2-2a$.
Use (2) for a subcontinuum of $F$ through $B$ of capacity $b'$.
This gives (1) by monotonicity. For clarity, one may use connected
outer approximations of $F$ by finite unions of closed grid squares
and follow a continuous traversal starting at $B$ up to the desired
capacity. This uses [continuity of capacity on continua](https://arxiv.org/abs/2105.09771).
The outer approximations eventually miss $E$ and lie in arbitrarily
small neighborhoods of $F$. Outer continuity gives the result in
the limit.

## 2. Normalization and the exterior slit

Translate, rotate and rescale for (2) so that $a=1$, $m_E=0$ and
$B$ is real and positive. Put $s=4b\le4$ and $T=2+s$. We can suppose
$B=T$. Indeed $F$ lies in the closed disk of center $B$, radius $s$.
Translating $F$ left by $B-T$ cannot increase any distance between
the two sets, since $\operatorname{Re}E\le2$ and the translated
$F$ lies to the right of this line or on it. The transfinite diameter
characterization then shows that capacity cannot increase. If $2\in E$,
the equality case of the second coefficient theorem gives $E=[-2,2]$
and we can use the two-interval comparison at $-2,T$ directly.
In all other cases the entire disk of center $T$, radius $s$ misses
the filled $E$.

Write $\phi$ for the inverse of $\Phi$, $G(z)=\log|\phi(z)|$,
$J(w)=w+1/w$, $\alpha=\arg\phi(T)$ and
$$
 P(z)=J(e^{-i\alpha}\phi(z)),\qquad
 L=P(T)-2=2\cosh G(T)-2,\quad w=L/4,\quad r=s/L .
$$
In these formulas $w$ as a real parameter will be used only after
the exterior map has been evaluated. The [gap estimate](gap.md)
gives $0<r\le1$, $w\le5/4$, $rw\le1$, and proves (2) for $r\le24/25$.
It also shows that for any $u$ with $0\le u<1$ and
$4c(P(F))\ge L(1-u)$ we have
$$
 \log\frac{1+w}{c(E\cup F)}
     \le\frac{w u^2}{8\min\{1,(1+wu)(1-u)\}}.                       \tag{3}
$$
This follows by mapping the exterior union to the exterior of
$[-2,2]\cup P(F)$, and applying the two-interval comparison with
anchors $-2,2+L$ and lengths $4,L(1-u)$.

## 3. Stretch from the anchor

For $z$ in the closed disk of center $T$, radius $s$, put
$$
 Q_z=\log\frac{|\Phi'(\phi(z))|}{1-|\phi(z)|^{-2}} .
$$
By the [exterior derivative estimate](loewner.md), we have
$$
 0\le Q_z\le2\log2-1<25/64,\qquad Q_T\le1-r.                         \tag{4}
$$
Here the first inequality applies in every direction, since $|z|\ge2$.
For $z\ne T$, direct subtraction in $J$ gives
$$
 |P(z)-P(T)|=|\phi(z)-\phi(T)|\,|1-1/(\phi(z)\overline{\phi(T)})|.
$$
Consequently
$$
 \left|\log\frac{|P(z)-P(T)|}{|z-T|}\right|
      \le\sqrt{Q_z Q_T}.                                            \tag{5}
$$
Indeed the negative of the logarithm is the real pairing in the
nonnegative Grunsky form of [the gap estimate](gap.md) on
$(\phi(z)^{-j})_{j\ge1}$ and $(\phi(T)^{-j})_{j\ge1}$. Use Cauchy–Schwarz.
The derivative limit gives (5) at $T$ as well.

Set $v=\sqrt{1-r}$. The univalent map
$$
 H(\zeta)=\frac{P(T+s\zeta)-P(T)}s
$$
satisfies $|\log |H(\zeta)/\zeta||\le5v/8$ on the unit disk.
Apply the [radial distortion theorem](radial.md) to this map and
the continuum $(F-T)/s$, which contains 0 and has capacity $1/4$.
The distortion constant there is at most $16/5$, so
$$
                 4c(P(F))\ge s\,e^{-2v}.                            \tag{6}
$$

## 4. Closing the gap

Suppose $r\ge24/25$, so $0\le v\le1/5$. Since
$\operatorname{artanh}v\ge v$, we have
$r e^{-2v}\ge(1-v)^2$. Thus (6) allows $u=2v-v^2$ in (3).
Since $\log((1+w)/(1+rw))\ge w(1-r)/(1+w)$, it remains to show
$$
 (1+w)(2-v)^2
        \le 8\min\{1,(1+wu)(1-u)\}.                               \tag{7}
$$
Both $(1+w)$ and $(1+w)/(1+wu)$ increase in $w$, so use
$w=1/r=1/(1-v^2)$. Then $(1+wu)(1-u)\le1$ since $u\ge v^2$.
Multiplication by $1-v^2$ reduces (7) to
$$
 8(1+2v-2v^2)(1-v)^2-(2-v^2)(2-v)^2
   =v(8-38v+44v^2-15v^3)\ge0 .
$$
This proves $c(E\cup F)\ge1+rw=1+b$, as needed for (2).
Together with Section 1 it proves (1).
