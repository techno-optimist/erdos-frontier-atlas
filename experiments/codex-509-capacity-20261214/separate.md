# A third partition in the acute case

Use the notation and hypotheses of [acute.md](acute.md), in particular an active global unit disk with an acute support triangle \(A,B,C\), one vertex per component. We allow the separate three-disk partition to be active as well. Write \(a,b,c\) for the three individual radii when it is active, so \(a+b+c=1\). We prove the same conclusion \(2c(K)\ge H(K)\) if
\[
             a\le1-\sin\alpha,\qquad c\le1-\sin\gamma,       \tag{1}
\]
where all positive-weight pair partitions belong to \(AB|C,A|BC\). Both inequalities hold automatically when both pair partitions are active, since each paired disk must contain two of the triangle vertices.

## 1. A one-dimensional choice of ray weights

Let \(F\) be as in [acute.md](acute.md) and put
\[
 H(x,y,z)=F(x+y)-F(x)-F(x+y+z)+F(x+z)
         =\int_0^y\int_0^z g(x+s+t)\,dt\,ds,
 \quad g=-F''.
\]
This auxiliary function is positive for \(x\ge0, y,z>0\). At \(x=0\) use continuity or monotone convergence. Set
\[
 h=\sin\gamma,\quad k=\sin\alpha,\quad K=\cos\beta,\quad p=1-K^2,
 \qquad
 X=K\cos\gamma/\cos\alpha,\quad Y=K\cos\alpha/\cos\gamma.
\]
In the notation of the earlier proof the bounds for \(AB|C\) on the rays from \(A,C\) are \(D_C,-S_C\), and for \(A|BC\) they are \(-S_A,D_A\), where
\[
 D_C=H(p-c,K^2,c),\quad S_C=H(c,1-c,Yc),\qquad
 D_A=H(p-a,K^2,a),\quad S_A=H(a,1-a,Xa).
\]
The scalar comparisons in [acute.md](acute.md) use only (1), even if a paired partition does not actually occur. They imply that the interval
\[
          D_C/S_C\le w\le S_A/D_A                                  \tag{2}
\]
is nonempty. Give weight 1 to the ray from \(A\) and \(w\) to that from \(C\). Every such choice handles both paired partitions. The global disk is already handled by either ray.

Let \(d\) be the center of the disk of \(B\), with projections \(x_A,x_B,x_C\) on the three ray directions. Define
\[
 l_A=\max(0,(1-b-x_A)/2),\qquad l_C=\max(0,(1-b-x_C)/2).
\]
On the ray from \(A\) its contribution is at most \(F(l_A+b)-F(l_A)\). This follows by Schwarz comparison if \(l_A>0\), and by [the contact bound](harmonic.md) if \(l_A=0\). For the three disks together we therefore have upper bounds
\[
 T_A=D_C+F(l_A+b)-F(l_A)-F(a+b)+F(a),
 \quad T_C=D_A+F(l_C+b)-F(l_C)-F(c+b)+F(c).
\]
Indeed on the first ray the disk of \(C\) has projected center at most \(1-2p+c\), with \(p>c\) by (1), and similarly on the other ray.

The projection \(x_B\) is at least \(1-b=a+c\). Thus, for the barycentric weights of the origin,
\[
 \lambda_A l_A+\lambda_C l_C\ge(a+c)/2,\qquad
 l_C\ge a+c-\cos^2\alpha,\quad l_A\ge a+c-\cos^2\gamma.
\]
The last two inequalities use \(|B-d|\le b\). Write
\[
 R=\lambda_C/\lambda_A=(1+X)/(1+Y),\qquad
 M=Xa+RYc,\qquad V=\min(c,\cos^2\alpha-a).
\]
Then \((l_A-a)+R(l_C-c)\ge M\), since \(1/(2\lambda_A)=1+X\). The required scalar estimates, proved below, are
\[
 \frac{D_C}{H(a,b,M)}\le\frac12,\qquad
 \frac{D_C}{H(a,b,M+Rz)}\left(1+\frac{D_A+H(c-z,b,z)}{S_C}\right)\le1
                        \qquad(z=0,V).                         \tag{3}
\]
The same estimates apply with \(A,C\) interchanged.

If \(l_C\le c\), write \(z=c-l_C\in[0,V]\). Then
\[
 T_A\le D_C-H(a,b,M+Rz),\qquad T_C=D_A+H(c-z,b,z).
\]
Take \(w=D_C/S_C\). The upper bound for \(T_A+wT_C\) is convex in \(z\), because \(g\) is decreasing and hence \(t\mapsto F(t+b)-F(t)\) is convex. Its endpoint values are nonpositive by (3). The case \(l_A\le a\) follows by interchange.

Otherwise decrease \(l_A,l_C\) as needed to make \((l_A-a)+R(l_C-c)=M\), keeping both differences nonnegative. This can only increase the upper bounds. Put \(L=H(a,b,M),\ L'=H(c,b,M/R)\), and choose \(w=L/L'\) clipped to (2). Convexity as before reduces the conclusion to
\[
              D_C+wD_A\le\min(L,wL').
\]
Without clipping this follows by the first inequalities in (3) and its interchange. If the weight is increased to the lower endpoint of (2), the minimum is \(L\) and the inequality is the \(z=0\) case in (3). If decreased, interchange \(A,C\). This finishes the ray argument.

## 2. Bounds for the scalar function

Use the representation of \(g\) in [acute.md](acute.md). The function
\[
 m(t)=\frac4\pi t^{3/2}g(t)
     =\frac8\pi\int_0^\infty\frac{\sqrt z\sqrt{1+tz}}{(1+z)^3}dz
\]
is increasing concave with \(m(0)=1, m(1/2)=\sqrt2, m(1)=16/(3\pi)\). We use
\[
 m(t)\ge 1+0.55t\ (0\le t\le2),\quad
 m(t)\ge 1+0.69t\ (0\le t\le1),\quad
 m(t)\le\min\{1.7,\sqrt{1+3t},1.095+0.642t\}\ (0\le t\le1).
\]
Indeed \(m(2)=2(3\sqrt2-\operatorname{arcosh}\sqrt2)/\pi>2.10\) by differentiating \(F(r)=-2\sqrt{r(r-1)}\operatorname{arcosh}\sqrt r\) for \(r>1\), and \(\operatorname{arcosh}\sqrt2<0.9\). The square root bound follows by Jensen since the mean of \(z\) under the probability at zero is 3. The affine upper bound follows from the tangent at \(1/2\), using \(m'(1/2)=\sqrt2(3-8/\pi)\). For the decimal comparisons \(3.14159<\pi<3.14160\) and \(1.41421<\sqrt2<1.41422\) suffice.

For the arguments of \(H(x,y,z)\) let
\[
 A_0=\sqrt x,\quad B_0=\sqrt{x+z},\quad C_0=\sqrt{x+y},\quad D_0=\sqrt{x+y+z}.
\]
The mean of \(t=x+s+v\) on the integration rectangle \(0<s<y,0<v<z\) with weight \(t^{-3/2}\) is
\[
 \mu=\frac{A_0^3+D_0^3-B_0^3-C_0^3}{3(B_0+C_0-A_0-D_0)}
 =\frac{(B_0+C_0)(A_0+D_0)+2A_0D_0-(B_0-C_0)^2}6.
\]
The latter expression follows by \(A_0^2+D_0^2=B_0^2+C_0^2\). Set
\[
 \mathcal L^\pm(x,y,z)=
   \frac{m_\pm(\mu)}{C_0+D_0}\left(\frac1{A_0+C_0}+\frac1{B_0+D_0}\right).
\]
Use as \(m_+\) the upper bound just given whenever \(D_0\le1\), and as \(m_-\) the applicable lower bound when \(D_0\le\sqrt2\). Either lower choice is valid up to 1. Integration of \(t^{-3/2}\) and rationalization now give
\[
 \frac{y z}{A_0+B_0}\mathcal L^-(x,y,z)\le\frac{H(x,y,z)}\pi
                  \le\frac{y z}{A_0+B_0}\mathcal L^+(x,y,z)
\]
whenever the corresponding bound applies. The upper estimate uses Jensen and concavity of \(m\).

## 3. Algebra for a finite check

All quantities in (3) can be bounded with their vanishing factors removed. The following formulas specify the exact check in [separate.cpp](separate.cpp). Write
\[
 u=\cos\gamma/\sqrt p,\quad v=\cos\alpha/\sqrt p,\qquad
 u^2+v^2+2Kuv=1,\quad h=v+Ku,\quad k=u+Kv,
 \quad t=K/h,\quad n=v/h=1-tu.
\]
In particular \(t\le k\), since \(K=hk-uv\). Put
\[
 a_0=a/(pv^2),\quad c_0=c/(pu^2),\quad
 A=a/p=v^2a_0,\quad C=c/p=u^2c_0
\]
where in the scalar check \(A,C\) stand for numbers rather than vertices. By (1) we have \(a_0\le1/(1+k)\), \(c_0\le1/(1+h)\). Define
\[
 J=u c_0+kn a_0,\quad \zeta=u c_0/J,\quad
 Z=z/(pv^2)\in\{0,\min(C/v^2,1-a_0)\},\quad
 N=(M+Rz)/p=h^2(u/k)(tJ+nZ),\quad \theta=nZ/(tJ+nZ).
\]
We have \(A+N\le h^2\). Indeed \(A+C\le1\). If \(A+C\le v^2\) then \(A+N\le(1+X)(A+C)\le hv\). Otherwise
\[
 A+N\le(1+X)(A+C)-R(A+C-v^2)
     = R\big(Y(A+C)+v^2\big)\le h(K+uv)/k=h^2.
\]
Also \(b\ge h+k-1\ge 2hk/(1+h+k)\), since \(h^2+k^2\ge1\).

For compact notation put
\[
 d_C=\frac{\mathcal L^+(p-c,K^2,c)}{1+\sqrt{1-C}},
 \quad d_A=\frac{\mathcal L^+(p-a,K^2,a)}{1+\sqrt{1-A}},
\]
\[
 L_S=\mathcal L^-(c,1-c,Yc),\quad
 L_P=\mathcal L^-(a,b,pN),\quad
 L_G=\mathcal L^+(c-z,b,z)\quad (z=V).
\]
These arguments are in the required ranges, since \(Yc=puvKc_0\le1\), \(pN\le1\), and the terminal arguments in the three upper estimates are at most 1. Define
\[
 B_1=\frac{tk(\sqrt A+\sqrt{A+N})d_C}{b L_P},\qquad
 \Delta=\frac{t h^2(\sqrt C+\sqrt{ukc_0})d_A}{k(1-c)L_S},
\]
\[
 B_2=B_1\Delta,\qquad
 B_3=\frac{B_1 b L_G(1+\sqrt{k/u})}
               {(1-c)L_S(1+\sqrt{1-z/c})}\quad(z=V).
\]
The upper bound for the first ratio in (3) is \(\zeta B_1\) evaluated at \(z=0\). The upper bound for the second expression in (3) is
\[
 (1-\theta)\big(\zeta B_1+(1-\zeta)B_2\big)+\theta B_3,       \tag{4}
\]
omitting the last term when \(z=0\). To check these formulas, the bounds for \(D_C,D_A\) divided by \(\pi\sqrt p\) are \(K^2 C d_C,K^2 A d_A\), the lower bounds for \(S_C,H(a,b,M+Rz)\) in the same units are
\[
 \frac{(1-c)CY L_S}{\sqrt C+\sqrt{ukc_0}},\qquad
 \frac{bN L_P}{\sqrt A+\sqrt{A+N}},
\]
and the bound for \(H(c-z,b,z)\) is \(b(z/p)L_G/(\sqrt C+\sqrt{C-z/p})\). Substitute in (3) and cancel factors.

## 4. The corners and arithmetic

Here are useful bounds to handle the two limiting corners. Since \(A_0\le C_0\) and \(B_0\le D_0\) we have \(1/\mathcal L^-\le2 C_0D_0\) and \(\mathcal L^+\le1.7/(C_0D_0)\). Thus
\[
 d_C\le1.7/\sqrt{1-c},\quad d_A\le1.7/\sqrt{1-a},\quad
 1/L_S\le3,\quad 1/L_P\le3(1-c).
\]
The last estimate uses \(pN\le h^2\le1-c\). Further
\(b/(1-c)\ge(h+k-1)/h\ge 2k/3\).
Also \(k L_G\le3\). Indeed \(1-a-z\ge1-pv^2=k^2\), \(1-a\ge k\). If \(h\le1/2\) then \(k\ge\sqrt3/2\), which suffices. If \(h\ge1/2\) use \(1-a-z\ge b\ge k/3\).

Consequently
\[
 B_1\le16t\sqrt h,\qquad
 \Delta\le11h\sqrt k,\qquad
 \theta B_3\le92 t\sqrt h\,\theta(1+\sqrt{k/u}).
\]
For the second estimate use \(\sqrt C+\sqrt{ukc_0}\le2k\) and \(t\le k\). For \(h\le2^{-18}\) we have \(u>0.99\), so the third expression is at most \(190\sqrt h\). For \(k\le2^{-11}\) we have \(hv>1/2\) and
\[
                 \theta\le\frac{nZ}{t u c_0}\le\frac u{Kv}.
\]
Hence \(t\theta(1+\sqrt{k/u})\le k+\sqrt{uk}/(hv)\le3k\). In both corners, \(B_1<1/2\) and \(\max(B_1,B_2)+\theta B_3<1\). This proves (3) there.

The remaining check starts with two unit cubes in four dimensions. Their coordinates are \(K,r,x,y\), where \(r\) is the smaller of \(u/v,v/u\), \(x=a/(1-k)\), \(y=c/(1-h)\). Accordingly \((u,v)\) is \((1,r)\) or \((r,1)\) divided by \(\sqrt{1+r^2+2rK}\). Evaluate the displayed formulas by nonnegative interval arithmetic. The code also bounds \(\theta\sqrt{k/u}\) above by \(\sqrt{ku}/(Kv)\), and uses \((\sqrt C+\sqrt{ukc_0})/k=(u/k+\sqrt{u/k})\sqrt{c_0}\). Each non-certified box is split into two halves in one coordinate. The choice of coordinate only affects speed. The stopping guards fail the check if exceeded.

The arithmetic uses integers in units of \(2^{-28}\), with the upper sentinel \(2^{45}\) denoting infinity and lower bounds saturated at that value. The square-root seed is adjusted using exact integer inequalities. All subtractions denote positive part. The operation written \(&\) intersects two enclosures. The function mix bounds a convex combination by using both endpoints of its interval of weights. In the code the variable fac represents \(B_1\), delta is \(\Delta\), and W represents \(\zeta B_1+(1-\zeta)B_2\). Running
```
clang++ -std=c++17 -O3 -fno-modules separate.cpp -o separate
./separate
```
checks both charts in 102616 nodes total with maximum depth 56.
