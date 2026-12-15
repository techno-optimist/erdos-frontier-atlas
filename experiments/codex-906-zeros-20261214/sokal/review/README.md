# Independent finite calculations

These programs do not import the main checkers. Run each with
Python 3.9 or newer. They are separate from `../verify.py`.

~~~sh
python3 -IB airy_alt.py
python3 -IB signs_alt.py
python3 -IB schur_alt.py
~~~

* `airy_alt.py` brackets the first four positive roots of
  $\operatorname{Ai}(-x)$ using only rational numbers. For
  $I_j=\int_0^\infty t^j e^{-t^3/3}\,dt$, the initial slope of
  $\operatorname{Ai}(-x)/\operatorname{Ai}(0)$ is $I_1/I_0$.
  On $[0,3]$ integrate the Taylor sums of orders 39 and 40.
  For both integrals the tail beyond 3 is at most $e^{-9}/3$ by
  comparison with $t^2 e^{-t^3/3}/3$ there. The Airy equation gives
  the two alternating series checked at the bracket endpoints.
  Sturm comparison with constant coefficient $6.8$ gives the
  spacing used at the end.
* `signs_alt.py` applies Lagrange inversion to $B=vF(q,(1-B)^{-1})$
  with $F$ as in Section 2 of [the reciprocal proof](../inverse.md).
  The coefficient of $v^r$ arising from the term of degree $w$ in
  the second variable of $F^r$ has multiplier
  $\binom{w+r-2}{r-1}/r$. At degree $n$ in $q$ the program sums over
  $1\le r\le n$, hence recovers $v=1$, scaled by $(n!)^2 2^n$.
  All degrees 1 through 255 pass.
* `schur_alt.py` reconstructs the logarithm in the exponential
  formula by set partitions grouped by the block containing 1.
  It verifies the two exact moments through order 79, and rechecks
  closed-disk exclusion by a different Schur recursion. At each step
  let $u,v$ be the constant and leading terms. With $|v|<u$ the
  reduction $B=A-(v/u)A^*$ has the same zero count as $A$ by
  Rouché, where $A^*$ is the reversed polynomial. A boundary zero
  of $A$ is also one of $B$. Rounding the reduced coefficients to
  nearest costs at most half per coefficient. On the way back a
  certified boundary lower bound $L$ on the rounded polynomial
  gives $(L-\text{cost})/(1+|v/u|)$ for $A$ by the triangle
  inequality. Positivity at every step and the same allowance for
  initial rounding certify the check. The integer cost used in the
  descent is at least half the number of retained coefficients.

These calculations check selected inputs. In particular they do
not replace the analytic estimates or the interval arithmetic on the
two arcs.
