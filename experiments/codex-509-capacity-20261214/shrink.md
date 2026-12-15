# When the best cover costs less than the enclosing disk

Continue with the three distinct contact components of [the separate partition estimate](separate.md), but take the cost \(H(K)=1-d<1\) in the units of the smallest enclosing disk. Suppose the separate partition is active. By the separation argument both \(AB|C\) and \(A|BC\) occur. Let the three radii be \(a,b,c\), so \(a+b+c=1-d\).

Write \(h=\sin\gamma, k=\sin\alpha\) as before. We have
\[
 a+d\le1-k,\qquad c+d\le1-h,\qquad
 h^2+k^2>1.
\]
Therefore \(d<1-1/\sqrt2<0.293\), and, putting \(m=\sqrt{2d-d^2}\), we have
\[
                a,c\le1-d-m.
\]
Indeed \(k\le1-d\) implies \(h>m\) and conversely. The scalar target on an average of rays is \(T=-2(1-d)\log(1-d)\) by [the scaled diameter test](diameter.md).

## 1. An auxiliary set of radii

Use the scalar ray estimates of [the unit-cost case](separate.md) at
\[
        \bar a=a+d/2,\qquad \bar b=b,\qquad \bar c=c+d/2.
\]
They sum to 1 and satisfy its two required inequalities. No new covering is asserted. In that argument the only actual disk center used in the choice of weights is the center of the middle disk of radius \(b\). Its projections satisfy the same constraints with these artificial radii, since \(1-b=\bar a+\bar c\). Thus a mixture of rays from \(A,C\) exists in which all the artificial scalar bounds are nonpositive.

Put \(Z_s(x)=F(x)-F(x+s)\), increasing in \(x\) by concavity. Here \(F\) is the radius times the comparison cost of a radial interval, as in [the paired estimate](acute.md). Use
\[
 E=F(1-d)-T,\qquad
 L_0=T-Z_{d/2}(1-d-m)-F(1-d/2),\qquad
 L_1=T-d+F(3d/4)-F(d/4).
\]
The scalar estimates proved in Section 3 below include
\[
 L_0>0,\qquad L_1>\tfrac23\sqrt d,\qquad
 L_0L_1>3\max(E,0),\qquad \max(E,0)<L_1.                     \tag{1}
\]

## 2. Comparing the true and artificial bounds

On each ray compare the true scalar upper bound **minus the target** with the artificial upper bound.

For the separate partition, on the ray from \(A\) the difference is
\[
          Z_{d/2}(a)+Z_{d/2}(p-\bar c)-T\le -L_0,
\]
where \(p=\sin^2\beta\). This follows by using the same middle disk comparison on both sides, changing the near radius and the far radius only. The same estimate holds after interchange.

Consider \(AB|C\). On the ray from \(A\) the true cost is bounded by
\[
          Z_d(1-d-c)+D_C(c),
\]
where \(D_C(r)=F(1-r)+F(p)-F(p-r)\) is increasing. Thus the difference from the artificial bound, after subtracting \(T\), is at most \(E\), and at most zero when \(c\ge d/4\) by [the scaled diameter test](diameter.md), Section 3.

On the ray from \(C\), the actual bound is
\[
           F(c)+F(1+Y(c+d))-F((1+Y)(c+d)),
\]
where \(Y=\cos\alpha\cos\beta/\cos\gamma\). The corresponding artificial bound replaces the first argument \(c\) and both occurrences of \(c+d\) by \(\bar c\). The difference after subtracting the target is at most
\[
                      Z_{d/2}(c)+d-T .
\]
Indeed the derivative of \(F(1+Ys)-F((1+Y)s)\) is at most \(-F'((1+Y)s)\le2\) by concavity and \((1+Y)s\le1\). For the latter inequality use \(s\le c+d\le1-h\) and \((1+Y)(1-h)=\sin^2\beta\,uk/(1+h)\le1\) with \(u=\cos\gamma/\sin\beta\le1\). The difference is negative, since \(-F''\ge4/3\) below 1, \(F'(1)=-2\), \(2d-T\le1.12d^2\), and
\[
                 Z_{d/2}(c)\le d-\tfrac23d(m+3d/4).
\]
When \(c<d/4\) the difference is at most \(-L_1\) by monotonicity of \(Z_{d/2}\). Also, independently of the artificial comparison, the true cost at \(C\) minus \(T\) is at most \(Z_d(c)-T\le-L_0\). The opposite paired partition has the interchanged estimates.

Put \(e=\max(E,0)\) and \(r=e/(L_1+e)<1/2\). If both original ray masses are at least \(r\), the comparison proves the result. For either paired partition an unfavorable excess of at most \(e\) on one ray comes with a gain of at least \(L_1\) on the other.

If a ray has smaller mass, say the ray from \(C\), increase its mass to \(r\) and use \(1-r\) on the other ray. This still works for \(AB|C\), since the artificial bound for that partition improves when moving mass to \(C\). For \(A|BC\) the true excess on \(A\) alone is at most \(-L_0\), and the cost of any partition on any ray is at most 3 by the disk bound \(F(s)\le1\) on \([0,1]\). Thus the weighted excess is at most \(-(1-r)L_0+3r<0\) by (1). For the separate partition the original mixture had true excess at most \(-L_0\). The new mixture adds mass at \(C\) by taking a convex combination of the original mixture and the pure ray from \(C\), with coefficient at most \(r\) on the latter. So the same estimate works. This finishes the comparison.

## 3. Scalar details

Write \(q=\sqrt d\), \(m=q n\) with \(n=\sqrt{2-d}\). We have
\[
 2d-T\le1.12d^2,\qquad
 E\le d^2(1/3+d/15+d^2/70).
\]
The first follows from \(2d-T=\sum_{j\ge2}2d^j/(j(j-1))\) by bounding from degree four on by \(d^4/(6(1-d))\), the second from Section 3 of [the scaled diameter test](diameter.md). As \(F(s)=\pi\sqrt{s(1-s)}-F(1-s)\) and \(F'\ge-2\) below 1, we get
\[
 \frac{L_1}q\ge
 \frac\pi2\left(\sqrt{3(1-3d/4)}-\sqrt{1-d/4}\right)-1.12q^3.
\]
From the same diameter test, \(U(s)=2s-F(1-s)\) has positive Taylor coefficients starting with \((2/3)s^2+(4/15)s^3+(16/105)s^4\). Hence
\[
 \begin{aligned}
 L_0&=T-2d+U(d/2)+U(m+d)-U(m+d/2),\\
 \frac{L_0}{q^3}&\ge \frac{2n}3+(2/3-1.12)q
       +\frac25 q(n+3q/4)^2+\frac{32}{105}q^2(n+3q/4)^3 .
 \end{aligned}
\]
For the last two terms bound the derivatives of the cubic and quartic at the interval midpoint from below in the averaged sense by convexity. The small check [shrink.py](shrink.py) partitions \(0\le q\le0.55\) in steps of \(0.01\). Termwise endpoint bounds, rounding square roots outwards at scale \(10^{-6}\), and \(\pi>3.14\) give (1). In particular the product of the displayed lower bounds exceeds \(3(1/3+d/15+d^2/70)\) by at least \(0.078\).
