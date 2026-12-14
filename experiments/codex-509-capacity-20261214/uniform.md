# A 2.05 bound for two-component lemniscates

**Proposition.** For two disjoint nondegenerate plane continua \(E,F\),
one or two closed discs cover \(E\cup F\) with total radius at most
\[
 \frac{41}{20}\,c(E\cup F),
\]
where \(c\) is logarithmic capacity. Thus 2.05 suffices in
[Erdős problem 509](https://www.erdosproblems.com/509) for every
two-component monic unit lemniscate, which has capacity one.

For a later argument reaching the desired constant 2, see
[the two-component proof](two.md). The
[two-interval comparison](https://itsdavis.com/solved-conjectures/results/erdos-509-disk-covering/two-continua/)
by OpenAI Codex, Astra25 codex2-1, curated with
[Cinna Davis](https://itsdavis.com/), gives 2 for diametral support.
[The companion argument](cover.md) gives 2 for another class with
three supporting points. Here we use two equilibrium probabilities,
one on an entire component and the other on a smaller continuum
containing a specified point of the opposite component.

## 1. Projection comparison

We use the positive convention for logarithmic energy,
\(I(\mu,\nu)=\iint\log|z-w|\,d\mu(z)d\nu(w)\).
Thus the equilibrium probability \(\omega_S\) of a continuum \(S\)
has self-energy \(\log c(S)\). Write \(m_S=\int z\,d\omega_S(z)\).
The continuum lies in the disc of center \(m_S\) and radius \(2c(S)\),
as recalled in [the companion note](cover.md).

By [Baernstein, Laugesen and Pritsker, Theorem 2](https://publish.illinois.edu/rlaugesen/files/2023/07/BaernsteinLaugesenPritsker4.pdf#page=2),
for any line, the orthogonal projection of \(\omega_S\) is dominated
in convex order by the equilibrium probability of the interval of
radius \(2c(S)\) centered at the projection of \(m_S\). This is the
stated theorem after translation, scaling and rotation.

In particular suppose two continua have capacities \(t/2,\ell/2\)
and their centroids are separated by at least \(b>t+\ell\).
Their mutual equilibrium energy is at least
\[
 \frac1{(2\pi)^2}\int_0^{2\pi}\!\int_0^{2\pi}
       \log(b+\ell\cos v-t\cos u)\,du\,dv.
 \tag{1}
\]
Indeed project onto the line through their centroids. Projection
can only decrease distances, and the projected intervals are disjoint.
For fixed coordinate on either interval, the logarithm of distance
is concave in the other coordinate. Apply the cited theorem to its
negative in turn for each measure, extending the convex functions by
their endpoint tangents if needed. Finally moving the two comparison
intervals closer together to separation \(b\) only lowers this integral.

## 2. Geometry

Normalize lengths so that
\[
 \min\{R,2c(E)+2c(F)\}=1,
\]
with \(R\) the radius of the smallest enclosing disc of the union.
The left side is a cover cost, so it suffices to exclude
\(c(E\cup F)<C:=20/41\).

A supporting diameter would contradict this assumption by the
two-interval comparison or by the connected diameter bound. Hence the
enclosing circle has three vertices of an acute triangle, with two in
one component, called \(E\), and one in \(F\). Indeed the center lies
in the convex hull of the contact set by minimality, so three contacts
suffice. If they were all in the same component its enclosing radius
would already force capacity at least \(1/2\).

Normalize the center to 0 and take the contacts to be
\(R e^{2iu},R e^{-2iv}\) in \(E\) and \(B=-R\) in \(F\), where
\(u,v>0,\ u+v<\pi/2\). The two-interval comparison gives
\[
 c(E\cup F)\ge\min\{c(E)+c(F),d/4\}
\]
for each distance \(d\) from \(B\) to either contact in \(E\).
This particular inequality also follows from (4) of [cover.md](cover.md)
by shrinking the model interval if needed. Therefore
\(2R\cos u,2R\cos v<4C\). Set
\[
 s=8C^2-1,\quad h=\sqrt{1-s^2},\quad
 t=2c(E)<2C,\quad D=1+s-\sqrt{t^2-h^2}.
\]
We claim \(h\le t\) and \(|B-m_E|\ge D\).

Write \(m_E=x+iy\). Both contacts are within distance \(t<R\)
of \(m_E\), so their scalar products with \(m_E\) are positive.
The argument of \(m_E\) thus belongs to
\((2u-\pi/2,\pi/2-2v)\), giving \(x>0\).
Choose the contact whose imaginary part has sign opposite to \(y\),
either one for \(y=0\). Its real part is at most \(Rs\) by the
cosine bounds. Consequently
\[
 t^2\ge R^2+x^2-2Rs x.
\]
Hence \(t\ge Rh\ge h\) and \(x\ge Rs-\sqrt{t^2-R^2 h^2}\ge D-1\),
proving the claim.

## 3. A trial energy with one free weight

Let \(\ell=(1-t)/2\). Take a subcontinuum \(S\subseteq F\)
through \(B\) of capacity \(\ell/2\), possible since
\(2c(F)\ge 1-t\). For path images this follows by continuity of capacity
along initial portions of a traversal starting at \(B\).
For arbitrary continua, use outer approximations of \(F\) by finite
connected unions of grid squares as in [cover.md](cover.md). The
following lower bound for \(c(E\cup S)\) then passes to \(c(E\cup F)\)
by outer continuity.

Since \(|B-m_S|\le\ell\), the centroid separation is at least
\(D-\ell>t+\ell\). In fact \(D>1\) since \(t<1\).
By (1), \(I(\omega_E,\omega_S)\) is bounded below by
\[
 \log(t/2)+ \frac1{2\pi}\int_0^{2\pi}
  \operatorname{arcosh}\frac{D-\ell+\ell\cos v}{t}\,dv.
\]
Here we used the elementary arcsine average
\(\int\log(y-t\cos u)\,du/(2\pi)=\log(t/2)+\operatorname{arcosh}(y/t)\)
over a full period for \(y>t\), obtained by factoring the expression
on the unit circle.

The last average of the inverse hyperbolic cosine is at least
\[
 J=\tfrac14\left[
   \operatorname{arcosh}(D/t)
   +2\operatorname{arcosh}((D-\ell)/t)
   +\operatorname{arcosh}((D-2\ell)/t)\right].
\]
Indeed before integrating in \(u\) in (1), pair \(v\) with \(v+\pi\).
The pair average becomes
\(\tfrac12\log((D-\ell-t\cos u)^2-\ell^2\cos^2v)\).
As a function of \(\cos^2v\) this is concave. The chord between 0
and 1 is a lower bound, and those endpoints receive equal weight
since the mean of \(\cos^2 v\) is \(1/2\).

Put \(K=\log(2C/t),\ L=\log(2C/\ell)\), both positive on
\(h\le t<2C\). The scalar inequality
\[
 J>K+\sqrt{KL}
 \tag{2}
\]
suffices. In fact the self-energies less \(\log C\) are \(-K,-L\)
and the mutual energy less \(\log C\) is at least \(J-K\).
Mixing the two probabilities in proportion \(\sqrt L:\sqrt K\)
gives energy greater than \(\log C\), the desired contradiction.

## 4. Scalar verification

Run `python3 -IB uniform.py`. The verifier covers \([h,2C]\) by
942 closed rational intervals using recursive bisection. On a cell
\([a,b]\), it uses \(D(b)\) as a lower bound, \((1-a)/2\) as an
upper bound for \(\ell\) and \(b\) as the maximum divisor for the
three inverse hyperbolic cosines. It uses \(K(a)\) and \(L(b)\)
for the two upper bounds. Thus a lower bound on \(J-K\) need only
be positive with square greater than the upper bound on \(KL\).
The initial lower endpoint is \(h\) rounded down to a multiple of
\(10^{-15}\), and the verifier checks that all three arguments exceed
one before computing their lower bounds. The right endpoint \(b\)
used under the radical in \(D(b)\) always satisfies \(b\ge h\).

All arithmetic uses rational numbers and integer square roots.
For \(\operatorname{arcosh} x\) use
\(\log(x+\sqrt{x^2-1})\). To enclose a logarithm reduce the argument
by powers of two to \(1\le x\le2\), then put \(z=(x-1)/(x+1)\).
Use
\[
 \log x=2\sum_{j=0}^{15}\frac{z^{2j+1}}{2j+1}
       +\text{remainder},\qquad
 0\le\text{remainder}\le\frac{2(1/3)^{33}}{33(1-1/9)} .
\]
The same formula encloses \(\log 2\) directly. For the repeated
evaluation the script floors \(z\), successive powers and quotients
to a grid of \(10^{-15}\). Each power has error at most four grid
units by induction, since the previous error is multiplied by at
most \(1/9\), replacing \(z^2\) costs at most one grid unit, and
flooring adds at most one more. The added 500 units cover the
roundings and remainder. The comparison in (2) passes on every cell.
