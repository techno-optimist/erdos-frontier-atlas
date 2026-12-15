# A disk cover of total radius less than 2.4

**Proposition.** For every monic polynomial \(P\) of degree \(n\ge1\),
the set \(\{|P|\le1\}\) admits a finite cover by closed disks with
total radius less than
\[
 C_*=\exp\left[\frac{\pi}{2}\int_0^{\pi/2}
            \left(\frac1{x^2}-\frac{\cot x}{x}\right)dx\right]
     <\frac{12}5 .
 \tag{1}
\]

[Erdős problem 509](https://www.erdosproblems.com/509) asks for 2.
The general comparison is with the bound 2.59 from
[Pommerenke, *Einige Sätze über die Kapazität ebener Mengen*, 1960,
Satz 3](https://doi.org/10.1007/BF01360168).
The point here is to use the area enclosed by polynomial level curves
when estimating their covering cost. The planar comparison shapes
are lenses bounded by two circular arcs.

## 1. A perimeter estimate with an area term

For \(0\le y\le1\) define
\[
 J(y)=\arcsin y+y\sqrt{1-y^2}.
\]
Let \(L,A,R\) be the perimeter, area and circumradius of a convex
body in the plane. Then
\[
 L\ \ge\ \lambda A+\frac2\lambda J(\lambda R)
 \qquad (0<\lambda\le1/R).
 \tag{2}
\]
Scale first to \(R=1\). The center of the minimal disk is in the
convex hull of the contact set, since otherwise a small motion toward
that set would decrease the containing radius. Choose two or three
contacts whose convex hull contains the center. The consecutive half
angles \(\alpha\) at the center are at most \(\pi/2\) and sum to
\(\pi\), with two half angles of \(\pi/2\) for a diameter.

Rotate one consecutive pair to \((\pm\sin\alpha,\cos\alpha)\).
Let \(A_0\) be the area of the cap of the body above that chord and
\(L_0\) the length of its boundary arc there. For \(\lambda<1\) the
vector field
\[
 (\lambda x,\sqrt{1-\lambda^2 x^2})
\]
has length 1 and divergence \(\lambda\) throughout the disk.
The divergence theorem on the cap, keeping the flux through its
chord, gives
\[
 L_0\ \ge\ \lambda A_0+
       \int_{-\sin\alpha}^{\sin\alpha}\sqrt{1-\lambda^2 x^2}\,dx
     =\lambda A_0+\lambda^{-1}J(\lambda\sin\alpha).
\]
For a straight boundary chord the inequality is immediate with
\(A_0=0\). The remaining area is the sum of the triangles from
the center to the chords, each of area \(\sin\alpha\cos\alpha\).
Thus \(L-\lambda A\) is at least the sum over the half angles of
\[
 F(\alpha)=\lambda^{-1}J(\lambda\sin\alpha)
                     -\lambda\sin\alpha\cos\alpha.
\]
Writing \(v=\sqrt{1-\lambda^2\sin^2\alpha}\), one finds
\[
 F''(\alpha)=-2\sin\alpha\,(v-\lambda\cos\alpha)^2/v\le0.
\]
As \(F(0)=0\), summing its chord lower bound gives at least
\(2F(\pi/2)\). This proves (2) by continuity and scaling.

The same inequality holds for a rectifiable Jordan curve with its
enclosed area and the circumradius of its closure. Its convex hull
has the same circumradius, no smaller area, and no larger perimeter.
For the last assertion, the total variation of each projection of
the closed curve is at least twice the corresponding width. Integrate
over directions using the Cauchy perimeter formula.

## 2. Several components

Suppose a finite disjoint family of Jordan domains has total boundary
length \(L\), total area \(A\), and sum \(S\) of the individual
circumradii. For \(0<y\le1\) use (2) on each with
\(\lambda=y/S\). Since \(J(0)=0\) and \(J'(v)=2\sqrt{1-v^2}\)
decreases, the sum of the \(J\) terms is at least \(J(y)\). Hence
\[
 L\ \ge\ \frac{y A}{S}+\frac{2 S}y J(y).
 \tag{3}
\]
If \(S\ge H>0\) and \(0<A\le\pi H^2\), the right side increases
with \(S\) on \([H,\infty)\), since \(2J(y)/y\ge\pi\).
In particular, setting \(a=A/H^2\),
\[
 L/H\ \ge\ ya+2J(y)/y.
\]

Parametrize \(0<a\le\pi\) by
\[
 a=a(\phi)=\frac{2(\phi-\sin\phi\cos\phi)}{\sin^2\phi},
 \qquad 0<\phi\le\pi/2 .
\]
This runs from 0 to \(\pi\) increasingly, since
\(a'(\phi)=4(\sin\phi-\phi\cos\phi)/\sin^3\phi>0\).
Taking \(y=\sin\phi\) gives
\[
 L/H\ \ge\ B(a):=\frac{4\phi}{\sin\phi}.
 \tag{4}
\]
A lens of circumradius \(H\) with two equal circular arcs each
subtending angle \(2\phi\) at its own circle center has exactly
this normalized area and perimeter.

## 3. Integration along the polynomial levels

Write \(g=n^{-1}\log|P|\), \(K_t=\{g\le t\}\), \(A(t)=|K_t|\),
and let \(L(t)\) be the length of the level curve at a regular value.
There are only finitely many critical values for \(0\le t<\infty\).
Each regular level consists of finitely many smooth Jordan curves
with disjoint interiors, by compactness, regularity and the maximum
modulus principle. The area is continuous even across critical levels
since every level has planar measure zero. At regular levels,
\[
 A'(t)=\int_{g=t}\frac{|dz|}{|\nabla g|},\qquad
 \int_{g=t}|\nabla g|\,|dz|=2\pi .
\]
The first identity follows by normal motion of the level curves.
For the second, integrate the outward normal derivative of \(g\),
using the contribution \(2\pi k/n\) of each zero of multiplicity \(k\).
Cauchy–Schwarz and the planar isoperimetric inequality now give
\[
 2\pi A'(t)\ge L(t)^2\ge 4\pi A(t).
 \tag{5}
\]
It follows that \(e^{-2t}A(t)\) is nondecreasing. Monicity implies
its limit at infinity is \(\pi\), by sandwiching \(K_t\) between
disks of radii \(e^t\pm O(1)\). In particular \(A(t)\le\pi e^{2t}\).

Suppose no finite disk cover of \(K_0\) costs less than \(H=C_*\).
For every regular \(t>0\) the circumdisks of the components of \(K_t\)
give such a cover of \(K_0\), so their radii sum to at least \(H\).
Let \(t_*>0\) be the first time \(A(t_*)=\pi H^2\). This exists since
\(0<A(0)\le\pi\) and \(A(t)\to\infty\). The area upper bound gives
\(t_*\ge\log H\). But putting \(a=A(t)/H^2\), (4) and (5) imply
\(a'\ge B(a)^2/(2\pi)\) up to that time, off the finite critical set.
Integrate on the regular intervals and use continuity at their endpoints.
As \(a(0)>0\), this yields
\[
 t_*<\int_0^\pi\frac{2\pi}{B(a)^2}\,da
 =\frac\pi2\int_0^{\pi/2}
       \left(\frac1{\phi^2}-\frac{\cot\phi}{\phi}\right)d\phi
 =\log H.
\]
This contradiction proves the covering assertion. In fact one of the
regular levels used above supplies the finite cover.

## 4. The numerical constant

The [cotangent partial fractions](https://dlmf.nist.gov/4.22#E3)
give, by geometric expansion and nonnegative termwise integration,
\[
 \log C_*=\sum_{j\ge0}
      \frac{\zeta(2j+2)}{(2j+1)\,2^{2j+1}} .
\]
For \(j=0,1\) use \(\zeta(2)=\pi^2/6,\ \zeta(4)=\pi^4/90\),
also obtained by comparing the first terms in the cotangent expansion.
For \(j\ge2\) use
\(\zeta(2j+2)\le\zeta(6)\le 1+2^{-6}+3^{-6}+1/(5\cdot3^5)<1.018\).
Thus, with \(p=355/113>\pi\),
\[
 \log C_*
 <\frac{p^2}{12}+\frac{p^4}{2160}
      +1.018\left(\frac1{160}+\frac1{896}
                        +\frac4{3\cdot9\cdot512}\right)
 <0.87536
 <2\sum_{j=0}^4\frac{(7/17)^{2j+1}}{2j+1}
 <\log(12/5).
\]
This proves the claimed bound without numerical quadrature.
