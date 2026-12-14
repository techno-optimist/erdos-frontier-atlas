# Matching the moduli of critical values does not control disk cost

A tempting approach to the [averaged polynomial estimate](quadratic.md)
is to replace the polynomial by a real-rooted one with alternating
critical values of the same moduli. The hoped-for pointwise upper
bound by the real sublevel lengths fails already in degree three.

Take
\[
 p(z)=z^3-1,\qquad q(z)=z^3-\frac{3}{2^{2/3}}z .
\]
The critical values have modulus one, counting multiplicities, and
\(q\) is the scaled monic Chebyshev polynomial of the first kind.
Set \(s=13/14\), \(R=(27/14)^{1/3}\).

The sublevel of \(p\) lies in the disk of radius \(R\). It contains
three rotated copies of \([R/3,R]\) spaced at \(120^\circ\).
Merge any intersecting disks in a finite cover at no increase in total
radius. Each segment is then covered by one disk. A disk covering all
three outer endpoints requires radius \(R\). Separate disks for the
three require total radius at least \(3(R/3)\). Covering two with one
and the third separately requires at least \((\sqrt3/2+1/3)R\).
Thus the content is exactly \(R\).

For \(q\), let \(a>0\) be the least positive solution of \(q(a)=-s\).
By oddness and the vanishing quadratic coefficient, the three intervals
of the real sublevel have lengths \(a,2a,a\). Hence its disk content
is \(2a\) by the [diameter-disk calculation](quadratic.md).
But \(a<R/2\) since \(q(R/2)<-s\), equivalently
\(3R/2^{5/3}>13/14+27/112\), verified by cubing.
This gives the strict reverse inequality at one level. It leaves the
averaged question intact.
