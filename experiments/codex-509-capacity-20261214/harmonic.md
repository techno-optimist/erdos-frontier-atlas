# A two-point reduction for triangles at an endpoint

Let \(w_j=d+r Z_j\) be the three selected vertices of a supporting acute triangle in the [ray test](endpoint.md). Thus \(|Z_j|=1\) and the contact probabilities satisfy \(\sum\lambda_j Z_j=0\). Assume all contacts lie in the closed unit disk. Set \(L=\max(r,|1-d|)\). Put \(\mu_i=1-2\lambda_i\), nonnegative by the triangle inequality with sum one. For each \(i\) let \(j,k\) be the other two indices. Then
\[
 q_D(t)=\sum_i\frac{\mu_i}{(t-w_j)(t-w_k)},\qquad
 \sum_i\frac{\mu_i}{R_i}\le\frac1L,
 \qquad R_i=\frac{|1-w_j|+|1-w_k|}{2}.                          \tag{1}
\]
For the first identity put the right side over a common denominator. Its numerator is \(t-\sum_i w_i+2d\). The contact sum \(\sum_i\lambda_i/(t-w_i)\) has numerator \((t-d)(t-\sum_i w_i+2d)\) over the same denominator, since it vanishes at \(d\) by \(1/Z_i=\overline{Z_i}\), and its leading two coefficients are fixed by the mean.

To prove the inequality write
\[
 x_i=|1-w_i|/L,\qquad \rho=\min(r,|1-d|)/L,\qquad x_i=1+\rho s_i
\]
with \(|s_i|\le1\). We have \(\sum_i\lambda_i x_i^2=1+\rho^2\). Upon multiplying the desired inequality by \(L\prod_{i<j}(x_i+x_j)\), its right minus left is
\[
 \prod_{i<j}(x_i+x_j)
   -2\left(\sum_{i<j}x_i x_j+\sum_i x_i^2-2(1+\rho^2)\right)
 =4\rho^2\left(1+\sum_{i<j}s_i s_j\right)
        +\rho^3\prod_{i<j}(s_i+s_j).
\]
The factor \(1+\sum_{i<j}s_i s_j\) is nonnegative and the absolute value of the last product is at most twice this factor. Indeed choose two sums sharing a sign. Their product is \(\sum_{i<j}s_i s_j+s_\ell^2\) where \(\ell\) is their common index. Use \(s_\ell^2\le1\) and the remaining sum has modulus at most two. Since \(\rho\le1\), this proves (1).

By [the two-contact comparison](focal.md), any two distinct \(a,b\) in the closed unit disk satisfy
\[
 J\left(\frac1{(t-a)(t-b)}\right)\le
 J\left(\frac1{(t-1)(t-1+2R)}\right),\qquad
 R=\frac{|1-a|+|1-b|}{2}.                                      \tag{2}
\]
The [alternate argument](twin.md) proves the same estimate. Use the integral definition also for \(R>1\). The endpoint estimate in the ray test holds for every supporting triangle, with \(L\) even in place of \(r\). Indeed the radial kernel is an increasing concave function of \(1/R\), for each fixed \(t>1\). Apply convexity of \(N\), (2), and (1) in that order.

For a diameter the same conclusion follows directly by (2), since \(R\ge L\) by the triangle inequality.

Consequently the proposition of [the ray test](endpoint.md) holds without any restriction on the individual disk supports, for up to three components, provided the common one-disk partition is active with a supporting diameter. The same removal applies in the acute triangle version of Section 5 under its ordering hypothesis. The arguments only need the enclosing unit disk for the contacts in the last disk of the ordering.
