# Counting all zeros just beyond the Airy scale

These estimates use the normalization of [the small arc](../arc.md). For \(q=e^{-ih^3}\), \(u=-i e^{1+ih^3/2}h^3 z\), define
\[
 m_j=h^{-2}\log|u_j|,\qquad N(m)=\#\{j:m_j\le m\}.
\]
Count with multiplicities. The elementary log-derivative argument in that note gives \(m_j\ge0\).

**Claim.** For \(0<h\le1/4\) and \(m\ge5/2\),
\[
 N(m)\le 51 m^{3/2}\exp(mh^2).
 \tag{1}
\]
We will also exclude zeros on the following parts of two contours.
\[
\begin{array}{c|c|c}
 m & h & \text{excluded on }|u|=\exp(mh^2)\\ \hline
 19/10 & 0<h\le3/8 & |\arg u|\ge 6.4 m h^2\\
 5/2 & 0<h\le1/4 & |\arg u|\ge 5m h^2 .
\end{array}
\tag{2}
\]
Throughout, \(\arg u\) is principal. The uniformity in (1) is essential. Jensen at the origin alone gives an extra factor of order \(h^{-3}\) for bounded \(m\).

## 1. A quantitative saddle exclusion

Use two sets of constants,
\[
 \begin{array}{c|c|c|c}
 m& H=h\sqrt m& c& k\\ \hline
 19/10& 0<H\le13/25 & 2.1& 6.4\\
 m\ge5/2 & 0<H\le2/5&2&5 .
 \end{array}
\]
For \(0\le \sigma=\log|u|\le H^2\) suppose there is a saddle
\(w e^{1-w}=u\) with \(\Re w=1-ah,\ a\ge c\sqrt m\).
Then \(E_q(z)\ne0\).

Here are the constants in the Gaussian comparison of Section 1 of the small arc note for this wider range. We have \(D=ah-\sigma>0\), \(t=1-mh/a\), and
\[
 X=\sqrt{2a}\,a t,\quad p=1/(6a^{3/2}),\quad b=1/2-p X>0.264,
 \qquad G=b X^2=a^3t^2(1-\sqrt2 t/3).
\]
Thus \(a>2.89,\ X>5,\ G>8\). The central integrated error is \(p/b^2<0.49\). Both diagonal tails and the Gaussian tails cost less than \(2e^{-G}/(0.29 X)+2e^{-X^2/2}/X<0.001\). The full normalized Gaussian has modulus at least \(\sqrt{2\pi}(2+2m/a^2)^{-1/4}>1.98\).

The horizontal contribution is at most
\[
 \sqrt a e^{-G}
 \int_0^\infty\exp\left(ms-\frac{s-2|\sin(hs/2)|/h}{h^2}\right)ds.
\]
For \(hs/2\le8/5\) the exponent is bounded by \(ms-s^3/28\le2.04m^{3/2}\), at most \(-s/2\) for \(s\ge7\sqrt m\). For \(hs/2\ge8/5\) it is at most \((m-3/(8h^2))s\le-s/2\). The integral is at most \(7\sqrt m e^{2.04m^{3/2}}+2\). Since \(t^2(1-\sqrt2 t/3)\) increases on \([0,1]\), use \(t\ge1-0.52/2.1\) in the first row, \(t\ge0.8\) in the second. This gives \(G\ge g(a/c)^3\), with \(g=3.38,3.18\), respectively. Thus the product including \(\sqrt a e^{-G}\) is below \(0.50\). Indeed the bound decreases with \(a\ge c\sqrt m\), and after substituting \(a=c\sqrt m\) it decreases with \(m\ge1.9\) in either row. The sum of errors is smaller than the Gaussian modulus as required.

## 2. How much angle is excluded

In (2) put \(\sigma=H^2\). For (1) we will need the entire range \(0\le\sigma\le H^2\) when \(H\le0.27\) in the second row. Put \(A=ah\), \(b=1-A\) (a new use of \(b\)), \(r=e^{\sigma-A}\), and \(w=b+iv\) with \(v=\sqrt{r^2-b^2}\). As \(A\) increases from \(cH\) to the unique solution of \((1-A)e^{A-\sigma}=-1\) with \(A>1\), the argument
\[
 \omega=\arccos(b/r)-v
\]
varies continuously from \(\omega_0\) to \(\pi\). Indeed \((1-A)e^{A-\sigma}\) is decreasing and starts between \(-1\) and 1, since \(1-cH\le e^{-cH}\) and \(cH\le1.092\). Also \(\omega\ge0\), as \(r\le1\). These saddles and their conjugates cover both angles from \(\omega_0\) to \(\pi\) in absolute value.

We check \(\omega_0\le k H^2\). At \(A=cH,\ \sigma=H^2\), write \(W=r^2=e^{-2cH+2H^2}\). Direct differentiation gives
\[
 \frac{d\omega_0}{dH}=\frac{c^2 H+(c-2H)(W-b)}{\sqrt{W-b^2}},\qquad b=1-cH .
\]
For the two rows, [angle.py](angle.py) checks
\[
 4k^2 H^2(W-b^2)-[c^2 H+(c-2H)(W-b)]^2\ge0 .
\]
This expression is concave in \(W\), so it suffices to substitute the degree 11 and 12 Taylor polynomials of the exponential in its nonpositive argument, bracketing its value. After removing \(H^4\) the polynomial \(\sum_i p_i H^i\) of degree \(d\) has positive Bernstein coefficients on \([0,T]\) with \(T\) the corresponding upper limit of \(H\). The coefficients are \(\sum_{i=0}^j p_i T^i\binom ji/\binom di\) for \(0\le j\le d\), by binomial expansion. All calculations are rational. Integrate from 0, where \(\omega_0\to0\), to obtain the claim.

For \(c=2,\ H\le0.27\) we may decrease \(\sigma\) without increasing \(\omega_0\). Indeed \(b\ge e^{2H^2-4H}\) by concavity of the difference and the two endpoint values. Now \(\partial_v(\arg(b+iv)-v)=b/(b^2+v^2)-1\ge0\), and \(v\) decreases when \(\sigma\) does. This proves (2) and the needed stronger angular exclusion for (1).

## 3. A centered integral

Jensen at the origin in the \(z\)-plane with radius \(e\) times the target radius gives
\[
 N(m)\le e^{m h^2}/h^3,
 \tag{3}
\]
since \(E_q(0)=1\) and \(|E_q(z)|\le e^{|z|}\). When \(H=h\sqrt m\ge0.27\), this implies (1) as \(0.27^{-3}<51\). Otherwise every zero counted in (1) satisfies \(|\arg u|<5mh^2\) by Sections 1 and 2. Hence each gives a distinct location, preserving multiplicity, in \(|s|\le\sqrt{26}\,m\) where \(u=e^{h^2s}\) with the principal logarithm.

Substitute \(t=-i+i h^2s+h x\) into the integral with phase \(t^2/2+u e^{it-1}\). After division by nonzero factors the result is
\[
 F_h(s)=\int_\Gamma\exp(P_h(x)-sx)\,dx,\quad
 P_h(x)=\frac{i x^2}{2h}+\frac{x}{h^2}
             +\frac{i}{h^3}(e^{ihx}-1).
\]
The contour goes from the left to 0 and then out along \(1+i\). The deformation is valid for \(\Re s<h^{-2}\) since the left end has strictly negative imaginary part in the original variable. This includes \(|s|\le 8m\) since \(8H^2\le0.5832\). Here \(h<0.18\).

Write \(x=-t\) or \(x=(1+i)t,\ t\ge0\), and \(v=ht\). The following four upper bounds hold.
\[
 \begin{array}{c|c|c}
  &\text{range}&\Re P_h(x)\ \text{at most}\\ \hline
 -t &v\le2.5&-0.11t^3\\
 -t &v\ge2.5&-0.75t/h^2\\
 (1+i)t &v\le2&-0.2t^3\\
 (1+i)t &v\ge2&-0.93t/h^2
 \end{array}
\]
For the first use \(\sin v\le v-v^3/6+v^5/120\), and for the second \(\sin v/v\le1/4\) beyond 2.5. The latter follows from decrease up to \(\pi\), the sign up to 4, then \(1/v\). For the third use \(e^{-v}\sin v\ge v-v^2+v^3/5\) from the small arc proof. For the fourth use \(v-1-e^{-v}/v>0.93\) for \(v\ge2\).

Let \(a=(\Re s)_+\) and \(b=(\Im s-\Re s)_+\). In the cubic ranges maximize \(a t-0.10 t^3\) and \(b t-0.18t^3\), respectively. In the linear ranges use \(a h^2\le0.5832\) and \(b h^2\le\sqrt2\cdot0.5832\). Including the absolute Jacobians, we get
\[
 |F_h(s)|\le12\exp(1.22\,a^{3/2}+0.91\,b^{3/2}).
 \tag{4}
\]
Indeed the prefactor is at most
\(0.01^{-1/3}+h^2/0.16+\sqrt2(0.02^{-1/3}+h^2/0.10)<12\),
using \(\Gamma(4/3)\le1\) by log convexity.

Also \(|F_h(0)|>1\). Compare to \(F_0(0)=\int_\Gamma e^{x^3/6}\,dx\), whose modulus is \(\sqrt3\int_0^\infty e^{-t^3/6}\,dt\ge\sqrt3\cdot23/24\) by rotating the outgoing ray to angle \(\pi/3\) and integrating on \([0,1]\). Taylor's formula gives \(|P_h-x^3/6|\le h|x|^4/24\). In the two cubic ranges integrate the difference using the common real-part bounds in the table. The resulting error is at most
\[
 \frac{0.18}{72}\Gamma(5/3)
       \left(0.11^{-5/3}+4\sqrt2\cdot0.2^{-5/3}\right)<0.32.
\]
On each remaining range both integrands satisfy the corresponding linear bound, including the limiting cubic integrand since \(v\ge2.5\) or \(v\ge2\). Even extending those linear majorants down to zero costs at most \(2h^2(1/0.75+\sqrt2/0.93)<0.19\).

Finally apply Jensen to \(F_h\) on \(|s|=8m\) with target radius \(\sqrt{26}m\). Since the average of \((\cos\theta)_+^{3/2}\) is at most \(1/\pi\), (4) yields
\[
 N(m)\log(8/\sqrt{26})\le\log12+
  \frac{1.22+0.91\cdot2^{3/4}}{\pi}(8m)^{3/2}
 < 51m^{3/2}\log(8/\sqrt{26}).
\]
This proves (1).
