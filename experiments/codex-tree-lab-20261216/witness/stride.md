# A second replay with integer weights

[The trees and the fourteen intervals](README.md) are the inputs.
Here we check each inequality again and bound the ratios themselves.
For every rank $k$ in every reported block, **including the two
neighbors** for the ratio test, we find

$$
 \frac1{80}<\frac{i_k}{i_{k-1}}<\frac1{78}.
$$

So the counts are falling very fast. Within each block the factor by
which they fall gets smaller at every step. [A slower fall](fall.html)
lets you inspect the change of ratios, the drop factor and the
contributions from the two states of the center.

## One scale per subtree

Write $A=79322905705$, $B=10^9$. Give a set of size $k$ in an
$n$-vertex tree weight $A^k B^{n-k}$. Let $V,U$ be the generating
polynomials of these weights by size, restricted to sets that omit
or include the root respectively. The seed is $(B,Ax)$. Attaching
a new root to $d$ disjoint copies gives

$$
  V'=B(V+U)^d,\qquad U'=AxV^d .
$$

Use seven single attachments for the rest of the path, then $h$
double attachments and a final triple attachment. At each step we
have integer coefficient rows $v,u$ and upper bounds $m,n_+$ such
that for some common scale $S>0$,

$$
 0\le v\le V/S,\quad 0\le u\le U/S
 \quad\text{coefficientwise},\qquad
 V(1)/S\le m,\quad (V(1)+U(1))/S\le n_+ .
$$

Start with exact rows and totals, $S=1$. Round the rows
$B(v+u)^d,Axv^d$ down after division by $2^b$, and the totals
$Bn_+^d,Bn_+^d+Am^d$ up after the same division. The invariant follows
by positivity with $S'=S^d 2^b$. We need never store $S$.
The shift $b$ keeps roughly 124 bits in the larger total. We trim
zero ends, recording the first surviving rank.

At the end use the row $c=v+u$ and the discrepancy
$E=n_+-\sum c_j$. The error at **any** rank lies between zero and
$E$, since every error is nonnegative and their sum is at most $E$.
For three consecutive entries $l,m',r$ test
$lr>(m'+E)^2$ at a break and $(l+E)(r+E)<(m')^2$ at each exterior
neighbor. In both comparisons the scale and the geometric weight
cancel. For the ratio also test

$$
 80 Bm'>A(l+E),\qquad 78 B(m'+E)<Al .
$$

This time the weight ratio is $A/B$, hence the extra factors.
All strict comparisons are between integers.

## One product per polynomial power

Each coefficient of $p^d$ for a nonnegative integer row $p$ is at
most $p(1)^d$. Choose a decimal block with as many digits as that
bound, concatenate the padded entries in increasing order of rank
and take one integer square or cube. There are no carries between
blocks. Reading the product from the left with zero padding gives
exactly the coefficients in increasing order, by polynomial
multiplication with the first entry in the most significant block.
We use Python's `decimal` with precision sufficient for the entire
product and traps for rounding and inexact operations. A separate
sum check recovers $p(1)^d$.

## Replay and figure data

From this directory with Python 3.9+ and the standard library, run

~~~sh
python3 -IB stride.py 25
python3 -IB stride.py --check-page
~~~

The second command repeats the proof, checks the signs at the
additional plotted ranks, then compares all fourteen rounded sample
sets to the embedded data. Use `--samples` to print the profiles as
one JSON object per line. The chart uses rounded approximations
for display. A line connects samples for orientation. The proof
checks **every** rank in each block and both neighbors, and makes
no assertion about the signs in the unsampled gaps farther out.
Four one-step changes to the endpoints of the first block must be
rejected. The [other replay](README.md#replay) uses conditional
probabilities, a different activity and a different error estimate.
