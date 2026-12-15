# Independent audit of the sevenfold, fourteenfold and sixteenfold lifts

The versions of sevenfold, evenseven, fourteen and sixteen reviewed on 14 December passed my checks. I found no mathematical gap in their new lift arguments. I reran all four standard-library interval scripts and separately checked the mixed terms by solving in ordinary powers. I read the earlier geometry and multiplier interfaces as dependencies. This review does not re-certify all earlier seed and multiplier data or make a priority claim.

## Mixed second order by a local contour

Let \(Q_t=Q_0+tA+t^2B+O(t^3)\), where \(Q'_0\) has a zero at \(z_0\) of multiplicity \(r\). On a small enclosing circle, the sum of nearby critical values is the integral of \(Q_t Q''_t/Q'_t\), with the factor \(1/(2\pi i)\). Split the logarithmic derivative using \(\log(Q'_t/Q'_0)\), which is single-valued there for small \(t\), then integrate its derivative by parts. The coefficient at \(t^2\) in the **mean** of the values is
\[
 B(z_0)-\frac{1}{2r}\operatorname{Res}_{z=z_0}\frac{A'^2}{Q'_0}.
\]
At a double point this gives
\[
 B-\frac{A'A''}{Q_0'''}+\frac{Q_0''''A'^2}{6Q_0'''^2}.
\]
This proof also works when the first slope vanishes. In the logarithmic chart of fourteen, the signed factors are \(Q_0'''=iK\) and \(Q_0''''=iJ_4\), giving exactly Section 3. Orbit averages select opposite modes. The mean and any self-paired alternating mode have imaginary first variations, whose products make no real contribution after averaging conjugate groups. For the opposite modes the cross terms produce \(C_{11}\) at simple points and \(C_{12}+C_{21}\) in the first double-point term. The residue at the central cluster gives the stated independent check for \(h_2\). Newton's total contribution at a real middle coefficient is purely imaginary.

## Independent finite calculations

Run `python3 -IB physical.py` in this directory. The script shares the seed enclosures and dyadic primitives with the proofs, avoiding the Fourier decomposition and mixed formulas. It uses the ordinary \(z\)-derivative polynomial factored by all stationary values of \(T=z^m\). Each approximate root \(o\) is certified by Rouché at radius \(10^{-21}\). The nonlinear tail is at most \(3^m\) times the squared radius, since \(|o|<2\). All roots within each orbit are separated. The marked point for \(d\) has uniquely maximal positive real part, hence is the positive real root by conjugation.

The integer preconditioner \(B_*\) may be arbitrary. For a real interval matrix \(A_*\), a bound \(\rho\) for the maximum row sum of \(|I-B_*A_*|\) proves invertibility when \(\rho<1\). Given a guess \(x_0\), first bound \(\|x-x_0\|_\infty\) by \(\|B_*(b-A_*x_0)\|_\infty/(1-\rho)\). Use this bound once more row by row to sharpen the enclosure. All scale factors in this calculation are integer powers of the dyadic mesh denominator.

The six systems have orders \(42,84,91,182,105,210\). Their left defect norms are below \(10^{-12}\). For \(x_\ell=1,\ Y=e_0\) in the original sign convention, at both \(m=7,14\) I get \(3.55435<M/h<3.55436\) at multiplier 14 and \(-960.321<M/h<-960.317\) at multiplier 16, using the quadratic coefficients. The corresponding middle responses are approximately \(-271.007,205.141\) and \(3535.118\). Changing \(x_\ell\) to \(-1\) reverses the mixed term within interval errors, while the cases \(x_\ell=i\), \(x_\ell=0\), and \(Y=0\) give enclosures of zero.

## Further attacks

* For the fourteenfold pole, the cosine quotient identity gives mean \((-1)^q\) on the odd grid, since \(q=j-2\) or \(1\) and both are below \(m\). There is no grid point at \(\pi\). The differentiated sinc remainder is below \((\pi^2+\pi^3/2)/60<.5\). On the even grid the endpoint contribution \((Z(0)-Z(\pi))/m\) cancels from differences. The two consecutive divided differences in the determinant replay are justified by their action on monomials. The \(16(k+1)^2\) allowance covers the two divisions and the normalization by \(p^2\).
* The even extra site need only have continuous, uniformly small displacement from the analytically solved lines. Its scalar contraction is valid because the derivative in its scalar parameter vanishes at zero. The \(\tau^{m-1}\) lower separation dominates the \(O(\tau^{m+2})\) level changes. Modes \(1,m/2-1\) and conjugates suffice to break ties.
* In sixteen the reversal \(Y^\flat=-Y\) is essential since \(F'''(d)<0\). I checked the odd phase adjustment, the extra constant harmonic at \(j=(m-1)/2\) and the \(0.192\) comparison. The endpoint equalities in both parities follow by symmetry. The normalized determinants, signs, exponential coefficient bounds, and conversion from samples by Bernstein's inequality all check.

## Arithmetic strengthening

The 343 claim follows as stated. Every 23-smooth multiple of **35** also works. For the exponent of 2 congruent to \(0,1,2,3\) modulo 4, start respectively at \(7,14,20,7\), reserving a final 8 in the last case. If the exponent of 3 is odd, a 5 remains for a 15 in the first, second and fourth cases. In the third case a 7 remains for a 21. Fill the remaining powers by 16, 9 and the primes from 5 through 23.

Every 23-smooth multiple of **225** works using \(9,18,20,9\) in the same order, again reserving 8 in the last case. A 5 always remains for a 15 if needed. Thus the omitted smooth integers up to \(X\) are \(O((\log X)^7)\), since their exponent of 7 is at most two and at least one of the exponents of 3 and 5 is at most one.
