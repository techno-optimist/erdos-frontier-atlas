# The two-contact comparison

We prove the estimate required in [the reduction for triangles](harmonic.md). The proof includes finite inequalities verified by the standalone [focal.py](focal.py), using integer and rational arithmetic.

For distinct \(a,b\) in the closed unit disk put
\[
 N(q)=\frac{|q|+\Re q}{2},\qquad R=\frac{|1-a|+|1-b|}{2}.
\]
Then
\[
 \int_1^\infty \sqrt{t^2-1}\left[
   N\left(\frac1{(t-a)(t-b)}\right)
   -\frac1{(t-1)(t-1+2R)}\right]dt\le0.                     \tag{1}
\]

## 1. A convexity reduction

Relabel so that \(x=|1-a|/R=1+s\) and \(y=|1-b|/R=1-s\) for \(0\le s\le1\). Set
\[
 h=\frac{t-1}{R},\quad c=\frac{\Re(1-a)}{Rx}\in[Rx/2,1],\quad
 A=h^2+2xch+x^2,\quad B=h^2+(1+Rh)y^2.
\]
In particular \(R\le 2/x\). We have
\[
 R^2 N\left(\frac1{(t-a)(t-b)}\right)
 \le U=\frac1{2\sqrt{AB}}+\frac{A+B-(x-y)^2}{4AB}.
\]
Indeed the exact expression uses \(|t-b|^2/R^2\ge B\) in place of \(B\), and \(|a-\bar b|^2/R^2\ge(x-y)^2\) in place of \((x-y)^2\). After decreasing the latter to \((x-y)^2\) we can decrease the former to \(B\) for an upper bound because \(A\ge(x-y)^2\). It suffices to prove
\[
 I=\int_0^\infty\sqrt{h(2+Rh)}\left[U-\frac1{h(h+2)}\right]dh\le0.
                                                                    \tag{2}
\]
In fact this upper bounds the left side of (1) multiplied by \(\sqrt R\). The differences inside the brackets are \(O(h^{-3})\) at infinity and \(O(h^{-1})\) at zero, including when \(y=0\).

We claim \(I\) is convex in \(c\). Differentiating twice and scaling \(h=xu\), the sign of the derivative of order two is the sign of
\[
 \int_0^\infty\frac{u^{5/2}\sqrt{2+Rxu}}{F^3}
     \left(1+\frac{3\sqrt F}{4\sqrt G}-\frac{(1-z)^2}G\right)du,
 \qquad z=y/x,\quad F=1+2cu+u^2,\quad G=z^2(1+Rxu)+u^2.
\]
Both differentiations are legitimate by the bounds \(A\ge h^2+x^2, B\ge h^2\), which give integrable majorants for the differentiated integrands. If \(z\ge1/2\) the bracket is nonnegative. Otherwise it suffices to drop the increasing square root in the weight, since after multiplying the bracket by \(G\) we have an increasing function with at most one sign change from negative to positive.

As \(u\le \sqrt G\le u+z\) and \(\sqrt F\le u+1\), the bracket minus its value at \(z=0\) is at least
\[
 \frac z{u^2}\left(2-z-\frac34(u+1)\right).
\]
Its integral against \(u^{5/2}/F^3\) is nonnegative for \(z\le1/2\), since \(\int u^{3/2}/F^3\le\int u^{1/2}/F^3\) by pairing \(u\) with \(1/u\).

For the remaining integral at \(z=0\) expand inverse powers of \(F=(1+u)^2-2(1-c)u\). The expansion parameter relative to \((1+u)^2\) is at most \(1/2\), so termwise integration is legitimate. The coefficient of \([2(1-c)]^n/n!\) is
\[
 \mathrm B(n+5/2,n+5/2)
    \left[\frac34 (5/2)_n-\frac{(3)_n}{n+3/2}\right]>0,
\]
where \((a)_n\) is the rising factorial. Indeed the ratio \((3)_n/((n+3/2)(5/2)_n)\) decreases from \(2/3\). This proves convexity, leaving only \(c=1\) and \(c=Rx/2\).

## 2. The endpoint \(c=1\)

When \(y=0\) we have equality in (2). For \(y>0\) put
\[
 u=h/y,\quad v=y/x,\quad m=Ry/2,\quad H=1+vu,\quad L=\sqrt{1+2mu+u^2},
 \qquad 0\le m\le v\le1.
\]
Substitution gives
\[
 \frac{x I}{\sqrt{2y}}=
 \int_0^\infty \frac{\sqrt{1+mu}}{H\sqrt u}
 \left[\frac u{2L}+\frac{u(u+1-vu(1-m)/H)}{2L^2}-1+\frac v{H+v}\right]du.
\]
The bracket decreases with \(m\). The derivative of its second term has the sign of \(v(1-u^2)-2(u+1)<0\). Set \(m=0\) there and bound \(1/(2L)\) by \(1/(4(u+1/2))+(u+1/2)/(4L^2)\). Put \(u=p/q\) with \(p=t^2, q=(1-t)^2, 0<t<1\). The bracket divided by \(q\) is then bounded above by
\[
 T=-\frac1{4(2p+q)}+\frac{5p-6q}{8(p^2+q^2)}
    +\frac v{q+v(p+q)}-\frac{v p^2}{2(q+vp)(p^2+q^2)}.
\]
As \(du/\sqrt u=2\,dt/q\), it suffices to prove
\[
 \int_0^1 \max\{wT,\sqrt w\,T\}\,dt<0,\qquad w=\frac q{q+vp}.
\]
Here \(w\le \sqrt{1+mu}/H\le\sqrt w\).

The function named horizontal in [focal.py](focal.py) partitions \(v,t\) into 50 and 128 equal intervals respectively. On each rectangle it bounds \(T\) termwise using endpoints, using that \(v/(q+\alpha v)\) increases with \(v\). For the last term it uses the left endpoint of \(v\) in both numerator and denominator. When this upper bound is positive multiply it by an upper bound on \(\sqrt w\), otherwise use a lower bound on \(w\). Summing over \(t\) gives an upper bound below \(-16/1000\) on every \(v\) interval. Values at individual endpoints need not be defined.

## 3. The endpoint \(c=Rx/2\)

Write \(I_s\) for (2) at this endpoint. We compare \(I_s\) to \(I_0\) by a change of variable that makes both denominators even. Put
\[
 z=R/2,\qquad u=\frac h{\sqrt{1+Rh}},\qquad
 g=(1+z^2u^2)^{1/4},\qquad T=\sqrt{1+Rh}=g^2+zu.
\]
Thus \(h=uT,\ dh/du=T^2/g^2,\ h(2+Rh)=2uT^2g^2\). Let
\[
 A'=u^2+(1+s)^2,\quad B'=u^2+(1-s)^2,\quad
 D_s=N\left(\frac1{(u-\mathrm i s)^2+1}\right)-\frac1{1+u^2},\quad
 E_s=D_s+\frac{2s^2}{A'B'}.
\]
Since \(A=T^2 A', B=T^2 B'\) and \(1-T^{-2}=2zu/T\), we obtain
\[
 I_s-I_0=\sqrt2\int_0^\infty\sqrt u\left[gD_s+\frac{zu}g E_s\right]du.
                                                                    \tag{3}
\]

We first assume \(0<s<1\). Write \(p=1+u^2\) and \(e=s^2\). Then
\[
 D_s=\frac1{2\sqrt{A'B'}}+\frac{p-e}{2A'B'}-\frac1p
 \le\frac{e(1-2u^2-3e/4)}{p A'B'}
\]
by replacing the first term by \(1/(4p)+p/(4A'B')\). For \(u\ge1\) this yields
\[
 -D_s\ge\frac{s^2(2u^2-1)}{(1+u^2)u^2(u^2+4)}
\]
since \(A'B'=(p+e)^2-4e\le u^2(u^2+4)\) there. The sign of \(D_s\) changes exactly once, from positive to negative, as shown in [the perpendicular support argument](endpoint.md). Indeed any zero has \(t=u^2>0\) solving
\[
 8t^3+(12+28e)t^2+(20e^2-24e)t-4(1-e)^3=0
\]
by squaring, and these coefficients have one sign change. Also \(E_s\ge0\), since \(\sqrt{A'B'}\ge A'B'/(p+e)\) gives
\(p A'B' E_s\ge e(4-e-2p/(p+e))\).

### Two moment bounds

We have
\[
 \frac{\sqrt2}{\pi}\int_0^\infty\sqrt u\,D_s\,du=-\sum_{n\ge1}d_n s^{2n},\qquad
 \frac{\sqrt2}{\pi}\int_0^\infty u^{3/2} E_s\,du=\sum_{n\ge1}e_n s^{2n},
\]
where
\[
 b_j=\frac{4^{-j}\binom{2j}j}{2j-1},\quad
 2d_n=b_{2n}-\left(\frac{(1/4)_n}{n!}\right)^2,\qquad
 2e_n=b_{2n}+b_{2n-1}-\left(\frac{(-1/4)_n}{n!}\right)^2.
\]
The first identity is the expansion used in [the perpendicular support argument](endpoint.md). To see both, use
\[
 \frac1{\sqrt{A'B'}}=\frac1\pi\int_0^\pi
   \frac{d\theta}{u^2+|1+s e^{\mathrm i\theta}|^2}.
\]
The respective rational terms after doubling \(D_s,E_s\) and adding back \(2/p\) are
\[
 \frac{1+s}{2A'}+\frac{1-s}{2B'},\qquad
 \frac{1-s}{2A'}+\frac{1+s}{2B'}.
\]
For \(a>0\) the integrals of \(\sqrt u/(u^2+a^2)\) and of
\(u^{3/2}[(u^2+a^2)^{-1}-(u^2+1)^{-1}]\) are \(a^{-1/2}\) and \(1-\sqrt a\) in units of \(\pi/\sqrt2\), by elementary beta integrals. Use the convergent binomial expansions of \(\sqrt{1\pm s}\) and of the conjugate factors of \(|1+s e^{\mathrm i\theta}|^{\pm1/2}\), retaining equal powers in the two factors after averaging. All integrations are absolutely convergent with the displayed subtractions.

The needed numerical inequalities are
\[
 0<e_n/10\le d_n\le 9e_n/50,\qquad
 0.0562\le\sum d_n\le0.057,\qquad 0.452\le\sum e_n\le0.4608.                \tag{4}
\]
Here are details for the infinite tails. The ratio \(r_n=((1/4)_n/n!)^2/b_{2n}\) increases by a factor
\[
 1+\frac{3}{8(n+1)(n-1/4)}\le1+\frac1{2n(n+1)}.
\]
For \(N=50\) it is bounded above at all indices by \(r_*=r_N/(1-1/(2N))<0.77\), by the exponential bound on the tail product. For \(n\ge5\) we have \(r_n\ge r_5>0.70\), \(1<b_{2n-1}/b_{2n}=2n/(2n-3/2)\le1.2\), and \(|(-1/4)_n/(1/4)_n|\le3/5\). Thus
\[
 \frac{1-0.77}{2.2}\le \frac{d_n}{e_n}\le
 \frac{1-0.70}{2-0.77(3/5)^2}.
\]
The remaining indices are checked directly. Writing \(c_j=4^{-j}\binom{2j}j=\sum_{k>j} b_k\), the tail of \(\sum e_n\) past \(N\) is at most \(c_{2N}/2\). That of \(\sum d_n\) is at least \((1-r_*)c_{2N+1}/4\) by pairing the decreasing \(b_k\) from \(k=2N+2\) on. For the reverse bounds, the even \(b_k\) in the tail sum to at most \(c_{2N}/2\). Thus the tail of \(\sum d_n\) is at most \((1-r_N)c_{2N}/4\), and the tail of \(\sum e_n\) is at least \(c_{2N}/2-(3/5)^2r_*c_{2N}/4\). The first 50 terms and these bounds are checked in the function coefficients.

### Interpolation in the displacement

Write \(v=zu/g\) and for \(0<e=s^2<1\) define
\[
 L(e)=\sqrt2\int_0^\infty\sqrt u\,(g-1)
                   \left[-\frac{D_s}e+v\frac{E_s}e\right]du.
\]
Then (3) becomes
\[
 I_s-I_0=\pi\sum_{n\ge1}(ze_n-d_n)e^n-eL(e).
\]
We have \(L(e)\ge0\). Indeed \(E_s\ge0\) and the integral against \(\sqrt u\,D_s\) of the increasing weight \(g-1\) is nonpositive, by replacing the weight by its value at the one sign change. The formula extends to \(e=1\) by dominated convergence. Near zero one may use \(A'\ge1, B'\ge u^2\), \((1-s)/B'\le1/(2u)\) in the real part of \(D_s\), and \(u^{3/2}E_s=O(u^{-1/2})\). At infinity both \(D_s,E_s\) are uniformly \(O(u^{-4})\). Here \(I_1\) is defined by (2) with \(c=R\), also for \(R>1\) where this is an auxiliary integral.

We claim
\[
                    L(1)-L(e)\le0.445 z^2(1-e).                 \tag{5}
\]
Put \(P=A'B'=(p+e)^2-4e,\ M=\sqrt P\). Rationalization gives
\[
 \frac{D_s}e=\frac n{pP},\qquad
 n=2-2u^2-e-\frac{2p}{M+p+e}.
\]
Differentiate in \(e\), denoting these derivatives by dots. We have \(|\dot P|\le2M\) since \(M^2=(p+e-2)^2+4u^2\). Thus \(-1\le\dot n\le0\), using \(M+p+e\ge2p\) and \(|\dot M|\le1\). The derivative of the integrand defining \(L\) is
\[
 \frac{\sqrt{2u}(g-1)}{pP}
 \left[(v-1)\dot n-\big((v-1)n+2pv\big)\frac{\dot P}P\right].
\]
For \(u\ge1\) the bracket is at most 1, since \(\dot P\ge0,\ n\le0,\ n+2p\ge0\). Also \(P\ge p^2\) there. For \(u\le1\) we have \(v\le u\le M/2\) and \(|n|\le3M/2\). Indeed
\[
 n=1-e-2u^2+\frac{M+e-p}{M+p+e},\qquad
 M^2-(1-e-2u^2)^2=u^2(6-2e-3u^2)\ge0,
\]
and \(0\le M+e-p\le M\). Therefore the bracket is at most \(4+2p\). Using \(g-1\le z^2u^2/4\) and \(1/p\le1-u^2/2\) for \(u\le1\), the integral of the resulting pointwise upper bound is at most
\[
 z^2\sqrt2\left[\frac14\int_1^\infty u^{-7/2}du+
    \frac1{16}\int_0^1\sqrt u\,(6-2u^2)du\right]<0.445 z^2 .
\]
Applying this majorant to the pointwise difference quotient proves (5).

For \(z\ge1/5\) all \(ze_n-d_n\) are nonnegative and
\[
 \pi\sum_{n\ge2}(ze_n-d_n)\ge\pi(0.17 z-0.026)>0.445 z^2.
\]
This uses (4), \(d_1=1/32, e_1=9/32\), and concavity of the difference on \([1/5,1]\) with positivity at the endpoints. Thus \(e-e^n\ge e(1-e)\) for \(n\ge2\) and (5) give
\[
                     I_s\le(1-e)I_0+e I_1.
\]
For \(R\le1\) we have \(I_1\le0\) by the [through-endpoint comparison](endpoint.md) in Section 3, using \(b=1, a=1-2R\exp(\mathrm i\arccos R)\), which gives equality in the reduction to \(U\). For \(1\le R\le2\) we have \(I_1\le R-1\). Indeed \(A=h^2+4Rh+4\), and \(U\) equals the radial kernel at \(R=1\). Its derivative in \(R\) is
\[
   \frac{4-h^2-h\sqrt A}{hA^2}\le
                 \frac{4\mathbf 1_{h<1}}{h(h+2)^4}.
\]
Multiplying this upper bound by \(\sqrt{h(2+Rh)}\le2\sqrt h\) on \(0<h<1\) and integrating gives at most 1. In this range \(s\le2/R-1\) implies \(e(R-1)\le(1-e)/4\).

For \(z\le1/10\) we already have \(I_s\le I_0\) by (4) and \(L\ge0\). For \(9/50\le z\le1/5\), all coefficients \(ze_n-d_n\) are nonnegative. Use \(e^n\le1\), (4) and \(\pi<22/7\). Interpolating the bound on the series linearly for the remaining values gives, for \(1/10\le z\le1/5\),
\[
 I_s-I_0\le F(z)=\begin{cases}
  \frac{22}7(0.4608z-0.0562),& z\ge9/50,\\
  \frac{25}2(z-1/10)F(9/50),& 1/10\le z<9/50 .
 \end{cases}
\]

### The centered term

By the change of variable \(t=(1+w^2)/(1-w^2)\) in the two kernels in (1), one obtains
\[
 -I_0=2\sqrt R\int_0^1
  \left[\frac{1-R}{R+(1-R)w^2}
       -\frac{(4-R^2)w^2-R^2}{R^2+(4-R^2)w^4}\right]dw.      \tag{6}
\]
Indeed at \(s=0\) in (2) the first kernel in original variables is \(1/((t-1)^2+R^2 t)\), attained for conjugate contacts.

For \(0<R\le1/5\) put \(a=R/\sqrt{4-R^2}\) and \(b^2=R/(1-R)\). Extend (6) to infinity and subtract the tails using inversion. The result is
\[
 -I_0=\pi\left[\sqrt{1-R}-\frac{\sqrt R(1-a)}{\sqrt{2a}}\right]
       +2\sqrt R\int_0^1\left[\frac{1-a^2w^2}{1+a^2w^4}
                              -\frac1{1+b^2w^2}\right]dw .
\]
The expression subtracted inside the first bracket is at most \(1-R/2\), since it equals \((1-R^2/4)^{1/4}-R/(2(1-R^2/4)^{1/4})\). Thus that bracket is at least \(-R^2/7\) by rationalization. Twice the integral is at least \(2R/3-16a^2/15\ge0.60R\), by bounding the integrand below by \(Rw^2-a^2(w^2+w^4)\). This proves \(-I_0>0\) in the small range.

Finally the function vertical in [focal.py](focal.py) verifies
\[
 -I_0>\begin{cases}
 F(z),& 1/10\le z\le1/5,\\
 0,& 1/5\le z\le1/2,\\
 1/4,&1/2\le z\le1.
 \end{cases}
\]
It partitions \(R\) in steps of \(1/1000\) and \(w\) in steps of \(1/1024\). Both fractions in (6) decrease in \(R\). For each rectangle use the right \(R\) endpoint and the right \(w\) endpoint in the first fraction. In the second use the left \(R\) endpoint, the right \(w\) endpoint for the numerator and the left or right \(w\) endpoint in the denominator according as the upper numerator is nonnegative or negative. Sum the lower bounds, check positivity, then multiply by a lower bound for \(\sqrt R\). Use the right \(z\) endpoint for \(F\). The resulting minimum slack exceeds \(0.002\).

Together these prove (2) at the second endpoint and finish the proof of (1). All finite checks can be run with `python3 -IB focal.py`. They use rational arithmetic, or integer division with rounding down and integer square roots, at scale \(10^8\) where indicated in the code.
