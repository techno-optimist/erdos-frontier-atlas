# The Taylor coefficients at the leading zero

Let \(Z(q)=-z_1(q)\), where \(z_1\) is the unique simple least zero proved in [the winding argument](winding.md). Thus \(Z\) is holomorphic in the open unit disk, \(Z(0)=1\), and \(Z\) has real Taylor coefficients by conjugation. Put \(c=2^{-1/3}a_1\), with \(a_1>0\) the first Airy zero in absolute value.

## 1. A bound in every degree

Set \(A(q)=Z(q)-1/(e(1-q))\). At each point of \(|q|=1\) except 1 the [two](exterior.md) [certificates](arc.md) give
\[
 \Re A(q) > 2/3-1/(2e).
\]
By [the uniform Airy expansion](edge.md), for \(\epsilon=-\log q\to0\) with \(\Re\epsilon\ge0\),
\[
 A(q)=c\,\epsilon^{-1/3}/e+O(1).
\]
The real part tends uniformly to positive infinity, including tangential approaches. The minimum principle (delete a small disk at 1) gives the same lower bound throughout the disk. This also gives \(\Re Z>2/3\) since \(\Re(1-q)^{-1}>1/2\) inside.

For \(n\ge1\), integrate the nonnegative harmonic function \(\Re A-2/3+1/(2e)\) against \(e^{-in\theta}\) on \(|q|=r\), bound the result by its mean and let \(r\uparrow1\). This is the Carathéodory coefficient inequality. We obtain
\[
 |[q^n]A|\le 2(1-1/e-2/3+1/(2e))=2/3-1/e.
\]
Consequently
\[
 \boxed{\quad 0<2/e-2/3\ \le [q^n]Z\le2/3 \quad(n\ge1).\quad}
\]
The sign belongs to the **negative of the zero**, with constant term \(+1\).

## 2. The coefficient asymptotics

Use the holomorphic logarithm with \(\log Z(0)=0\). We obtain
\[
 \begin{aligned}
 [q^n]Z&=\frac1e+\frac{c}{e\,\Gamma(1/3)}n^{-2/3}+O(n^{-1}),\\
 [q^n]\log Z&=\frac1n+\frac{c}{\Gamma(-2/3)}n^{-5/3}+O(n^{-2}),\\
 [q^n](1/Z)&=-\frac{ec}{\Gamma(-5/3)}n^{-8/3}+O(n^{-3}).
 \end{aligned}
 \tag{1}
\]
In particular the reciprocal coefficients are eventually negative. This argument by itself gives no explicit threshold for their sign.

Here are details concerning smoothness. Away from 1 the defining series and each of its fixed derivatives converge uniformly on compact \(z\)-sets up to the circle. The simple least zero therefore has smooth boundary values there. At 1 write \(s=\epsilon^{1/3}\). On the two fixed \(v\)-rays of the normalized Airy integral (4) in [the edge proof](edge.md), put \(p=i2^{1/3}s v\) and \(\varphi_j(p)=\sum_{k\ge0}p^k/(k+j)!\). The exponent after subtracting the saddle value is exactly
\[
 G= -\frac{p^3}{s^3}\varphi_3(p)
       -2^{-1/3}\lambda\,\frac{p}{s}\varphi_1(p).
\]
The quotients here have removable singularities. For \(|\arg s|\le\pi/6\) we have \(\Re p\le0\), so all fixed derivatives of \(\varphi_j\) are bounded by their integral representations. Every fixed mixed derivative of \(G\) in \(s,\lambda\) therefore has polynomial growth in \(|v|\), uniformly for \(\lambda\) in compact sets. For negative \(\arg\epsilon\) reflect the two rays by \(v\mapsto-\bar v\) to use the same bounds as for positive argument. The estimates around (3) and (4) give an integrable majorant, even after any fixed polynomial factor. In detail, for \(|t+i|\le1\) use \(e^{-c_1|v|^3+C|v|}\), and for \(|t+i|\ge1\) use \(e^{-c_2|v|/|s|^2}\) for sufficiently small \(|s|\). Thus derivatives of all fixed orders of the normalized integral extend continuously to the closed sector including \(s=0\).

The simple Airy zero gives this same property for the nearby \(\lambda_1(s)\), for instance by taking the first moment of the logarithmic derivative in \(\lambda\) on a fixed small circle around \(a_1\). Hence finite Taylor expansions in \(s\) have differentiated bounds of any fixed order by taking enough terms. In particular, with \(x=1-q\),
\[
 Z=\frac1{e x}\big(1+c x^{2/3}+d x+O(x^{4/3})\big)
\]
for a real constant \(d\), where up to each fixed derivative order \(k\) the remainder after differentiation is \(O(|x|^{4/3-k})\). See also [the next Airy term](correction.md).

Subtract from \(Z\) the terms \(1/(ex)+(c/e)x^{-1/3}\), from \(\log Z\) the terms \(-\log x+c x^{2/3}\), and from \(1/Z\) the term \(-ec x^{5/3}\). The respective remainders consist locally of polynomials plus terms of orders \(1/3,4/3,7/3\) with the stated derivative control. On the unit circle their first, second and third angular derivatives, respectively, are integrable, bounded near 1 by a constant times \(1+|\theta|^{-2/3}\). The lower derivatives match across 1 by the polynomial terms. Integration by parts in the boundary Fourier integrals bounds the three coefficient errors by \(O(n^{-1}),O(n^{-2}),O(n^{-3})\). Finally use
\[
 [q^n](1-q)^\alpha
 =\frac{\Gamma(n-\alpha)}{\Gamma(-\alpha)\Gamma(n+1)}
 \sim n^{-1-\alpha}/\Gamma(-\alpha)
\]
with relative error \(O(1/n)\) for the nonintegral exponents. This proves (1).
