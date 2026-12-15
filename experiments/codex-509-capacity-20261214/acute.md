# A common choice of rays for two paired partitions

Assume the [ray test](endpoint.md) normalization, including local minimality and an active global covering disk. Suppose the global support is an acute triangle \(A,B,C\) on the unit circle, one point per component. The angles at these vertices are \(\alpha,\beta,\gamma\). Use the same letters for the component names. If the separate three-disk partition is inactive, then
\[
                          2c(K)\ge H(K).
\]
More generally all two-disk partitions can be handled by one common weighted sum of two rays, leaving just the three-disk contribution to check under those weights.

By [the strict triangle inequality for costs](weights.md), after renaming, the only possible active two-disk partitions are \(AB|C\) and \(A|BC\). Use the ray through \(A\) with weight \((\cos\alpha)^{3/2}\) and the ray through \(C\) with weight \((\cos\gamma)^{3/2}\). The variational identity is the same on both rays, so it suffices to prove the weighted sum of the scalar tests nonpositive for each partition separately. The global disk satisfies each test by the Schwarz estimate. We check \(AB|C\), with the other case following by interchanging \(A,C\).

## Comparing the gain and loss

Let the radius at \(C\) be \(c\), and the radius for \(AB\) be \(1-c\). Set
\[
 h=\sin\gamma,\quad p=\sin^2\beta,\quad
 \kappa=\frac{\cos\alpha\cos\beta}{\cos\gamma}.
\]
Thus \(0<c\le1-h<p\), since \(|A-B|=2h\) and \(\cos\beta<h\). Write
\[
 F(r)=2\int_0^1\frac{r(1-r)}{r+(1-r)t^2}dt.
\]
For a real interval \([1-2(l+r),1-2l]\) the radius times its scalar test equals \(F(l+r)-F(l)\), for \(l\ge0\). This follows by telescoping the rational kernels or direct substitution. We use \(F(0)=F(1)=0\). By [the two-contact bound and reduction](harmonic.md), each endpoint disk of radius \(r\) contributes at most \(F(r)\) on its own ray.

At \(A\) the center of the disk at \(C\) projects to at most \(\cos(2\beta)+c\), so its Schwarz upper comparison interval has gap parameter \(l=p-c\). Thus the sum on this ray is at most
\[
 D(c)=F(1-c)+F(p)-F(p-c).
\]
At \(C\) the center \(d\) of the paired disk projects to at most \(-c-2c\kappa\). Indeed \(d\) projects to at least \(c\) along both \(A\) and \(B\), and the barycentric weight of \(C\) at the origin is
\(\lambda_C=\sin(2\gamma)/(\sin(2\alpha)+\sin(2\beta)+\sin(2\gamma))=\cos\gamma/(2\sin\alpha\sin\beta)\). Hence the projection is at most \(-c(1-\lambda_C)/\lambda_C\), as desired. The Schwarz interval has gap parameter \(l=c+c\kappa\), so the sum on this ray is at most \(-S(c)\), where
\[
 S(c)=F(c+c\kappa)-F(c)-F(1+c\kappa).
\]

For \(r>0\),
\[
 g(r)=-F''(r)=4\int_0^1\frac{t^2}{(t^2+(1-t^2)r)^3}dt
   =\frac2{r^{3/2}}\int_0^\infty\frac{\sqrt z\sqrt{1+rz}}{(1+z)^3}dz,
\]
by \(t^2/(1-t^2)=rz\). Thus \(g\) is positive decreasing and \(r^{3/2}g(r)\) increases, with values \(\pi/4,\pi/(2\sqrt2),4/3\) at \(0,1/2,1\) respectively. The middle value also follows from \(F(r)=2\sqrt{r(1-r)}\arccos\sqrt r\) on \((0,1)\).

We have
\[
 \frac{D(c)}c=\int_0^1\int_{p-ct}^{1-ct}g(x)\,dx\,dt,
 \qquad
 \frac{S(c)}c=\int_0^\kappa\int_c^1 g(x+ct)\,dx\,dt.
\]
Consequently \(D(c)/S(c)\) increases in \(c\), and we can take \(c=1-h\). Let \(D_0,S_0\) be the corresponding expressions using \(\sqrt r-r\) in place of \(F(r)\), so the model curvature is \(1/(4r^{3/2})\). Then
\[
 \frac{D(c)}{S(c)}\le
 \frac{D_0(c)}{S_0(c)}
 \begin{cases}
   (4/3)/(\pi/(2\sqrt2)),&h\le1/2,\\
   (4/3)/(\pi/4),&h>1/2.
 \end{cases}
\]
Here the numerator argument of \(g\) never exceeds 1, and the denominator argument is at least \(c\). It remains to check
\[
 Q=\left(\frac{\cos\alpha}{\cos\gamma}\right)^{3/2}
          \frac{D_0(c)}{S_0(c)}
 \le\begin{cases}4/5,&h\le1/2,\\9/16,&h>1/2.\end{cases}        \tag{1}
\]
Either bound gives a weighted ratio strictly less than one and proves the stated comparison.

## Exact algebraic check of (1)

Write
\[
 t=\cos\beta/h,\quad B=\sin\beta=\sqrt{1-h^2t^2},\quad
 u=\cos\gamma/B=\sqrt{1-h^2}/B,\quad
 v=\cos\alpha/B=h(1-tu),\quad k=\sin\alpha=u+vht.
\]
Here \(0<t,h,u<1\). Put
\[
 a=c/B^2=u^2/(1+h),\quad
 f=(c+c\kappa)/B^2=uk/(1+h),\quad
 W=\sqrt{1+c\kappa}=\sqrt{1+B^2uvht/(1+h)}.
\]
Rationalizing the square-root differences gives
\[
 \frac{B D_0}c=\frac1{1+\sqrt{1-a}}-\frac B{1+\sqrt h},
 \qquad
 \frac{B S_0}{c\kappa}=\frac1{\sqrt a+\sqrt f}-\frac B{1+W}.
\]
Rationalize the two subtractions once more, using
\(1-B^2=h^2t^2,\ h-B^2(1-a)=h^2t^2,\ 1-B^2 a=W^2-B^2 f=h\). This gives a formula bounded up to the degenerate corners,
\[
 Q=t\sqrt{1-tu}\frac{\sqrt u+\sqrt k}{\sqrt{1+h}}
      \frac{1+W}{(1+\sqrt h)(1+\sqrt{1-a})}
      \frac{\sqrt h/(1+B)+1/(1+\sqrt{1-ht^2})}
           {1/(1+\sqrt{1-h})+1/(W+B\sqrt f)} .
\]
The short [acute_verify.py](acute_verify.py) verifies (1) by bounding each nonnegative factor with rational endpoint arithmetic on boxes in \((h,t,u)\). It starts with the unit cube and intersects the \(u\) interval with the bounds from its formula, decreasing in \(h\) and increasing in \(t\). It splits boxes whose upper bounds are too large and checks all resulting boxes. Square roots are rounded down or up at precision \(2^{-30}\) by integer square root. It uses 358 accepted boxes of depth at most 19. Running \(\texttt{python3 -IB acute\_verify.py}\) requires no external libraries.
