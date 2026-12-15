# Zero or one paired partition when the global disk is optimal

This completes the case in which a supporting acute triangle on the smallest enclosing circle has one vertex in each of three components. The result concerns a local minimum of capacity divided by the disk cost, as in [the ray test](endpoint.md).

Normalize the smallest enclosing disk to be the unit disk. If the separate partition has zero weight, use [the earlier reduction](split.md). If the separate partition occurs and the cost is below 1, use [the change of radii](shrink.md). If the cost is 1 and two paired partitions are active, use [the three-disk argument](separate.md). Here the cost is 1, the separate partition occurs, and there is at most one positive-weight paired partition. We prove that some mixture of outgoing rays gives a nonpositive scalar cost for every positive-weight partition. The ray test therefore gives the sharp factor 2 in these cases also.

## 1. A better estimate from one contact

Use \(F\) of [the two-ray estimate](acute.md). For \(0<p<1\) write
\[
 q(p)=(\sqrt{9+16p}-3)/2,\qquad
       4(q-p)=q(1-q),\qquad p<q<\sqrt p .
\]
For a disk of radius \(r\) containing a point \(U\) on the unit circle, consider the ray from another point \(V\) on that circle. Put \(p=|U-V|^2/4\) and \(q=q(p)\). If \(r\le q\), the disk contribution on this ray is at most
\[
                              F(q)-F(q-r).                     \tag{1}
\]
To prove this rotate so \(V=1\). For \(t>1\) put
\[
 T=|t-U|=\sqrt{(t-1)^2+4pt},\qquad D=t-1+2q .
\]
The distance to the disk center is at least \(T-r>r\) since \(T>2\sqrt p\). The Schwarz bound of [the ray test](endpoint.md) is therefore at most \(1/[T(T-2r)]\). The comparison interval for (1) has kernel \(1/[D(D-2r)]\). Their difference is
\[
 \frac{4(q-p)(t-4)}{(t+1)^4}
 \frac{(t+1)^4}{T^2D^2}
 \frac{1-2r/(T+D)}{(1-2r/T)(1-2r/D)} .
\]
Both factors after the first decrease in \(t\). Indeed \(T/(t+1),D/(t+1)\) increase, and the last factor decreases separately in \(T,D\), by logarithmic differentiation. In the integral against \(\sqrt{t^2-1}\,dt\) the two factors can be replaced by their values at 4 for an upper bound. The integral of the first factor is then zero by \(u=\sqrt{(t-1)/(t+1)}\), proving (1). All integrals of differences converge, even for \(r=q\) when the comparison kernel has a simple pole at 1.

Consequently for a disk containing this contact, with center projecting to \(x\) on the other ray, we may use the upper bound
\[
               F(l+r)-F(l),\qquad
 l=\max\{0,(1-r-x)/2,q-r\}.                                \tag{2}
\]
The first choice uses the [arbitrary-contact comparison](harmonic.md) and the second is the horizontal Schwarz comparison. Only the selected upper bound in (2) is being changed.

## 2. Choice of vertices

Label the support triangle as in [the three-disk argument](separate.md), with angles \(\alpha,\beta,\gamma\). For each vertex put
\[
 W_A=1-q(\sin^2\alpha),\qquad W_B=1-q(\sin^2\beta),\qquad W_C=1-q(\sin^2\gamma).
\]
Each is strictly below the corresponding squared cosine, so their sum is below 1. Denote the three radii by \(a,b,c\).

First suppose all three radii are at least their respective \(W\)'s. No paired partition can occur since \(AB|C\), for instance, would force \(c\le1-\sin\gamma<W_C\). Write \(d_A,d_B,d_C\) for the centers. Choose a ray, say \(A\), on which \(ad_A+bd_B+cd_C\) has nonpositive projection. This is possible by the positive barycentric relation at the origin. Since \(d_A\) projects to at least \(1-a\), the two other projections \(x_B,x_C\) satisfy
\[
                         b x_B+c x_C\le -a(1-a).
\]
By (2), the gaps \(l_B,l_C\) on this ray satisfy
\[
 l_B,l_C\ge a,\qquad b(l_B-a)+c(l_C-a)\ge bc.
\]
Indeed \(l_B\ge1-W_C-b\) and similarly for the other disk. These conditions suffice. Decrease the gaps to the segment joining \((a+c,a)\) and \((a,a+b)\), which can only increase the upper bound. Each endpoint gives zero by telescoping with the disk at \(A\), while the cost between them is convex because \(g=-F''\) decreases. This settles the case.

Otherwise take \(C\) with \(c<W_C\), using the singleton vertex of the paired partition if present. Choose \(A,B\) in the remaining positions so that
\[
                         a-W_A\le b-W_B .                      \tag{3}
\]
Then \(b>W_B\). Write \(p=\sin^2\beta, K=\cos\beta, q=q(p)\). The two radii \(a,c\) are below \(q=1-W_B\). Also \(c\le1-\sin\gamma\) if the paired partition occurs. In that case if \(a\le1-\sin\alpha\), the [earlier result](separate.md) already applies.

## 3. The inequalities to check

Use \(h,k,X,Y,R,M\) and the auxiliary function \(H(x,y,z)\) of [the three-disk argument](separate.md), unchanged. By (2) we may replace the two quantities \(D_C,D_A\) by
\[
 D_C=H(q-c,W_B,c),\qquad D_A=H(q-a,W_B,a).
\]
Indeed for example the ray from \(A\) gives the singleton \(C\) a comparison gap \(q-c\). The same applies in the paired partition \(AB|C\). Keep \(S_C=H(c,1-c,Yc)\). For the middle disk of radius \(b\), increase the two gaps \(l_A,l_C\) as in (2). The barycentric constraint is preserved, and now
\[
 (l_A-a)+R(l_C-c)\ge M,\qquad c-l_C\le V=\min(c,W_A-a).
\]
Write \(L=H(a,b,M),\ L'=H(c,b,M/R)\). For the separate partition with no paired partition it suffices to prove
\[
                         D_C/L+D_A/L'\le1 .                     \tag{4}
\]
If there is also a paired partition we additionally check
\[
 \frac{D_C}{H(a,b,M+Rz)}\left(1+\frac{D_A+H(c-z,b,z)}{S_C}\right)\le1
 \qquad(z=0,\text{ and }z=V\text{ when }V>0).                \tag{5}
\]
For clarity, if \(l_A\le a\), the ray from \(C\) alone works by \(l_C\ge c+M/R\) and (4). If \(l_C\le c\) and there is no paired partition use the ray from \(A\). If there is a paired partition in this case, give the two rays weights \(1,D_C/S_C\) and use convexity between \(z=0,V\) as in the earlier argument. When both gaps exceed their respective radii, give weights \(1,L/L'\), increasing the second to \(D_C/S_C\) if needed to accommodate the pair. As before the endpoints of the feasible segment give the desired comparison by (4) and (5) at zero.

There is an alternative success test requiring only the ray from \(C\). If \(a>W_A\), then \(l_C\ge c+a-W_A\), so it suffices to have
\[
                  D_A\le H(c,b,a-W_A).                           \tag{6}
\]
Also, when \(a\ge W_A\), the weighted-gap argument of Section 2 on the ray from \(C\) suffices whenever
\[
                   (a-W_A)(b-W_B)\ge W_A W_B.                   \tag{7}
\]
Indeed the two gaps exceed \(c\) by at least \(b-W_B,a-W_A\). Both alternatives also handle the paired partition if present, since its bound on this ray is \(-S_C\).

### A finite range of radius ratios

Put \(u=\cos\gamma/\sqrt p,\ v=\cos\alpha/\sqrt p\) as before. We can assume
\[
                    a_0=a/(pv^2)\le64.
\]
For a proof put \(B_0=b-W_B\). From (3),
\[
  B_0\ge(1-W_B-W_A-c)/2\ge(q-p)/2=qW_B/8,
\]
since \(W_A+c\le p(u^2+v^2)\le p\). If (7) fails and \(a>W_A\), this gives \(a_0<1+8/q\le1+8/p\).

Here is a complementary sufficient condition for (6). For \(0\le t\le a\), write \(x=c+t\), \(w=W_B\). On \(0\le s\le w\) we have \(x+B_0+s\le1\) and \(x+B_0\le q\). Since \(r g(r)\) decreases by its integral formula in [acute.md](acute.md),
\[
 g(x+B_0+s)\le g(x+s)\left[1-\frac{W_B}8\frac{x}{x+s}\right].
\]
The mean of \(x/(x+s)\) against \(g(x+s)\,ds\) is at least \(\pi/16\). Indeed for weight \((x+s)^{-3/2}\) the mean is at least \(1/3\) by extending to infinity, and \((x+s)^{3/2}g(x+s)\) lies between \(\pi/4\) and \(4/3\). Integrating gives
\[
 D_A\le(1-\pi W_B/128)H(c,W_B,a)
      \le (1-\pi W_B/128)\frac{a}{a-W_A}H(c,b,a-W_A)
\]
when \(a>W_A\), by monotonicity and concavity in the displacement. Thus if (6) fails, \(a_0<128/(\pi W_B)<52/K^2\), using \(W_B\ge4K^2/5\). Together with \(a_0<1+8/p\) this excludes \(a_0>64\) since \(p+K^2=1\).

## 4. Exact check with canceled factors

The [integer verifier](last.cpp) uses the bounds \(\mathcal L^\pm\) of Section 2 in [the earlier proof](separate.md) with the same choice of affine lower bound. Here are details for reproducing its formulas. Define
\[
 Q(w)=8/(5+\sqrt{25-16w}),\quad
 q_A=Q(pv^2),\quad q_B=Q(K^2),\quad q_C=Q(pu^2).
\]
Thus \(W_A=pv^2 q_A\), etc. Put
\[
 s=4/(4-W_B)=q/p,\quad s_A=4/(4-W_A),\quad s_C=4/(4-W_C).
\]
In this section \(A=a/p=v^2a_0,\ C=c/p=u^2c_0\) denote scalars. Retain the notation \(t=K/h, n=v/h\) and introduce \(t'=K/k, n'=u/k\). Then
\[
 A\le(s-C+v^2q_A)/2,\quad c_0\le q_C,\quad
 c_0\le1/(1+h)\ \text{in the paired case}.
\]
Write
\[
 \zeta=\frac{n'c_0}{n'c_0+na_0},\quad
 N=M/p=h^2 n' t(uc_0+kn a_0),\qquad
 N'=M/(Rp)=k^2 t'v(n'c_0+n a_0).
\]
In denominators \(H(a,b,pN)\) or \(H(c,b,pN')\) use \(\min(N,1),\min(N',1)\) in place of \(N,N'\) if needed. This gives lower bounds by monotonicity and keeps the last argument of the curvature estimate at most 2.

Define the upper coefficients
\[
 d_C=\frac{\mathcal L^+(q-c,W_B,c)}{\sqrt{s-C}+\sqrt s},
 \qquad d_A=\frac{\mathcal L^+(q-a,W_B,a)}{\sqrt{s-A}+\sqrt s}.
\]
The upper bounds on \(D_C,D_A\) in units of \(\pi\sqrt p\) are \(W_B C d_C,W_B A d_A\). Write
\[
 L_C(Y_0)=\mathcal L^-(a,b,pY_0),\qquad
 L_A(Y_0)=\mathcal L^-(c,b,pY_0),
\]
\[
 f_C(Y_0)=tkq_B\frac{(\sqrt A+\sqrt{A+Y_0})d_C}{b L_C(Y_0)},\qquad
 f_A(Y_0)=t'hq_B\frac{(\sqrt C+\sqrt{C+Y_0})d_A}{b L_A(Y_0)}.
\]
Below use \(f_C,f_A\) without arguments at \(\min(N,1),\min(N',1)\) respectively. The bound for (4) is
\[
            f_C\max(\zeta,KhC/k)+f_A\max(1-\zeta,KkA/h).
\]
Indeed \(\zeta N=KhC/k\) and \((1-\zeta)N'=KkA/h\), so the maxima implement the caps. For (6) use
\[
 \frac{D_A}{H(c,b,a-W_A)}
 \le\frac{W_B d_A a_0}{a_0-q_A}
       \frac{\sqrt C+\sqrt{C+v^2(a_0-q_A)}}{b L_A(v^2(a_0-q_A))}.
\]

For the paired case put
\[
 L_S=\mathcal L^-(c,1-c,Yc),\qquad
 \Delta=\frac{t h^2(\sqrt{n'}+n')\sqrt{c_0}\,q_B d_A}{(1-c)L_S}.
\]
The bound for (5) at zero is
\[
 f_C\max\{\zeta+(1-\zeta)\Delta,\ Kh C/k+Kuv a_0\Delta\}.
\]
This follows as in formula (4) of [the earlier proof](separate.md), now with \(W_B=q_B K^2\). In the capped case use \((1-\zeta)N=Kuv a_0\).

When \(V>0\) set \(Z=V/(pv^2)=\min(C/v^2,q_A-a_0)\),
\[
 N_1=(M+RV)/p=h^2n'[t(uc_0+kn a_0)+nZ],\quad
 \theta=\frac{nZ}{t(uc_0+kn a_0)+nZ}.
\]
Here \(A+C\le1\) and \(V\le\min(c,\cos^2\alpha-a)\), so \(A+N_1\le h^2\) by the earlier proof and no cap is needed. Write \(L_G=\mathcal L^+(c-V,b,V)\). The bound for (5) at \(V\) is
\[
 f_C(N_1)\left[(1-\theta)(\zeta+(1-\zeta)\Delta)
       +\frac{bL_G\theta(1+1/\sqrt{n'})}{(1-c)L_S(1+\sqrt{1-V/c})}\right].
\]
As before \(\theta\le u/(Kv)\). More precisely inserting \(Z\le C/v^2\) bounds \(\theta\) by
\[
          \frac{(n')^2c_0}{(n')^2c_0+t'v(n'c_0+n a_0)}.
\]
Also \(b L_G\le1.7\) since \(1-a-V\ge b\).

### Interval implementation

The verifier uses fixed-point interval arithmetic as described in [the earlier check](separate.md). It treats the unpaired and paired alternatives separately. The latter can omit boxes with \(a_0\le1/(1+k)\) by the earlier proof. Formula (7) or (6) may certify a box immediately. Fractional estimates only need to hold on the remaining domain. An empty intersection of enclosures discards that box. For the conditional estimate at \(V>0\) it discards only that estimate.

To avoid singular normalizations put
\[
 s_c=\sqrt{1-c},\ s_a=\sqrt{1-a},\quad
 H_*=h/s_c,\quad J_*=k/s_a,\quad b_A=b/(1-c),\quad b_C=b/(1-a).
\]
By (3) and \(c\le W_C\) we have
\[
 H_*^2\le1/s_C,\quad
 J_*^2\le\frac{2}{s_A+q_B(t')^2+p(n')^2c_0},
\]
\[
 b_A\ge\frac{1+H_*^2(q_Bt^2-p n^2q_A)}2,\qquad
 b_C\ge\frac{s_A+q_B(t')^2-p(n')^2c_0}{s_A+q_B(t')^2+p(n')^2c_0}.
\]
Also \(H_*^2\le h\) in the paired case. In the code H and J are \(H_*,J_*\). The function Dcoef evaluates \(s_c d_C\) or \(s_a d_A\). In the first case use \(\sqrt{q-c}/s_c=\sqrt{1-q_B(tH_*)^2}\), and analogously for the second. The function Pcoef for \(f_C(Y_0)\) uses \(A/s_c^2,Y_0/s_c^2\) and \(s_c^2 L_C(Y_0)\), with weight \(tkq_Bs_c d_C/b_A\). The other terms use the identical normalization after interchange. The equivalent factors
\[
 tk/b_A=t'J_*^2(1-c)/(h b_C),\qquad
 t'h/b_C=tH_*^2(1-a)/(k b_A)
\]
are used as well. The code variable z denotes \(\zeta\), W3 is the coefficient of \(\theta\) in the last bound for (5), and alt bounds the entire last term using \(\theta/\sqrt{n'}\le\sqrt{n'}/(t'v)\).

The first two box coordinates are \(m=\max(K,g)\) and \(f=\min(K,g)/m\), where \(g=\min(u/v,v/u)\). Choose the two possible orders of \(K,g\) and the two orders of \(u,v\). Thus \((u,v)\) equals \((1,g)\) or \((g,1)\) divided by \(\sqrt{1+g^2+2gK}\). For \(m\ge1/64\) the remaining coordinates are \(a_0,c_0\) ranging in \([0,64]\) and \([0,1]\). For \(m\le1/64\) replace \(c_0\) by \(H_*\in[0,1]\) if \(v\le u\), and otherwise replace \(a_0\) by \(J_*\in[0,2]\). These changes exhaust the nondegenerate parameter range. All root approximations are corrected using integer inequalities. Replay with
```
clang++ -std=c++17 -O3 -fno-modules last.cpp -o last
./last
```
The check certifies all sixteen initial boxes, each in at most 700945 nodes with depth at most 35. This proves (4) and (5) wherever needed and completes the case of distinct contact components.
