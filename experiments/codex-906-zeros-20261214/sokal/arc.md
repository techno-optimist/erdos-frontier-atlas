# A uniform certificate for the small arc at 1

This note uses the notation of edge.md. Put
\[
 H=15/32,\qquad m=5/4,\qquad
 q=e^{-ih^3},\quad u=-i h^3 e^{1+ih^3/2} z,\quad 0<h\le H.
\]
We show that \(E_q\) has exactly one zero, counted with multiplicity, in
\[
 |u|<\exp(mh^2).
 \tag{A}
\]
There is no zero on this circle. On the subarc \(0<h\le13/32\) we also show \(\Re(-z_1)>2/3\). Complex conjugation handles the opposite arc.

It suffices for (A) to exclude zeros on the indicated circle. Indeed the zero count in (A) is then constant in \(h\) by local uniform continuity and the argument principle. By (1) of edge.md, the limiting values of \(\log|u|/h^2\) for the first two zeros are \(2^{-4/3}a_1\) and \(2^{-4/3}a_2\). They straddle \(m\), since \(a_1<3\) and \(a_2>4\), as in [DLMF Table 9.9.1](https://dlmf.nist.gov/9.9.v). The count therefore equals one.

The phase in (2) of edge.md is \(\Phi(t)=t^2/2+u e^{it-1}\). For the boundary parameter \(\epsilon=i h^3\), the integral of \(e^{i\Phi(t)/h^3}\) is taken on the deformed paths below. All paths start horizontally at the left at strictly negative imaginary part and end along a ray at angle \(\pi/4\) to the right. This follows by first deforming for \(\epsilon=\delta+i h^3,\ \delta>0\), keeping \(u\) fixed, then letting \(\delta\downarrow0\). The Gaussian gives at least exponential decay at the left end and quadratic exponential decay at the right, uniformly as \(\delta\downarrow0\) for each fixed \(h\). The remaining exponential factor is bounded on each path.

## 1. A Gaussian estimate away from the short central arc

Write \(\sigma=\log|u|\). We first exclude zeros whenever \(0\le\sigma\le mh^2\) and there is a saddle \(t_0=-iw\) with
\[
 w e^{1-w}=u,\qquad \Re w=1-a h,\qquad a\ge5/2.
 \tag{B}
\]
Then \(D=-\log|w|=a h-\sigma>0\). As in Section 2 of edge.md, follow the diagonal through \(t_0\) at angle \(\pi/4\), bending to a horizontal incoming ray at \(t_0-(1+i)D\).

Remove the nonzero saddle factor and use \(t=t_0+e^{i\pi/4}hx/\sqrt a\). Divide the resulting integral by \(e^{i\pi/4}h/\sqrt a\). The diagonal ranges over \(x\ge-\sqrt{2a}D/h\). Compare its integrand with
\[
 e^{-(1-w)x^2/(2a h)}.
\]
Their exponents differ by at most \(p|x|^3\), \(p=1/(6a^{3/2})\), because the absolute third derivative of \(\Phi\) on this segment is bounded by 1. Put \(X=\sqrt{2a}(a-mh)\). On \([-X,X]\) both real parts are at most \(-b x^2\) with \(b=1/2-pX>0.264\). The integrated error is bounded by \(p/b^2<0.61\), using the straight segment between the two exponents.

At either endpoint the negative real part of the true exponent is at least \(G=bX^2\), and its outward slope is at least \(X-3pX^2>0.29 X\). This negative real part is convex along the diagonal, as in edge.md. We have \(X>4.27\) and
\[
 G=a^3 t^2(1-\sqrt{2}\,t/3)>0.37a^3,
 \qquad t=1-mh/a\in[49/64,1].
\]
Consequently the combined diagonal tails and omitted Gaussian tails have absolute integral at most
\(2e^{-G}/(0.29 X)+2e^{-X^2/2}/X<0.01\).

For horizontal distance \(l\) to the left from the bend, the increment of \(\Im\Phi\) is bounded below by
\((1-\sigma)l-2|\sin(l/2)|\), since \(|u e^{it-1}|=1\) there. Substituting \(l=hs\), the absolute contribution in the same normalization is at most
\[
 \sqrt a\,e^{-G}\int_0^\infty
 \exp\left(ms-\frac{s-2|\sin(hs/2)|/h}{h^2}\right)ds .
\]
For \(v=hs/2\le8/5\) we have \(1-\sin(v)/v\ge v^2/7\) by Taylor's formula. The exponent is then at most \(ms-s^3/28\), less than 3 everywhere and at most \(-s/2\) for \(s\ge7\). For \(v\ge8/5\) it is bounded by \((m-3/(8H^2))s<-0.45s\). The integral is less than 145. Since \(\sqrt a\,e^{-0.37a^3}<0.005\), this contribution is less than \(0.725\).

The full Gaussian integral has modulus \(\sqrt{2\pi a h/|1-w|}>2\). Indeed
\[
 (\Im w)^2=e^{-2D}-(1-ah)^2\le (a^2+2m)h^2
\]
by \(e^{-2D}\le1-2D+2D^2\), giving \(|1-w|^2/(ah)^2\le 2+2m/a^2\le2.4\). The sum of the errors is less than 2. This proves exclusion under (B).

For \(|u|<1\) the following elementary bound suffices. On every zero-free centered disk let \(g=E'_q/E_q\). There
\[
 g(z)=\exp\left(-\int_{qz}^z g(t)\,dt\right).
\]
Starting at \(g(0)=1\), the maximum of \(|g|\) cannot first reach \(e\) at radius \(r<1/(e|1-q|)\), since there \(|g|\le \exp(r|1-q|e)<e\). A first zero would give a pole, so \(|z|<1/(e|1-q|)\) is zero-free. Use \(|1-q|\le h^3\).

## 2. Reaching the rest of the circle

On the circle in (A) put \(\sigma=mh^2\). Let \(A=ah\) start at \(A_0=5h/2\) and increase to the unique solution of \((1-A)e^{A-\sigma}=-1\) with \(A>1\). Write
\[
 \phi=\arccos((1-A)e^{A-\sigma}),\quad
 w=e^{\sigma-A+i\phi},\quad v=\Im w,\quad \omega=\phi-v.
\]
The initial arccosine is defined. For \(A_0\le1\) use \(1-A_0<e^{-A_0}\), and for \(A_0>1\) use \(A_0-1\le11/64<e^{-A_0}\). The argument of the arccosine decreases since its derivative is \(-A e^{A-\sigma}\). This construction supplies saddles satisfying (B) for every argument of \(u\) from \(\omega_0=\omega(A_0)\) up to \(\pi\). Conjugating \(w\) gives the opposite arguments. We need
\[
 \omega_0\le8h^2.
 \tag{C}
\]
For \(h\le1/64\), \(v\le\sqrt{8.75}h<3h\) by Section 1, hence \(\phi\le\tan\phi=v/(1-A_0)<3.13h\). Consequently \(\omega_0\le A_0\phi+\phi^3/6<8h^2\).

On \([1/64,H]\) the function `angle` in arc.cpp verifies (C) by interval subdivision. On each interval it obtains a dyadic \(v_*\ge0\) with \(v_*^2\le e^{2(\sigma-A_0)}-(1-A_0)^2\), and checks \((1-A_0)e^{A_0-\sigma}>\cos(v_*+8h^2)\). Since \(0\le v_*+8h^2\le1+8H^2<\pi\), this implies (C). Both child intervals are checked on every subdivision.

## 3. A compact integral for the central arc

We are left with \(u=e^{mh^2+iyh^2}\), \(-8\le y\le8\). Choose \(a=7/4\) on \([-8,-1]\) and \(a=0\) on \([-1,8]\). This \(a\) is a contour shift, independent of the saddle parameter in (B). Substitute \(t=-i-yh^2+i a h+h x\), with \(x\) going from negative real infinity to 0 and then to infinity along \(1+i\). Remove the nonzero exponential value at the vertex and the common differential factor \(h\). What remains is
\[
 I(h,y)=\int e^{P(h,x)-iyx}\,dx,\qquad
 P=\frac{i x^2}{2h}+\frac{(1-ah)x}{h^2}
       +\frac{iW}{h^3}\left(e^{ihx}-1\right),\qquad W=e^{-ah+mh^2}.
 \tag{D}
\]
Use \(U=(W-1+ah)/h^2,\ V=(1-W)/h\), and \(\varphi_k(z)=\sum_{j\ge0}z^j/(k+j)!\), \(k\ge1\). The following forms remove all singularities at \(h=0\),
\[
 P=-Ux+iVx^2/2+W x^3\varphi_3(ihx),\quad
 P_x=-U+iVx+W x^2\varphi_2(ihx),\quad
 P_{xx}=iV+W x\varphi_1(ihx).
\]
Also \(P_{xxx}=W e^{ihx}\).

### Tail bounds

Parameterize the incoming and outgoing rays by \(x=-s\) and \(x=(1+i)s\), \(s\ge0\), with Jacobians \(1,1+i\) after reversing the first integration. The sum of absolute tails beyond \(s=12\), including the Jacobians, is less than \(1/32\).

For the incoming tail the real exponent is
\[
 -(1-ah)s/h^2+W\sin(hs)/h^3.
\]
For \(2/5\le h\le H\) and \(a=7/4\) use \(W\le e^{-1/2}<0.607\) and \((1-ah)12h\ge(1-aH)12H>1.01\). This gives a bound by the linear function of slope \(-(1-aH)/H^2<-0.81\) with value \(-0.403/H^3<-3.9\) at 12. For \(1/5\le h\le2/5\) and \(a=7/4\), use \(W\le1\), \((1-ah)12h\ge1.44\), and slope at most \(-1.8\) for the linear majorant. For \(1/5\le h\le H,\ a=0\), use \(W\le1.4\), \(12h\ge2.4\), and slope at most \(-4\).

For \(h\le1/5\), where \(hs\ge2\), the same linear bound from replacing sine by 1 starts below \(-0.3/h^3\) at \(s=2/h\). Indeed \(W\le1\) if \(a=7/4\), and \(W\le1.4\) when \(a=0\). The slope is at most \(-16\). Where \(hs\le2\), \(\sin v\le v-2v^3/15\) for \(v=hs\) gives a bound \(Us-2Ws^3/15\le-7s\), since \(U\le3\) by the second derivative bound below and \(W\ge0.7\).

For the outgoing tail the real exponent is
\[
 -s^2/h+(1-ah)s/h^2-W e^{-hs}\sin(hs)/h^3+ys .
\]
For \(hs\ge2\) it is at most \((-1+1/2+1.4 e^{-2}/4)s^2/h+8s<-3s\). For \(v=hs\in[0,2]\), \(e^{-v}\sin v\ge v-v^2+v^3/5\). To check this, for \(v\le3/2\) multiply the cubic Taylor lower bounds for both factors. Their product is \(v-v^2+v^3(1/3-v^2(3-v)/36)\). For \(3/2\le v\le2\) the proposed lower bound is negative. Thus the real exponent is at most
\[
 -Us+(W-1)s^2/h-W s^3/5+8s<-3s,
\]
using \(h\le1/6,\ 0\le U,\ W\ge0.7,\ W-1\le 2h^2\). Integrating these estimates proves the tail bound.

### Finite interval calculation

The code uses 128 equal closed intervals of \(h\) on \([0,H]\) and 256 of \(y\) on \([-8,8]\). Write \((h_0,y_0)\) for a cell center and \(d_h,d_y\) for its half-widths. At each center use composite Simpson quadrature for \(s\in[0,12]\), panel half-width \(1/32\). Let \(S,S_h,S_y\) be its value and first derivatives. All derivatives in this paragraph are taken after the shift in (D). On a cell, arc.cpp tests
\[
 |S|> d_h |S_h|+d_y |S_y|+E_{\rm par}+E_{\rm quad}+1/32.
 \tag{E}
\]
A lower bound on the left is the larger of the distances of the two coordinate intervals from 0. Here are the details of the two errors.

For real \(0\le h\le H\), \(|W^{(j)}|\) for \(j=0,1,2,3,4\) are bounded respectively by \(1.5,2,6,20,76\). These follow by differentiating \(e^{mh^2-ah}\) with \(|2mh-a|\le7/4,\ W\le1\) for the shifted path and \(|2mh|\le5/4,\ W\le1.4\) for the unshifted path. Use
\[
 U=\int_0^1(1-t)W''(th)\,dt,\quad
 V=-\int_0^1 W'(th)\,dt,\quad
 |\varphi_k^{(j)}(z)|\le j!/(k+j)!\quad(\Re z\le0),
\]
where the last bound follows by integrating \(t^j(1-t)^{k-1} e^{tz}/(k-1)!\). With \(r\ge |x|\), it follows that
\[
 \begin{aligned}
 |P_{hh}|&\le M_{hh}=7r+4r^2+r^3+(11/64)r^4+r^5/32,\\
 |P_{hx}|&\le M_{hx}=4+3r+r^2+r^3/4,\\
 |P_{hxx}|&\le M_{hxx}=3+2r+3r^2/4.
 \end{aligned}
\]

At each Simpson node put \(Q=P-iyx\), \(b=M_{hh}d_h^2/2,\ e=|P_h(h_0,x)|d_h+r d_y+b\). Throughout the parameter cell the change of exponent is bounded by \(e\). The error after the linear terms of the integrand is bounded by
\[
 \exp(\Re Q_0)\left(b+e^2\exp(e)/2\right),
\]
where subscript 0 denotes evaluation at the parameter center. Summing with the Simpson weights and absolute Jacobians gives \(E_{\rm par}\).

On a Simpson panel set \(l=|dx/ds|/32\). Use the following bounds at its midpoint, with all quantities on the right evaluated at the midpoint and parameter center,
\[
 m_2=|P_{xx}|+M_{hxx}d_h+1.5 l,\qquad
 m_1=|Q_x|+M_{hx}d_h+d_y+m_2 l .
\]
These bound \(|Q_{xx}|,|Q_x|\) throughout both panel and parameter cell since \(|Q_{xxx}|\le1.5\). Also \(|Q_{xxxx}|\le1\). The fourth derivative bound for the exponential and the one-panel Simpson error formula give a contribution to \(E_{\rm quad}\) of at most
\[
 \frac{l^5}{90}\exp(\Re Q_0+e+l m_1)
 (m_1^4+6m_1^2m_2+3m_2^2+6m_1+1).
\]
The real Simpson bound applies to the complex integral by projecting onto the direction of the error.

### Arithmetic and replay

Compile arc.cpp with IEEE binary64, ordinary rounding to nearest, no contraction or fast-math optimizations. For example run the following commands in the folder containing this note.

    c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off arc.cpp -o arc
    ./arc

Each real operation is enclosed with a relative expansion \(2^{-49}\) and absolute expansion \(10^{-100}\), sufficient also for subnormals. Complex moduli are bounded above by the larger absolute component plus \(27/64\) of the smaller, with outward expansion. The dyadic parameter centers, offsets and quadrature grid are exact. The program checks for overflow, invalid operations and division by zero.

No transcendental library routine is needed. Complex exponentials are computed by scaling the argument down by \(2^{12}\) to modulus at most 1, taking 24 Taylor terms beyond the constant with component error \(10^{-23}\), then repeated squaring. If the real part is below \(-140\), a bound \(10^{-60}\) suffices in both components. For the nonnegative real exponents used only in upper bounds, the code uses \(e^v\le(1+v/64+(v/64)^2)^{64}\) for \(0\le v\le64\).

The Taylor coefficients \(c_j\) of \(W\) satisfy \(jc_j=-ac_{j-1}+2mc_{j-2}\). For \(W,U,V\) the code truncates at \(c_{48}\), shifting coefficients for the divided differences and also evaluating first derivatives. Cauchy's bound \(|c_j|\le5000/2^j\) from \(|h|=2\) gives tail errors below \(10^{-18}\) for all these evaluations on \(|h|\le1/2\). For \(\varphi_k,\ 1\le k\le3\), and \(\varphi_3'\), summing through power 64 at \(|z|\le9\) leaves an error below \(10^{-25}\) by the factorial series.

The run used 7,020 terminal angle intervals and passed (E) on all 32,768 cells. The largest ratio of the error bound to the lower bound was below \(0.542\). Thus (D) is nonzero on the central arc. Together with Sections 1 and 2 this proves the small-arc claim.

## 4. A real-part bound for the least zero

For \(0<h\le H_1=13/32\), we also prove
\[
 \Re(-z_1)>2/3.
 \tag{F}
\]
For the distinguished zero the preceding arguments give \(1\le|u|<\exp(5h^2/4)\). At its own radius, repeat the angular construction of Section 2 with \(\sigma=\log|u|\in[0,5h^2/4]\). Condition (B) still applies. At \(A_0=5h/2\le65/64\), the initial argument of the arccosine is at least \(-e^{65/64}/64\). Thus \(\omega_0\le\phi_0<1.7\), so the zero satisfies \(|\arg u|<1.7\).

We exclude the radius
\[
 u=\exp\big((m+i)h^2\big),\qquad 0\le m\le5/4.
\]
Here \(m\) is variable. Equation (D) applies with \(y=1,\ a=0\). All the preceding tail and derivative bounds for this path hold uniformly also when \(m\) decreases. The `radial` check in arc.cpp uses 32 equal intervals for \(h\in[0,H_1]\), 16 for \(m\in[0,5/4]\), with \(d_y=0\). To account for the additional half-width \(d_m\), differentiate (D),
\[
 P_m=iW(e^{ihx}-1)/h,\qquad P_{mx}=-W e^{ihx},\qquad P_{mxx}=-ihW e^{ihx}.
\]
Their absolute values are bounded by \(1.5r,1.5,0.75\), respectively. The code increases \(b\) by \(1.5r\,d_m\) before forming \(e\), so that the entire variation in \(m\) is charged to \(E_{\rm par}\). In the Simpson estimate it increases \(m_2\) by \(0.75d_m\) and uses this enlarged value in \(m_1\), additionally increasing \(m_1\) by \(1.5d_m\). The test (E) passes on all 512 cells, with maximum ratio below \(0.223\).

By (1) of edge.md, \(\arg u/h^2\to(\sqrt3/2)2^{-1/3}a_1>1\) as \(h\downarrow0\). Continuity and the excluded radius imply \(h^2<\arg u<1.7\). Hence
\[
 \Re(-z_1)=\frac{|u|}{e h^3}\sin(\arg u-h^3/2)
 \ge\frac{1}{e h^3}\sin(h^2-h^3/2)
 \ge\frac{1-H_1/2}{e H_1}(1-H_1^4/6)>2/3 .
\]
The first inequality holds since the lower angle is between 0 and \(H_1^2\), and the upper angle is below \(1.7<\pi-H_1^2\). This proves (F).
