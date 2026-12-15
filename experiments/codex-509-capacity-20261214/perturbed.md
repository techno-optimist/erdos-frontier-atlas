# Perturbing the vertices on the circle

Use the [regular-polygon comparison](polygon.md) with the same \(m,d,D\).
Replace each anchor \(a_i\) by \(b_i=a_i e^{\sqrt{-1}\theta_i}\), where
\(|\theta_i|\le\epsilon/m,\ 0\le\epsilon\le1/2\). If \(K\) contains a
continuum of capacity at least \(D/4\) through each \(b_i\), then
\[
 c(K)^m\ge\frac{1-(1-D)^m}{4}
 \exp\left(-\frac8{27}\epsilon^2-\frac45\epsilon mD\right).        \tag{1}
\]
For example, if \(m\ge4\), the unit disk covers any such \(K\) contained
in it with radius at most \(2c(K)\) as soon as \(D=7\cdot2^{-m}/m\) is available.
Indeed \(mD\le7/16\) and \(d\ge4/m\), so \(D\le d/6\). The ratio
\((1-(1-D)^m)/(4\cdot2^{-m})\) is at least
\((7/4)(1-7/32)>4/3\) by the quadratic Taylor bound, while the
exponential loss exponent is less than \(1/4<\log(4/3)\).

Use the trial measures in Sections 2–4 of the comparison, with
local variable \(X_i=1-z/b_i\). With the very same local
distributions, replacing \(b_i\) by \(a_i\) rotates the individual
pieces, preserves self energies and gives the bound for regular
vertices. It remains to estimate the change in the ordered cross
pairs, with weights \(1/m^2\).

Write \(d_{ij}=|a_i-a_j|\), \(h=\theta_j-\theta_i\), and
\(S=\sum_{j\ne i}d_{ij}^{-2}=(m^2-1)/12\). As \(|h|\le1/m\le d_{ij}/4\),
the distances along the angular perturbation stay at least
\(3d_{ij}/4\). The second derivative of \(\log|1-e^{\sqrt{-1}t}|\)
is \(-1/|1-e^{\sqrt{-1}t}|^2\). The linear changes in the sum of
log distances cancel by reflection about each vertex. Thus the
total loss from the log distances is at most
\[
 \frac{8}{9}\frac{4\epsilon^2}{m^2}\frac Sm
 \le\frac{8\epsilon^2}{27m}.
\]

For the remaining logarithm put \(A_{ij}=a_i/(a_i-a_j)\),
\(B_{ij}=b_i/(b_i-b_j)\). Direct subtraction gives
\(|B_{ij}-A_{ij}|\le4|h|/(3d_{ij}^2)\).
Both \(A_{ij}X_i+A_{ji}X_j\) and its counterpart with \(B\)
have modulus at most \(8D/(3d)\le4/9\). On this disk
\(\log|1-z|\) has gradient norm at most \(9/5\). The loss is
therefore at most
\[
 \frac95\cdot2D\cdot\frac43\cdot\frac{2\epsilon}m\cdot\frac Sm
 \le\frac45 D\epsilon.
\]
Adding both losses and multiplying by \(m\) gives (1).
