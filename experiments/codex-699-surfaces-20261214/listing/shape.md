# Varying the number of columns in the fixed-multiplier determinant

This replaces the constant number of columns at each degree in the [shifted strip](shift.md). Use the reduced convention and the filters in [the first listing argument](listing.md), Section 2. Put
\[
 x=\log_H V,\quad u=\log_H U,\quad b=\log_H K=2x+u+\Delta,\qquad
 \tau=\log_H(2^t),\qquad t=\nu_2(a)/2 .
\]
For the small-multiplier branch
\[
                   x\ge x_*,\qquad u+(x-x_*)/2\le u_*               \tag{1}
\]
the following schedules are valid. At fixed \(H\) the expected cost, including enumeration of the multipliers, the mixed projection and exact final row verification, is \(O(H^{p+10^{-5}+o(1)})\) bit operations. The last column gives a lower bound on the determinant margin in billionths before the asymptotic errors.

| \(x_*\) | \(u_*\) | \(p\) | margin |
|---:|---:|---:|---:|
| .20000 | .0888 | .19995 | 3306 |
| .19999 | .0887 | .19995 | 6530 |
| .19999 | .0830 | .19800 | 5138 |
| .19999 | .0805 | .19720 | 10938 |
| .19900 | .0838 | .19895 | 7225 |
| .19830 | .0805 | .19826 | 2992 |

The displayed decimals are exact. Each schedule leaves a strict power saving over \(H^{x_*}\). This result addresses (1) only. The larger-multiplier branch needs a separate argument.

## 1. Local parameters and columns

For a fixed \(a\in[U,2U)\) of even two-adic valuation set \(a'=a/2^{2t}, H'=H/2^t, l=\ell/2^t\). The elementary reductions give odd \(A,B,l\), even \(H'\), odd \(d\) with \(\gcd(d,a')=1\), and
\[
 dB^2 l^2+a'A(2AB+1)=d(H')^2,\qquad Y=Bl,\qquad z=AB+1=Hv .
\]
Use all residue classes \(Y_1\bmod a'\) with \(Y_1^2\equiv(H')^2\bmod a'\), taking \(0\le Y_1<a'\). The [shift argument](shift.md) enumerates these over all such \(a\) in \(O(H^{u-2\tau}(\log H)^{O(1)})\) time for each \(t\). Put \(y=(Y-Y_1)/a'\), an integer of size at most \(H'/a'+1\). Use the weight bounds
\[
 A\ll H^\alpha,\quad B\ll H^b,\quad l\ll H^c,\quad
 |y|\ll H^{1-u+\tau},\qquad \alpha=1+x-b,\quad c=1-b-\tau .
\]
The box filters give \(\Delta\ge-O(1/\log H)\), \(b\le (1+3x+u)/3+O(1/\log H)\), and \(0\le2\tau\le u+O(1/\log H)\). In particular the weights are positive and bounded even in empty cells for large \(H\). These bounds also allow \(x\) just below \(1/5\).

For a positive multiple \(R\) of eight take integers \(-R/4\le E<3R/4\) and write \(e=E/R\). Use standard monomials \(A^i B^j l^k\) with \(2i-2j+3k=E\), nonnegative indices and either \(j<2\) or \(k<2\). Select the following two disjoint groups.

* Use all with \(j<2,\ k\ge2\). Their number is \(R e_+/3+O(1)\), with \(e_+=\max(e,0)\). Indeed for each \(j=0,1\) the index \(k\) has the parity of \(E\) and runs up to \((E+2j)/3\).
* With \(k=0\) or 1 according to the parity of \(E\), use the first \(\lfloor R f(e)\rfloor\) consecutive choices of \(j\) starting at the least feasible nonnegative \(j\). Here
\[
 f(e)=\begin{cases}
  1/4+e/4,&-1/4\le e\le0,\\
  1/4-5e/16,&0\le e\le3/4 .
 \end{cases}
\]
For this group apply the shift
\[
 J=R/8+2,\qquad q=\min(\lfloor i/2\rfloor,j,J+i-j+k),
 \qquad A^iB^j l^k\mapsto A^{i-2q}B^{j-q}l^k y^{2q}.
\]
Use \(q=0\) for the first group. In both groups \(J+i-j+k=J+(E-k)/2\ge0\).

The same independence argument works for any subset of these standard monomials. The only highest-total-degree term of \((a')^2y^2\) on replacing \(Y^2\) by the surface equation is \(-2a'A^2B/d\). Hence each shifted column reduces to its old column times a nonzero constant plus strictly lower total degrees. Reduction by \(B^2l^2\) lowers total degree, and the top terms are standard.

After multiplying the whole evaluation row by the odd unit \((Y^2-(H')^2)^J\), the column is a constant two-adic unit times
\[
 (Y^2-(H')^2)^{J+i-j+k-q} Y^k (Y-Y_1)^{2q}
 (1-2z)^{-i+j-k+q}(1-z)^{j-q-k}.
\]
Indeed \(A=d(Y^2-(H')^2)/(a'(1-2z))\). This expression has degree \(2J+E<R+4\) in \(Y\) and a power series in \(z\) integral at two.

## 2. The two determinant estimates

All integrals below are on \([-1/4,3/4]\). The number of columns is \(N=n_0 R^2+O(R)\), where
\[
 n_0=\int(f+e_+/3)\,de=127/512.
\]
Partition \(Y\bmod 2^m\) with \(m=\lceil r\log_2 H\rceil\), where
\[
 r=p-u+2\tau-\tfrac16\max(x,1-3x-2u).                         \tag{2}
\]
Uniformly \(.04<r<.17\) for large \(H\), using (1) and the filters. By expansion in \(Y-Y_0,z\) the local index is divisible by two to at least the sum of the \(N\) smallest weights
\(m i'+(h-1)j'\) with \(0\le i'<R+4,\ j'\ge0\). Here \(Y_0\) is the center and \(h-1=\log_2 H-O(1)\). In base \(H\), divided by \(R^3\), this sum becomes
\[
 g(r)+O(1/R+1/\log H),\qquad
 g(r)=\frac{n_0^2}{2}+\frac{n_0r}{2}-\frac{r^2}{24}.          \tag{3}
\]
This integrates \(rI+J'\) on \(0\le I\le1,\ J'\ge0,\ rI+J'\le n_0+r/2\). The region has area \(n_0\) since \(r/2<n_0\). As in the [strip estimate](strip.md), there are \(O(R)\) boundary squares, including the change needed to restore the exact count of indices. All their scaled costs are bounded.

For the archimedean sum of column weights, the first group contributes the integral of \(\alpha e_+^2/12+c e_+^2/18\) after division by \(R^3\). In fact the scaled \(k\)'s have density one after combining both values of \(j\), and their scaled cost is \(\alpha e/2+(c-3\alpha/2)k/R+O(1/R)\). In the second group let \(w\) be the zero-based position divided by \(R\), from zero up to \(f(e)\). Then, with \(e_-=\max(-e,0)\),
\[
 i/R=w+e_+/2+O(1/R),\quad j/R=w+e_-/2+O(1/R),
\]
\[
 q/R=\min(w,w/2+e_+/4,1/8+e/2)+O(1/R).
\]
For \(e<0\) replacing \(w+e_-/2\) in the minimum by \(w\) is harmless since \(w/2\) is present. Each unit of \(q\) saves \(u-2\tau-\Delta\), with either sign allowed. The integral of the minimum over \(w\in[0,f(e)]\) is
\[
 \frac{f(e)^2}{2}
 -\frac{(f(e)-e_+/2)_+^2}{4}
 -\frac{(f(e)-1/4-e+e_+/2)_+^2}{4}.
\]
Its integral in \(e\) is \(Q=3837/425984\). The first positive-part expression changes sign at \(4/13\), and the second is positive only for \(e<0\).

Thus the real exponent, normalized as in (3), is \(\mathcal S+O(1/R+1/\log H)\) with
\[
\begin{aligned}
 \mathcal S&=(1+x)\int f^2/2
       +\alpha\int(e_+ f/2+e_+^2/12)
       + b\int e_- f/2+c\int e_+^2/18 - Q(u-2\tau-\Delta)\\
 &=\frac{60151-25129x-49159u-26137\Delta+13038\tau}{1277952}.
\end{aligned}                                                   \tag{4}
\]
All integrands are bounded and piecewise polynomial with fixed pieces, so floors and endpoint choices cost \(O(1/R)\) in the normalized sums.

## 3. Uniform margin and effective listing

In \(g(r)-\mathcal S\) replace \(\Delta\) by zero for a lower bound up to \(O(1/\log H)\). The margin increases in \(\tau\) and decreases in \(u\) since \(g'(r)>.109\) and the \(u\)-slope of (2) is \(-1\) or \(-2/3\). On \(u=u_*-(x-x_*)/2\), it increases with \(x\), since the slope of \(r\) is \(1/3\) or \(5/6\), and \(\mathcal S_x-\mathcal S_u/2<0\). Hence it suffices to check \((x,u,\Delta,\tau)=(x_*,u_*,0,0)\). [shape.py](shape.py) gives the rational comparisons in the table.

In particular a sufficiently large fixed \(R\), followed by large enough \(H\), makes the index exceed the product of the column bounds by a fixed positive power of \(H\). For the actual algorithm use the scaled dual lattice of [the listing argument](listing.md), Sections 3–4. Compute \(m\) by integer comparisons, form the strip expansion rows and the precision lattice at precision \(1+N(m+h)\), and test the exact sufficient ratio \(2^{-N^2}N^{-N}\) with the strip index lower bound. Use the monomial bounds from \(2Z,2K,H/(K2^t),H'/a'+1\) for the respective variables. Try \(R=8,16,\ldots\) through \(\lfloor\log_2 H\rfloor\) and use direct enumeration on failure. The first success is uniformly bounded and any failure is confined to bounded \(H\).

Independence gives a genuine plane equation of bounded degree after the same substitutions, including \(y=(Bl-Y_1)/a'\). Apply Section 5 of the listing argument with the degree-eighteen mixed projection. Its per-class cost is
\[
 H^{10^{-5}+o(1)} \max(V,S,(H/(K2^t))^{1/3})^{1/6}.
\]
The filters bound \(S\ll H^{1-3x-2u}\). Even for \(x<1/5\), we have
\[
 c/3\le(1-2x-u)/3+O(1/\log H)
           \le \max(x,1-3x-2u)+O(1/\log H)
\]
whenever \(x\ge1/6\). For \(u\ge1-5x\) use the first branch. Otherwise \(2-7x-5u>18x-3\ge0\), giving the second. The \(O(H^{u-2\tau+r}(\log H)^{O(1)})\) classes therefore give the asserted total by (2), including the subpower costs and all dyadic cells.
