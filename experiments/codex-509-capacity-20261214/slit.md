# Why the angular integral needs an absolute value

The kernel in [the radial estimate](radial.md) is
$2\operatorname{Re}(M^2)-1$, where
$M(z)=z\int(z-u)^{-1}d\omega_K(u)$. Its average on the unit circle
is one for a continuum strictly inside. For a segment $K=[0,R]$,
$0<R<1$, it is a positive Poisson kernel. It is tempting to use
positivity whenever $0\in K$ and $4c(K)<1$. This fails.

Put
$$
 a=(-3+4i)/5,\qquad b=(1+i\sqrt{255})/16,\qquad r=1/8,\qquad
 H_\gamma(v)=v/(1-\gamma v)^2.
$$
For each unimodular $\gamma$ the image of the unit disk under the
univalent $H_\gamma$ is the plane with a radial slit starting at
$-1/(4\gamma)$ and going out to infinity. Thus
$$
 f=2 H_b\circ H_a^{-1}\circ(H_a/2)
$$
is normalized univalent. Indeed halving the slit domain takes it
into itself. Let $h=H_a(r)$ and $\zeta=H_a^{-1}(2h)$, which exists
since $2ah$ is nonreal. Then $f(\zeta)=2H_b(r)$ has modulus $1/4$,
using $|1-br|^2=1$.

The exterior map $\Phi(w)=1/(4f(1/w))=w/4+O(1)$ omits a compact
continuum $K$ containing 0 with $4c(K)=1$. The point
$z=1/(4f(\zeta))$ on the unit circle is in the exterior domain.
Differentiating the Green function gives
$M(z)=f(\zeta)/(\zeta f'(\zeta))$. Using
$(vH_\gamma'(v)/H_\gamma(v))^2=1+4\gamma H_\gamma(v)$ yields
$$
 M(z)^2
 =\left(\frac{1-br}{1+br}\right)^2
      \frac{1+4a h}{1+8a h}
 =\left(\frac{619}{726}-\frac{7i\sqrt{255}}{242}\right)
      \frac{6481-4480i}{7281}.
$$
Its real part is
$$
 \frac{4011739}{5286006}-\frac{15680\sqrt{255}}{881001}<\frac12
$$
already by $\sqrt{255}>15$. Dilate $K$ by a factor just below 1
about the origin. It now lies strictly in the unit disk by the
diameter bound, and the inequality at $z$ persists by continuity,
since the new $M(z)$ equals the original function evaluated at the
point divided by the dilation factor.

This is a counterexample only to the pointwise sign shortcut. The
average of the absolute value is the quantity needed in the capacity
argument.
