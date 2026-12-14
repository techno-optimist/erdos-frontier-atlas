# Central sectors on the second and third counting circles

This is a companion to Section 3 of arc.md. With \(q=e^{-ih^3}\) and \(u=-ih^3 e^{1+ih^3/2}z\), we verify \(E_q(z)\ne0\) on
\[
 u=\exp\big((m+iy)h^2\big),\qquad
 0<h\le H,\qquad |y|\le Y
\]
for the two triples
\[
 (m,H,Y)=(19/10,13/32,49/4),\qquad (5/2,1/4,25/2).
\]
This check covers only these central sectors. Counting all zeros inside either circle additionally requires exclusion on the remaining arguments.

Use equation (D) and the test (E) of arc.md. The incoming ray is \(x=-t\) and the outgoing ray is \(x=(1+i\beta)t\), \(t\ge0\). The shift \(a\) and slope \(\beta\) are as follows.

| \(y\) range | \(a\) | \(\beta\) |
|---|---|---|
| \([-Y,-7]\), \(m=19/10,\ h\le11/32\) | \(5/2\) | 1 |
| \([-Y,-7]\), \(m=19/10,\ h\ge11/32\) | \(17/8\) | 1 |
| \([-Y,-7]\), \(m=5/2\) | 3 | 1 |
| \([-7,-2]\) | \(7/4\) | 1 |
| \([-2,Y]\) | 0 | \(3/4\) |

Always \(ah<1\), so the incoming ray in the original integral is at strictly negative imaginary part. The outgoing slopes are positive. The same Gaussian deformation and boundary limit apply.

## Uniform estimates

Put \(W=\exp(-ah+mh^2)\). Bounds for its derivatives of orders zero through four are \(1.37,3,14,72,426\). For \(a>0\) use \(W\le1\) and \(|2mh-a|\le3\). For \(a=0\) use \(W\le1.37\) and \(2mh\le1.55\). Both follow from the stated ranges. Equation (E) uses the corresponding bounds with \(r\ge|x|\),
\[
 \begin{aligned}
 M_{hh}&=36r+12r^2+\tfrac52 r^3+r^4/4+r^5/32,\\
 M_{hx}&=12+7r+\tfrac32r^2+r^3/4,\\
 M_{hxx}&=7+3r+\tfrac34r^2 .
 \end{aligned}
\]
These follow from the integral formulas in arc.md. In particular \(|U|\le7,\ |U'|\le12,\ |U''|\le426/12\), and \(|V'|\le7,\ |V''|\le24\). The bounds on the third and fourth spatial derivatives of \(P\) used there are unchanged.

## Absolute tails

We integrate through \(t=16\). Both tails together, including Jacobians, contribute less than \(1/32\). Write \(v=ht\).

On the incoming ray the real exponent is
\[
 -(1-ah)t/h^2+W\sin v/h^3.
\]
For \(v\le2\), necessarily \(h\le1/8\). Since \(W>2/3\) there, \(\sin v\le v-2v^3/15\) gives the bound \(7t-4t^3/45\). For \(v\ge2,\ h\le1/8\), use \(1-ah-W/v\ge1/8\) (separating \(a=0\) from the shifted paths). This gives a bound \(-8t\).

For \(h\ge1/8\), let \(g(h)=16h(1-ah)-W\). It is concave. At the endpoints of each allowed interval one checks
\[
 g(h)>0.24\quad(1/8\le h\le11/32),\qquad
 g(h)>0.30\quad(11/32\le h\le13/32).
\]
Here and below restrict to the rows of the table in their actual ranges, with the first interval ending at \(1/4\) for \(m=5/2\). For clarity the closest endpoints are \(m=19/10,\ (a,h)=(5/2,11/32)\) where \(g>0.243\), and \((17/8,13/32)\) where \(g>0.31\). These elementary inequalities also follow by Taylor expansion of \(W\) through degree 12 in its exponent, with error below \(10^{-8}\). Since \((1-ah)/h^2>0.82\), replacing \(\sin v\) by 1 gives a linear bound from \(t=16\) of slope at most \(-0.82\) and initial value at most \(-4.4\). The incoming tail is thus below \(0.016\) in all cases.

On the outgoing ray the real exponent is
\[
 -\beta t^2/h+(1-ah)t/h^2-W e^{-\beta v}\sin v/h^3+\beta y t.
\]
For \(v\ge2\) this is bounded above by
\[
 -\frac{t^2}{h}\left(\frac34-\frac1v-\frac{1.37 e^{-3v/4}}{v^2}\right)+9.375t,
\]
since \(y\) is negative when \(\beta=1\). On \([2,4]\) the parenthesis exceeds \(0.17\), and \(t/h=t^2/v\ge64\). For \(v\ge4\) the parenthesis exceeds \(0.49\) and \(t/h>39\). Both give an upper bound \(-1.5t\).

For \(0\le v\le2\) use
\[
 e^{-\beta v}\sin v\ge v-\beta v^2+c v^3,
 \qquad c=\begin{cases}1/5&\beta=1,\\ 11/100&\beta=3/4.\end{cases}
\]
The first case was proved in arc.md. For the second, multiply the nonnegative cubic Taylor lower bounds of each factor. The cubic coefficient is \(11/96\), and the terms of degree four and above sum to \(v^4(14-12v+3v^2)/256\ge0\). Thus the real exponent is bounded by
\[
 -Ut+\beta(W-1)t^2/h-cW t^3+\beta y t .
\]
For the shifted paths \(U\ge0,\ W\le1,\ y\le-2\). Otherwise \(W\ge1,\ W-1\le3h^2,\ U\ge0\). These again give at most \(-1.5t\). This proves the combined tail bound, using \(|1+i\beta|\le\sqrt2\).

## Replay

The program counts.cpp uses the same Simpson half-width \(1/32\), real intervals, complex exponential algorithm and parameter estimates as arc.cpp. The absolute outward padding is \(10^{-200}\). Real parts below \(-300\) use an absolute exponential bound \(10^{-125}\). For the \(\varphi_k\) series the argument bound is enlarged to 10. Summation through power 64 still leaves a tail below \(10^{-25}\), also for \(\varphi'_3\). For \(W\), Cauchy's bound \(|c_j|\le10^7/2^j\) on \(|h|=2\) and \(h\le13/32\) keep all previous coefficient truncation allowances valid.

The grid in \(y\) has width \(1/16\) except on the second row of the table, where it has width \(1/64\). For \(m=19/10\), subdivide \([0,11/32]\) into 128 equal parts except for 64 on \([-7,-2]\). Subdivide \([11/32,13/32]\) into 32 equal parts except for 64 on \([-Y,-7]\). For \(m=5/2\) subdivide \([0,1/4]\) into 128 equal parts except for 64 on \([-7,-2]\). The program encloses \(19/10\) by interval division.

    c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off counts.cpp -o counts
    ./counts

The 122,496 cells pass (E). The largest observed ratio of the total error to the lower bound on the center modulus was below \(0.564\).
