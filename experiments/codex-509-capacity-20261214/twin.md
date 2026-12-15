# Alternate end of the two-contact proof

Use [the two-contact comparison](focal.md) through formula (3)
and the two moment expansions there. We give a second way to
complete that argument. It avoids the derivative estimate on the
displacement. The price is a separate [corner estimate](edge.md)
when one contact comes very close to the endpoint.

We use the following inequalities, the last two with either row of the table.
\[
 0<e_n/10\le d_n\le 9e_n/50,\qquad
 \sum_{n\ge1} d_n S^{2n-2}\ge D,\qquad
 \sum_{n\ge1} e_n S^{2n-2}\le E.                                \tag{4}
\]
\[
  \begin{array}{c|cc}
       S & D & E\\\hline
       1 & .0562 & .4608\\
       .96 & .0463 & .384
  \end{array}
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
The remaining indices are checked directly. Write
\(c_j=4^{-j}\binom{2j}j=\sum_{k>j}b_k\), as follows from
\(b_k=c_{k-1}-c_k\) and \(c_j\to0\).
The tail of the \(e_n\) sum in (4) past \(N\) is at most
\(S^{2N}c_{2N}/2\). For \(S=1\) the tail of the \(d_n\)
sum is at least \((1-r_*)c_{2N+1}/4\) by pairing the decreasing
\(b_k\) from \(k=2N+2\) on. For \(S=.96\) discard the positive
tail. The first 50 terms and these bounds are checked in the
function coefficients in [twin.py](twin.py).

### Two ranges for the moments

In (3), replace \(1/g\) by 1 in the \(E_s\) term. In the other
term replace \(g\) by its value at the sign change of \(D_s\).
Both replacements give upper bounds. At the sign change \(g\ge1\)
and the unweighted integral against \(\sqrt u\,D_s\) is negative.
Therefore
\[
              I_s-I_0\le \pi\sum_{n\ge1}(ze_n-d_n)s^{2n}.
\]
The same inequality holds for \(s=1\) by dominated convergence.
Near zero use \(A'\ge1,\ B'\ge u^2,\ (1-s)/B'\le1/(2u)\)
in the real part of \(D_s\), and \(u^{3/2}E_s=O(u^{-1/2})\).
At infinity \(D_s,E_s\) are uniformly \(O(u^{-4})\).

For \(z\le1/10\) the series is nonpositive by (4). For
\(z\ge9/50\) all coefficients are nonnegative. Whenever \(s\le S\)
use \(s^{2n}\le s^2 S^{2n-2}\), (4) and \(\pi<22/7\).
The series is affine in \(z\), so linear interpolation between
the bounds at \(1/10\) and \(9/50\) gives, for \(z\ge1/10\),
\[
 I_s-I_0\le s^2 F_S(z),\qquad
 F_S(z)=\begin{cases}
  \frac{22}7(Ez-D),& z\ge9/50,\\
  \frac{25}2(z-1/10)F_S(9/50),& 1/10\le z<9/50 .
 \end{cases}                                                    \tag{5}
\]
Using \(S=.96\) when possible is useful because the positive
higher powers can then be bounded much more tightly.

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

Since \(s\le1/z-1\), it suffices by (5) to prove
\[
       -I_0>\min\{S^2,(1/z-1)^2\}F_S(z)
\]
whenever \(s\le S\). The function vertical in [twin.py](twin.py)
checks this in two ranges.

* For \(S=1\), take \(1/5\le R\le2/5\).
  The minimum slack exceeds \(0.009\).
* For \(S=.96\), take \(1/5\le R\le2\).
  The minimum slack exceeds \(0.024\).

It partitions \(R\) in steps of \(1/1000\) and \(w\) in steps of \(1/1024\). Both fractions in (6) decrease in \(R\). For each rectangle use the right \(R\) endpoint and the right \(w\) endpoint in the first fraction. In the second use the left \(R\) endpoint, the right \(w\) endpoint for the numerator and the left or right \(w\) endpoint in the denominator according as the upper numerator is nonnegative or negative. Sum the lower bounds, check positivity, then multiply by a lower bound for \(\sqrt R\). Use the right \(z\) endpoint for \(F_S\) and the left one for
the factor \(\min\{S^2,(1/z-1)^2\}\). Each bound is in the
required direction since \(F_S\) is nonnegative and increasing.

### The corner

It remains only to check \(s>.96,\ z>1/5\). Here
\[
     v=\frac yx=\frac{1-s}{1+s}<\frac1{49}<.021,\qquad
     .39<z(1+s)=\frac{Rx}2\le1 .
\]
The [corner estimate](edge.md) proves \(I_s\le0\) throughout
this range. Together the estimates prove (2) at the second
endpoint and finish the proof of (1).

Run both standard-library checks in the same directory.

~~~
python3 -IB twin.py
python3 -IB edge.py
~~~

They use rational arithmetic, integer division with directed
rounding, and integer square roots at scale \(10^8\)
where indicated in the code.
