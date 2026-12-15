# From the boundary certificate to the least zero in the disk

Suppose the small and exterior arc certificates have shown that on \(|q|=1,\ q\ne1\), the zero \(z_1(q)\) of least modulus exists, is simple and unique, and satisfies
\[
 \Re(-z_1(q))>2/3 .
\]
We explain why this suffices for Sokal's first and fifth conjectures as numbered in [Eremenko's note](https://www.math.purdue.edu/~eremenko/dvi/sokal.pdf).

For \(|q|<1\), the nonconstant entire function \(E_q\) has order zero. Indeed for \(0<|q|<1\), bounding the series by a Gaussian sum gives \(\log M(r)=O_q((1+\log r)^2)\) for \(r\ge1\), and \(E_0=1+z\). Thus \(E_q\) has a zero by Hadamard factorization. Every zero of least modulus is simple, because \(E_q'(z)=E_q(qz)\) and \(|qz|<|z|\) for nonzero \(z\).

Put \(R(q)=\min\{|z|:E_q(z)=0\}\). Locally in the disk the zeros attaining the minimum at a given parameter extend to finitely many nonvanishing holomorphic branches. Choosing a slightly larger zero-free circle and applying Rouché ensures that the minimum nearby is still taken among those branches. Consequently \(U(q)=\log R(q)\) is continuous and superharmonic, being locally the minimum of finitely many harmonic functions.

Uniqueness persists on some inner annulus \(r_0<|q|<1\). There the least zero avoids the nonnegative real axis. In fact at each boundary point other than 1 this follows by Rouché and continuity of the defining series, locally uniform in \(z\) for \(|q|\le1\). Near 1 apply the uniform estimate (1) of edge.md for \(j=1,2\), giving strict separation and \(-\epsilon z_1(q)\to e^{-1}\) with \(\Re\epsilon>0\). This prevents a nonnegative real \(z_1\) there. Compactness now gives the annulus. There the distinguished branch is holomorphic, since the local branches coincide by uniqueness.

For \(r_0<r<1\), the total mass of \(-\Delta U\) in \(|q|<r\) is
\[
 -\int_0^{2\pi}r\,\partial_r U(re^{it})\,dt
 =-2\pi\operatorname{wind}\bigl(t\mapsto z_1(re^{it}),0\bigr)
 =0.
\]
The first equality with the mass follows by Green's formula, for example by smoothing \(U\) inside a slightly larger circle. Its Laplacian is zero near the integration circle, so the whole interior mass and boundary derivative converge under smoothing. The winding identity is Cauchy–Riemann for a local logarithm of \(z_1\). The last equality follows since \(z_1\) avoids the closed nonnegative real axis on this circle.

As \(-\Delta U\) is nonnegative, \(U\) is harmonic throughout the disk. If two or more branches attain the minimum at one point, each local difference \(\log|z_j|-U\) is harmonic, nonnegative and zero there. Thus every such branch remains minimal on a neighborhood. The set of ties is open and also closed by the same local finiteness and distinctness of the simple branches. At \(q=0\) there is no tie. This proves global uniqueness. The simple local branches therefore glue to a holomorphic \(z_1\) in the whole disk.
