# A carry construction beyond the golden ratio

Let \(g(k)\) denote the maximum number of coprime consecutive divisor
pairs among squarefree integers with \(k\) prime factors. Then
\[
 g(k)\gg\lambda^{k/6},\qquad
       \lambda=\frac{19+\sqrt{329}}{2},\qquad
       \lambda^{1/6}=1.62729184785\ldots.
\]
The simpler version in [audit.md](audit.md) already gives \(7^{1/4}\),
which exceeds the golden ratio. Both are constructive. They use disjoint
adjacencies, without requiring all their common translates to be adjacent.

## How to read one digit

Use six ordinary atoms in one position. The possible subsets have
integer leading sums from \(0\) through \(53\), from weights
\[
       a=(1,2,4,8,16,22).
\]
Sums 22 through 31 each have two representations. All others have one.
Thus we can choose which side of each tie is used. Take the second
weights
\[
       b_P=(1,2,4,8,16,1),\qquad b_Q=(1,2,4,8,16,32).
\]
At a tied sum \(x\), omitting 22 gives a second sum \(x\).
Including 22 gives \(x-21\) for \(P\) and \(x+10\) for \(Q\).
The pair of sums identifies every subset, and second sums lie in \([0,63]\).

For a digit type \(E=P,Q\) let \(A_E(x)\) be the subset at leading sum
\(x\) maximizing the second sum, and \(B_E(x)\) the minimizing one.
To add the digit \(t_P=10\) or \(t_Q=43\), enter with carry \(i\)
and leave with carry \(j\), both in \(\{0,1\}\). Count the starting
digits \(x\) such that
\[
  y=x+t_E+i-54j\in[0,53],\qquad
  A_E(x)\cap B_E(y)=\varnothing .
\]
This gives matrices with rows indexed by \(i\), columns by \(j\).
\[
       M_P=\begin{pmatrix}8&3\\16&5\end{pmatrix},\qquad
       M_Q=\begin{pmatrix}5&16\\3&8\end{pmatrix}.
\]
For hand checking, the full list of accepted starting digits is below.

| Type | In | Out | Starting digits |
|---|---:|---:|---|
| P | 0 | 0 | 0, 2, 6, 8, 10, 12, 16, 20 |
| P | 0 | 1 | 44, 46, 48 |
| P | 1 | 0 | 0, 1, 2, 5, 6, 8, 9, 10, 11, 12, 13, 16, 17, 19, 20, 21 |
| P | 1 | 1 | 43, 44, 46, 47, 48 |
| Q | 0 | 0 | 0, 1, 3, 4, 5 |
| Q | 0 | 1 | 11, 12, 13, 16, 17, 19, 20, 21, 22, 23, 24, 27, 28, 30, 31, 32 |
| Q | 1 | 0 | 0, 2, 4 |
| Q | 1 | 1 | 10, 12, 16, 18, 20, 22, 26, 30 |

## Turn the digit pairs into neighboring divisors

For \(r\ge 1\), take \(2r\) positions, alternating \(P,Q\) from the least significant
upwards. Write \(E_j\) for the type at position \(j\), \(0\le j<2r\).
Use \(12r+1\) integer weights. Put \(H=64^{2r}\) and
\(T=\sum_j t_{E_j}54^j\).
The ordinary weights in position \(j\) and the one special weight are
\[
      2H\,54^j a_i + 64^j (b_{E_j})_i,\qquad 2HT-H .
\]
An ordinary subset sum has form \(2H X+e\) with \(0\le e<H\).
The base-54 digits of \(X\) and base-64 digits of \(e\) determine the
subset position by position. No carry occurs within either representation.

In the full ordering of subsets, those using the special weight at a
given leading value \(Y\) lie in \([2HY-H,2HY-1]\). Ordinary sums there
lie in \([2HY,2HY+H-1]\). These intervals for successive leading values
are disjoint, in the indicated order. Every sum is distinct.

For \(Y=X+T\) with no final overflow, the last special sum of the
\(Y\)-block and its first ordinary sum are consecutive. The former
maximizes the second digits independently at the digits of \(X\).
The latter minimizes them at the digits of \(Y\). Hence exactly the
accepted digit strings give disjoint pairs at these boundaries.
Different \(X\)'s give different boundaries. Carries inside the
addition of \(T\) are allowed. Initial and final carries are zero.

The count of such pairs is consequently
\[
 (M^r)_{00},\qquad
 M=M_PM_Q=\begin{pmatrix}49&152\\95&296\end{pmatrix}.
\]
Its first values including \(r=0\) are \(1,49,16841,\ldots\).
The eigenvalues of \(M\) are the squares of
\((19\pm\sqrt{329})/2\), since the trace is 345 and the determinant
64. The coefficient of \(\lambda^{2r}\) in the count is
\((49-64/\lambda^2)/(\lambda^2-64/\lambda^2)>0\).

Use the prime realization and monotonicity in [limit.md](limit.md),
Section 1. Equivalently choose for every weight \(u\) a prime between
\(2^{ku}\) and \(2^{ku+1}\), where \(k=12r+1\). All strict subset
comparisons survive. Distinct prime subsets identify divisors and
disjointness is coprimality. Padding with primes larger than the previous
product covers arbitrary \(k\) and gives the stated estimate.

## What the example uses

Binary digits alone give a useful check. Their two one-atom carry
matrices are \(\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\)
and \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\)
for shifts 0 and 1. The alternating product has Perron root
\(\varphi^2\). In the six-atom example the deliberate overlaps at
22 through 31 allow opposite tie choices in alternate positions. The gain
is small per atom but exponential in the number of positions.

This construction bounds a maximum with a prescribed number of prime
factors. It spends very large primes to realize the order. The same
estimate is not asserted under a size bound on the integer.
