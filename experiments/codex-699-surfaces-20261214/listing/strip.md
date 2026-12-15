# Restricting the local expansion on the cubic surface

The congruence determinant improves by taking a collection of monomials with a common bound on degree in one local coordinate. In the notation of the two-determinant argument, this replaces \(\alpha/8+\eta\) by
\[
               r=\frac{1-13x/8-31u/16}{59/10}.                \tag{1}
\]
We only need this when it saves something. Under \(x\ge1/5\), \(u\ge0\) and \(3x+2u\le1+O(1/\log H)\), the numerator lies between \((1+41x)/32-O(1/\log H)\) and \(0.675\). Thus \(r\) stays bounded away from zero and \(r<0.115\) for sufficiently large \(H\).

## Surface and coordinates

For a fixed \(a\) use \(a'=a/2^{2t}\), \(H'=H/2^t\), \(l=\ell/2^t\). The odd integral variables \(A,B,l\) satisfy
\[
 d B^2 l^2 + a'A(2AB+1)=d(H')^2,\qquad AB+1=Hv,
\]
where \(d,a'\) are odd and \(H'\) is even. The archimedean weights for \(A,B,l\) are \(\alpha=1+x-b,\ b=2x+u+\Delta,\ c=1-b-\log_H(2^t)\) respectively. In particular \(b+c\le1\). We have \(\Delta\ge-O(1/\log H)\). Use
\[
                 Y=Bl,\qquad z=AB+1.
\]
These estimates hold also for empty boxes passing the filters of the [listing argument](listing.md). Indeed \(b\le(1+3x+u)/3+O(1/\log H)\), and \(\log_H(2^t)\le u/2+O(1/\log H)\) since \(2^{2t}\le a<2U\). Hence \(\alpha\ge2/3-u/3-O(1/\log H)\) and \(c\ge1/4+x/4-O(1/\log H)\). All three weights are bounded above and bounded away from zero for sufficiently large \(H\). Skip values with odd two-adic valuation of \(a\), and use direct search on the finite range of failed positivity or parity tests for the scales.

These are birational coordinates. In fact
\[
 A=\frac{d(Y^2-(H')^2)}{a'(1-2z)},\qquad B=(z-1)/A,\qquad
 l=Y/B.
\]
Partition \(Y\) into odd residue classes modulo \(2^m\), where \(m=\lceil r\log_2 H\rceil\). Then \(Y-Y_0\) is divisible by \(2^m\) and \(z\) by \(2^{h-1}\), with \(h-1=\log_2 H-O(1)\).

## Choosing monomials

Let \(R\) be a sufficiently large fixed positive multiple of four. As before use only \(A^i B^j l^k\) with \(j<2\) or \(k<2\). They are linearly independent on the surface since its leading monomial in lexicographic order with \(l\) first is \(B^2 l^2\). For each integer
\[
                  -R/2\le E<3R
\]
take exactly \(R\) columns with \(2i-2j+3k=E\) as follows.

* If \(E\ge0\), take the possibilities \(j<2,\ k\ge2\), retaining only the first \(R\) in lexicographic order if necessary. There are \(E/3+O(1)\) retained. For each \(j\in\{0,1\}\) the index \(k\) runs from 2 to \((E+2j)/3\), subject to \(k\equiv E\bmod 2\), and \(i=(E+2j-3k)/2\).
* Fill the remaining places with \(k=0\) for even \(E\) and \(k=1\) for odd \(E\), taking consecutive \(j\) starting at the smallest nonnegative value making \(i=j+(E-3k)/2\ge0\).

There are \(N=n_0 R^2\) columns with \(n_0=7/2\). Put \(J=R/4+2\). Multiply the evaluation row by the odd unit \((Y^2-(H')^2)^J\) in the two-adic calculation. The new entries are constant odd units times
\[
  (Y^2-(H')^2)^{J+i-j+k}Y^k
  (1-2z)^{-i+j-k}(1-z)^{j-k}.
\]
Here \(i-j+k=(E-k)/2\ge -J\) for both groups of columns. Thus every entry is a polynomial in \(Y\) of degree \(2J+E<n_0R+4\) times a rational function in \(z\) regular with integral coefficients at zero.

## Upper bound on real size

Write \(\Sigma\) for the sum of the archimedean weights \(\alpha i+bj+ck\) of the **original** columns. For negative \(E\) the weight sum is
\[
       (\alpha+b)R^2/2-bER/2+O(R).
\]
For nonnegative \(E\), the \(j<2,\ k\ge2\) layer has weights
\(\alpha E/2+(c-3\alpha/2)k+O(1)\) with \(k\) of total density one up to \(E/3\). Its sum is \(\alpha E^2/12+c E^2/18+O(R)\). The remaining columns contribute
\[
   \frac{\alpha E}{2}(R-E/3)+\frac{\alpha+b}{2}(R-E/3)^2+O(R).
\]
Summing over both ranges gives
\[
\begin{aligned}
 \Sigma/R^3
 &=\frac{\alpha+b}{4}+\frac{b}{16}+2\alpha+\frac{b+c}{2}
             +O(1/R)\\
 &\le \frac74 + 1-\frac{13x}8-\frac{31u}{16}
             +O(1/R+1/\log H).
\end{aligned}
\]
The first formula uses the intervals \([-1/2,0]\) and \([0,3]\) in \(E/R\). The second uses \(b+c\le1\), \(\alpha=1+x-b\), and \(b\ge2x+u-O(1/\log H)\). Thus the archimedean estimate for a maximal determinant of unscaled rows is \(O_R(H^\Sigma)\).

## Lower bound from the residue class

Expand the unit-scaled entries in \(Y-Y_0,z\). Each product with indices \(i',j'\) has valuation at least \(m i'+(h-1)j'\), and **only** indices \(0\le i'<n_0R+4\) occur. Consequently the valuation of every maximal determinant is at least the sum of the \(N\) smallest such weights in this strip. The original determinant has the same valuation because every row multiplier is odd.

Divide these weights by \(\log_2 H\). The resulting sum, divided by \(R^3\), is
\[
 \frac{n_0}{2}+\frac{n_0^2r}{2}
               -\frac{n_0^3r^2}{24}+O(1/R+1/\log H).
\]
Indeed in coordinates \(I=i'/R,\ J'=j'/R\) we sum \(rI+J'\) over the part of the strip \(0\le I\le n_0,\ J'\ge0\) below \(rI+J'=1+n_0r/2\). The cut stays strictly above \(J'=0\) at the right edge and its area is \(n_0\). The integral is obtained by integrating \(\big((1+n_0r/2)^2-r^2 I^2\big)/2\) over \(I\). The lattice count differs from \(N\) by \(O(R)\) from boundary squares, each of bounded scaled weight. Restoring the exact number of terms and the \(O(1/\log H)\) error in the slopes gives the stated estimate uniformly.

The coefficient \(n_0^2(1-n_0 r/12)/2\) exceeds \(5.91\) throughout \(0<r\le0.115\). By (1) this gives a positive uniform margin over the real exponent. Taking \(R\) large enough, then \(H\) sufficiently large, proves vanishing and gives the same bounded-degree plane curve reduction as before, now in \(O(H^r)\) classes.

For effective listing use the scaled dual of the lattice in the [listing argument](listing.md). Generate it before dualization from the expansion rows in the indicated strip and the full precision lattice. It contains the unscaled evaluations since each unit multiplier can be inverted modulo the precision. Thus the original archimedean bounds are used in the scaled dual. The previous search over truncation sizes applies with \(R=4,8,\ldots\) instead, testing the exact strip index bound each time. The first successful \(R\) is uniformly bounded. For instance a safe precision is \(1+N(m+h)\), and the first \(N\) strip weights can be read with \(0\le j'<N\). All series coefficients are explicitly given by binomial expansion. Formula (1) uses rational linear expressions in the scale exponents, so class sizes are computable by integer comparisons.

## Example schedules

These intermediate bounds use the [first listing algorithm](listing.md). The [final schedule](unified.md) improves them.

* For counting and expected listing take \(x_*=0.2133,\ u_*=0.0992\), and the twelve-column partition exponent \(0.2132\). As before use the congruence argument for \(u+(x-x_*)/2\le u_*\). Its exponent is
\[
          u+r+\max(x,1-3x-2u)/6 <0.21292 .
\]
Both branches increase in \(u\) and decrease in \(x\), so substitution at the corner suffices. On the other side with \(SU>H^{0.2132}\), the seven exponents of the twelve-column determinant have maximum \(-0.0027\) up to rounding, attained at \(i=3\) at the corner. The bounds are \(u\le0.1469,\ \log_H S\le0.1617,\ 5u-4x\le-0.1187\) up to rounding. This reserves enough margin for constant lattice exponents \(10^{-5}\) and all subpower costs. It yields \(X^{2133/12133+o(1)}=O(X^{16/91})\).
* For a deterministic superset via the [degree-fifteen lemma](fifteen.md), take \(x_*=0.22375\). If \(SU\le H^{x_*}\), enumerate \(s,a\) directly. Otherwise \(u\le1-x_*-3x+O(1/\log H)\). Both branches of
\[
       u+r+\max(x,1-3x-2u)/5
\]
increase in \(u\) and decrease in \(x\). At \(x=x_*,\ u=1-4x_*=0.105\) the exponent is less than \(0.22314\). This computation presumes a deterministic rectangular curve listing procedure and gives a total exponent \(179/979\) up to logarithmic factors.
