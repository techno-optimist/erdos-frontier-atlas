# Using both parts of the multiplier in the local determinant

This strengthens the [strip argument](strip.md). Keep all its notation except that we now choose the class exponent \(r\) by (1) below. We use the reduced convention, so \(\gcd(a,d)=1\). Put \(\tau=\log_H(2^t)\). The exponent can be taken as
\[
          r=\frac{1-13x/8-1141u/480+91\tau/240}{59/10}.       \tag{1}
\]
The power \(H^u\) for enumerating multipliers can simultaneously be replaced by \(H^{u-2\tau}\) at fixed \(t\). The resulting sum of the two exponents is largest at \(\tau=0\). In all eligible boxes, including empty ones, \(x\ge1/5,\ u\ge0,\ 3x+2u\le1+O(1/\log H)\) and \(0\le\tau\le u/2+O(1/\log H)\). These give a numerator between \(0.19\) and \(0.675+O(1/\log H)\) for large \(H\), by linear substitution. Thus \(0<r<0.115\) with uniform margins.

## One more small integral coordinate

The surface equation gives
\[
                  Y^2\equiv (H')^2\pmod{a'}
\]
since \(Y=Bl\) and \(a'=a/2^{2t}\) is odd and coprime to \(d\). Split into these residue classes, choosing \(0\le Y_1<a'\) in each. This is inexpensive even deterministically when all \(a\) in the box are handled together. Away from 3, every prime power dividing \(a'\) forces \(Y\equiv H'\) or \(-H'\) since \(H'\) is a power of two times \(1\) or \(3\). At 3 there are at most six possibilities. If \(3\mid H'\), the exponents one and two are immediate, and for exponent \(e\ge3\) divide by 9 and lift either sign for \(Y/3\) modulo \(3^{e-2}\) in three ways. Combine by CRT. Thus there are \(O(2^{\omega(a')})\) classes per \(a'\).

For instance enumerate all pairs of coprime positive factors of the part of \(a'\) away from 3, assigning one sign to each. The total over \(a'\le 2U/2^{2t}\) is \(O((U/2^{2t})\log(2U))\) including the powers of 3 by geometric summation. These pairs can be generated simply by looping over products below the bound and testing gcd. This includes the work of finding all eligible \(a'\) and specifying a residue class. No individual integer factorization is needed.

On the resulting class use
\[
                y=(Y-Y_1)/a',\qquad |y|\le H'/a'+1
                     \ll H^{1-u+\tau}.
\]
This is integral and has a two-adic expansion with unit denominator. We still partition \(Y\) modulo \(2^m\) for the exponent (1).

## Change of columns

Keep the original columns with \(k\ge2\). For \(k<2\), put
\[
     q=\min(\lfloor i/2\rfloor,\ j,\ J+i-j+k).
\]
This is nonnegative by the strip construction. Replace the column \(A^i B^j l^k\) by
\[
                    A^{i-2q} B^{j-q} l^k y^{2q}.
\]
The new columns are independent. In fact on the surface
\[
       (a')^2 y^2=(H')^2+Y_1^2-2Y_1 B l
                         -(a'/d)(2A^2B+A).
\]
The sole term of highest total degree is a nonzero multiple of \(A^2B\). Hence in each changed column the top term is a nonzero multiple of its original standard monomial. Reductions by \(B^2 l^2\) strictly decrease total degree, and the top term needs no reduction since \(k<2\). This proves independence by descending total degree.

After multiplication of the row by the same odd unit \((Y^2-(H')^2)^J\), the exponent of \(Y^2-(H')^2\) is now \(J+i-j+k-q\ge0\). The new factor \((Y-Y_1)^{2q}\) restores precisely the removed degree in \(Y\), so every column still satisfies the same strip restriction. Thus the lower valuation bound and the construction of the dual lattice are unchanged, with the new columns used for all expansions.

## Weight calculation

The drop in upper weight of the column is
\[
           q(2\alpha+b-2(1-u+\tau))=q(u-2\tau-\Delta).
\]
We require no sign assumption on this quantity. The \(\Delta\) term will be covered by keeping the \(\Delta\) in the original sum.

Here
\[
               \sum_{k<2} q=\frac{211}{480}R^3+O(R^2).
\]
For details write \(z_0=E/R\) and let \(p\) be the position in the \(k<2\) part of the column list for this \(E\), divided by \(R\). For \(-1/2\le z_0\le0\), \(p\) runs from zero to one and \(q/R=\min(p/2,1/4+z_0/2)+O(1/R)\). Its double integral is \(5/96\). For \(0\le z_0\le3\), \(p\) runs from zero to \(1-z_0/3\) and
\[
           q/R=\min(p,\ p/2+z_0/4,\ 1/4+z_0/2)+O(1/R).
\]
Integrating the first term alone gives \(1/2\). The second removes
\(\int_0^{6/5}(1-5z_0/6)^2\,dz_0/4=1/10\). The third removes another
\(\int_0^{3/5}(1/2-5z_0/6)^2\,dz_0/4=1/80\). The sum of the two regions is \(5/96+1/2-1/10-1/80=211/480\). These bounded piecewise linear integrands give \(O(1/R)\) errors in the normalized sums.

Retaining \(b+c=1-\tau\) and \(b=2x+u+\Delta\), the old weight sum divided by \(R^3\) was
\[
      \frac74+1-\frac{13x}{8}-\frac{31}{16}(u+\Delta)
                    -\frac{\tau}{2}+O(1/R).
\]
Subtracting the drop gives
\[
   \frac74+1-\frac{13x}{8}-\frac{1141u}{480}
           +\frac{91\tau}{240}-\frac{719\Delta}{480}+O(1/R).
\]
Because \(\Delta\ge-O(1/\log H)\), the same strip estimate with class exponent (1) proves a uniform positive margin in the determinant comparison. For the lattice construction use the rational bound \(H'/a'+1\) for \(y\) in the column scales. The new plane equation is obtained by substituting \(y=(Bl-Y_1)/a'\) along with the original rational coordinates. The independence above guarantees a nonzero equation. All exponents used in the size choices are rational linear functions of logarithmic scales.

## Example schedules

These intermediate bounds use the [first listing algorithm](listing.md). The [final schedule](unified.md) improves them.

For counting and expected exact listing take \(x_*=0.2112,\ u_*=0.1073\), and the twelve-column partition exponent \(0.2111\). For \(u+(x-x_*)/2\le u_*\) the congruence argument costs
\[
           u-2\tau+r+\max(x,1-3x-2u)/6 <0.21060 .
\]
Both branches are increasing in \(u\), decreasing in \(x\) and decreasing in \(\tau\), so the corner suffices. On the other side with \(SU>H^{0.2111}\), the maximum of the seven exponents is \(-0.0045\), attained at \(i=3\) at the corner, up to rounding. We have \(u\le0.1553,\ \log_H S\le0.1518,\ 5u-4x\le-0.0683\) up to rounding. The resulting bound is \(X^{132/757+o(1)}=O(X^{15/86})\).

For the deterministic superset take \(x_*=0.2215\). When \(SU>H^{x_*}\), we have \(u\le1-x_*-3x+O(1/\log H)\). By the same monotonicity the cost exponent with degree fifteen is
\[
         u-2\tau+r+\max(x,1-3x-2u)/5 <0.22086
\]
for sufficiently large \(H\). Use direct enumeration of \(s,a\) otherwise. This yields \(X^{443/2443}\) up to logarithmic factors, in particular \(O(X^{2/11})\). All the strict margins allow the fixed auxiliary exponent \(10^{-5}\) for the rectangular listing.
