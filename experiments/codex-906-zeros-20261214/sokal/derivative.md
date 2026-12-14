# Third derivative estimate on the small arc

Let \(D=q\,\partial_q\), \(\eta=-1/z_1\), and \(H_1=13/32\). With the least zero identified in arc.md, this note proves
\[
 h^4\Re D^3\eta(e^{-ih^3})>3/4,\qquad 0<h\le H_1.
 \tag{1}
\]
Boundary derivatives coincide with angular derivatives using \(D=i(3h^2)^{-1}\partial_h\). Indeed the defining series of \(E_q(z)\) and every fixed mixed derivative extend continuously to \(|q|\le1\) locally uniformly in \(z\). The least zero on this arc is simple, so its derivatives follow by implicit differentiation.

## 1. Scaling

Put \(u=-ih^3 e^{1+ih^3/2}z=e^{h^2s}\). In the integral of arc.md take \(t=-i+h x\). Up to a nonzero factor the zero condition is
\[
 F(h,s)=\int_\Gamma \exp P(h,s,x)\,dx=0,\qquad
 P=\frac{i x^2}{2h}+\frac{x}{h^2}
   +\frac{iW}{h^3}(e^{ihx}-1),\quad W=e^{h^2s}.
\]
The path runs from negative real infinity to 0 and then to infinity along \(1+i\). Set \(\varphi_k(z)=\sum_{j\ge0}z^j/(j+k)!\), \(U=s\varphi_1(h^2s)\), \(V=-hU\), so
\[
 P=-U x+iVx^2/2+Wx^3\varphi_3(ihx).
 \tag{2}
\]
This removes the singularity at \(h=0\). In the integral, the real parameter \(h\) lies in \([0,H_1]\) and the complex variable \(s\) is restricted to
\[
 0.9<\Re s<0.95,\qquad 1.5<\Im s<1.65.
 \tag{3}
\]
The estimates below justify differentiation under the integral to order three and analyticity in \(s\). Any root so found for \(h>0\) is the least zero by (A) of arc.md, since \(|u|<\exp(5h^2/4)\).

For its branch \(s(h)\) put \(B=ih^3/2-h^2s\). Then \(\eta=i h^3 e^{1+B}\). Three applications of \(D\) give
\[
 h^4 D^3\eta=\frac{e^{1+B}}{27}
 \left(10s-10h s'-9h^2s''-h^3s'''
 +3(B')^2+h(3B'B''+(B')^3)\right).
 \tag{4}
\]
In particular no quotient by a small power of \(h\) is needed in the computation.

## 2. Certification of each root and its derivatives

The program derivative.cpp uses 1024 equal intervals of \([0,H_1]\). Write \(h_0\) for the midpoint of one such interval and \(d\) for its half-width. The cubic in the function 'guess' supplies only a candidate center \(s_0\). Its actual binary64 value is used. Set \(\rho=d/2\) and take the product of the \(h\)-interval with the complex square of coordinate half-width \(\rho\) about \(s_0\). The code verifies inclusion of this square in (3).

For the Taylor coefficients \(J_{ab}=(\partial_h^a\partial_s^b F)/(a!b!)\), \(a+b\le3\), interval bounds on the product box are obtained below. A separate enclosure of \(F(h_0,s_0)\) is computed. Let \(L\) be the midpoint of the rectangle enclosing \(J_{01}\). The code checks
\[
 |F(h_0,s_0)|+d\sup|J_{10}|+\rho\sup|J_{01}-L|<\rho |L|.
 \tag{5}
\]
Integrate first in the real parameter and then in \(s\). Rouché against \(L(s-s_0)\) on \(|s-s_0|=\rho\) gives exactly one simple root inside for each \(h\) in the interval. All bounds on the derivatives consequently apply to the required branch.

The implicit derivatives are evaluated by interval operations,
\[
 \begin{aligned}
 s'&=-J_{10}/J_{01},\\
 s''&=-2\big(J_{20}+J_{11}s'+J_{02}(s')^2\big)/J_{01},\\
 s'''&=-6\left(J_{30}+J_{21}s'+J_{12}(s')^2+J_{03}(s')^3
         +(J_{11}+2J_{02}s')s''/2\right)/J_{01}.
 \end{aligned}
\]
Insertion in (4) completes the check.

## 3. Integral bounds

Calculations with Taylor coefficients below use two formal increments, one for \(h\) and one for \(s\), discarding total degrees above three. A subscript \(ab\) denotes the coefficient of the corresponding monomial, including the factorial normalization. The ten coefficients are stored in increasing total degree, then increasing \(b\).

For \(Q=P-P_{00}\) in this truncated arithmetic, the corresponding coefficients of the integrand are exactly those of
\[
 e^{P_{00}}\left(1+Q+Q^2/2+Q^3/6\right).
 \tag{6}
\]
We use the following majorant. If \(|x|\le r,\ \Im x\ge-1/2\), then
\[
 |P_{ab}|\le
 M_{ab}(r)=r |U_{ab}|+\tfrac12 r^2 |V_{ab}|+
 \tfrac54 r^3\sum_{j=0}^{a}|W_{a-j,b}|\frac{r^j}{(3+j)!}.
 \tag{7}
\]
Indeed \(|\varphi_k^{(j)}(ihx)|/j!\le(5/4)/(k+j)!\) by its integral over \([0,1]\), since \(e^{H_1/2}<5/4\). For \(\Im x\ge0\) the factor \(5/4\) may be omitted. Denote by \(C_{ab}(r)\) the nonnegative coefficients of \(1+M+M^2/2+M^3/6\) with \(M_{00}\) set to zero. Then \(C_{ab}(r)e^{\Re P}\) bounds the corresponding integrand coefficient, and the polynomials \(C_{ab}\) have degree at most 12.

### Tails

Parameterize the two rays by \(x=-t,\ (1+i)t\) respectively, \(t\ge0\), reversing the incoming integration. On both rays
\[
 \Re P\le-4t\quad(t\ge12).
\]
Here are details to check this estimate. Write \(p=\Re W,\ b=\Im W\), \(v=ht\). By (3), \(|W|\le1.2,\ p\ge0.96,\ |p-1|\le2h^2,\ 0\le b\le2h^2\le0.331\). On the incoming ray,
\[
 \Re P=-t/h^2+\big(p\sin v+b(1-\cos v)\big)/h^3.
\]
If \(v\ge2\), this is at most \(-t/h^2+1.531/h^3\). Dividing by \(t\), the maximum on \(2/t\le h\le H_1\) occurs at an endpoint since the interior stationary point is a minimum. Both endpoints give less than \(-4\). If \(v\le2\), use \(\sin v\le v-2v^3/15,\ 1-\cos v\le v^2/2\), giving \(2t-0.128t^3+h t^2\le-4t\).

On the outgoing ray,
\[
 \Re P=-t^2/h+t/h^2+
 \big(-p e^{-v}\sin v+b(1-e^{-v}\cos v)\big)/h^3 .
\]
If \(v\ge2\), use the bound \(1.2e^{-2}+0.331\) for the numerator in the last term. The result is at most \(-0.37t^2/h\). If \(v\le2\), use \(e^{-v}\sin v\ge v-v^2+v^3/5\) as in arc.md and \(1-e^{-v}\cos v\le\sqrt2 v\) by integrating the complex exponential derivative. The upper bound \(2t+2ht^2-0.192t^3+2\sqrt2 t\) suffices. At \(h=0\) use continuity.

For \(t\ge12\), \(C_{ab}(|x|)\le(t/12)^{12} C_{ab}(18)\) on either ray. Integrating, using \((t/12)^{12}\le e^{t-12}\), both tails together are bounded by
\[
 (1+\sqrt2)e^{-48}C_{ab}(18)/3 < 10^{-20} C_{ab}(18).
\]

### Quadrature

Each ray on \(0\le t\le12\) has 96 equal panels with the four-point Gauss–Legendre rule on each. On \([-1,1]\) the nodes and corresponding weights are
\[
 \pm\sqrt{(15+2\sigma\sqrt{30})/35},\qquad
 (18-\sigma\sqrt{30})/36,\qquad \sigma=\pm1.
\]
The rule has positive weights summing to 2 and is exact on polynomials through degree 7, as follows also by checking the first eight moments. The program brackets the square roots by dyadic comparisons.

At a panel midpoint \(x_0\) take a complex disk in \(x\) of radius \(R=1/2\). With \(r\ge|x_0|\) put
\[
 T=\Re P(x_0)+R |P_x(x_0)|+
 \tfrac12 R^2\big(|V|+\tfrac54 |W|(r+R)\big).
\]
This bounds \(\Re P\) on the disk since \(P_{xx}=iV+Wx\varphi_1(ihx)\). Thus the modulus of each coefficient in (6) is bounded on the disk by \(e^T C_{ab}(r+R)\). Write \(l\) for the half-length in \(x\) of the panel. Cauchy's estimate for the tail of the Taylor expansion in \(x\) after degree seven bounds the error of the quadrature by
\[
 4l\,e^T C_{ab}(r+R)\frac{(l/R)^8}{1-l/R}
 \le 5l\,e^T C_{ab}(r+R)(2l)^8.
\]
Indeed the integral and the quadrature each have norm at most \(2l\) on bounded functions, and \(l/R\le1/5\) is checked. This also covers the separate point enclosure.

### Node evaluation and arithmetic

The binary64 safeguards and elementary exponential enclosure are those of arc.cpp. For a box of exponents \(P\) with reference value \(P_0\) at the parameter center, the code evaluates \(e^{P_0}\) as in arc.md and enlarges it by
\[
 |e^{P_0}|\delta e^\delta,\qquad
 \delta=d\sup|P_{10}|+\tfrac32\rho\sup|P_{01}|.
\]
This uses the mean-value bound on the parameter box, since \(\sqrt2<3/2\). The same exponential-difference bound is used for the final exponential in (4).

For \(U,V,W\), the series of \(\varphi_1(h^2s)\) is truncated after power 32. Even on complex disks of radii \(1/8\) in the two parameters about every point of (3), \(|h^2s|<1\). Cauchy's coefficient bound on the omitted series is then at most \(8^3\sum_{j\ge33}1/(j+1)!<10^{-25}\) for each coefficient retained.

For the terms \(\varphi_k^{(a)}(z)/a!\) at the midpoint \(z=ih_0 x\) with \(k=2,3,\ 0\le a\le3\), sum
\[
 \sum_{n=0}^{48}\binom{n+a}{a}\frac{z^n}{(n+k+a)!}.
\]
The tail is at most \(\sum_{n\ge49}9^n/(n+2)!<10^{-17}\), since the code checks \(|z|<9\). To cover \(h\) in its interval add \(d\,|x|(a+1)/(k+a+1)!\), valid by the integral derivative bound on the actual rays. Multiplication by \((ix)^a\) gives the coefficients in \(h\).

Compile and run as follows.

    c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off derivative.cpp -o derivative
    ./derivative

The run verified all 1024 instances of (5) and gave a minimum lower bound above \(0.903\) in (4). The code requires every lower bound to exceed \(3/4\).
