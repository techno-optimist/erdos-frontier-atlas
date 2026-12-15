# Overlapping binary digits

For the squarefree maximum $g(k)$ we obtain
$$
 g(k)\gg \lambda^{k/6},\qquad
 \lambda^4-21\lambda^3+33\lambda^2-15\lambda+2=0,\quad
 19.3329229329<\lambda<19.3329229330 .
$$
Thus the growth rate in [limit.md](limit.md) satisfies
$$
              \gamma\ge\lambda^{1/6}>1.6382603484.
$$

Use a base-48 positional system with a six-bit binary digit at each
position. The possible values $0,\ldots,63$ overlap the next position.
One flag per word will remember whether the lower positions can supply
an extra carry. This lets the most significant differing position
decide which representation is used in a tie.

## 1. Order and boundary pairs

Fix $r\ge1$. Put
$$
 Q=64^r,\qquad L=\sum_{j=0}^{r-1}48^j,\qquad
 S=63L,\quad W=42L,\quad T=S-W=21L.
$$
Take $6r+1$ positive integer weights. For $0\le j<r$ and $0\le i<6$
the ordinary weights are
$$
                2Q\,48^j 2^i+64^j(-2)^i,
$$
and the special weight is $2QT-Q$. An ordinary subset has leading
sum $X=\sum_j n_j48^j$, where $n_j$ is the integer represented by
the selected bits in position $j$. Its weight is
$$
 2Q X+\sum_j 64^j b(n_j),\qquad
 b(n)=\sum_{i=0}^5(-2)^i\,\operatorname{bit}_i(n).
$$
Here $b(n)+42=n\mathbin{\mathrm{xor}}42$, since $42=2+8+32$.
Consequently the second sum, after a fixed translation, gives a
one-to-one encoding by base-64 digits in $[0,63]$. Its range has
width $Q-1$, and the highest differing position decides comparisons.
The ordinary block at leading value $Y$ and the special block
translated from leading value $Y-T$ are therefore disjoint, with
the special block immediately before the ordinary one whenever both
occur. Blocks at different $Y$ are ordered, and all sums are distinct.

Write $D(X)$ for the ordinary subset maximizing the second sum at
leading value $X$, whenever such subsets exist. If $X+Z=W$ then
the ordinary subset complementary to $D(Z)$ minimizes the second sum
at leading value $S-Z=X+T$. The last special subset and the first
ordinary subset of this block are consecutive. They are disjoint
exactly when
$$
                              D(X)\subseteq D(Z).                \tag{1}
$$
Different values of $X$ give different boundaries. We count only a
subfamily of these pairs.

## 2. Recovering the two maximizing subsets

Read an ordinary leading sum in base 48 from low to high. If its
next base-48 digit is $x$, the next ordinary six-bit digit $n$ and
the incoming and outgoing representation carries $c,c'$ satisfy
$$
                     n=x+48c'-c,\qquad 0\le n\le63.
$$
Starting with carry zero, only 0 and 1 are possible. After any low
prefix the set of feasible carries contains 0, by taking its ordinary
base-48 digits. Let $f$ flag the feasibility of 1. Then
$$
 f'=1\quad\Longleftrightarrow\quad x\le15
                           \quad\text{or}\quad x=16,\ f=1.       \tag{2}
$$
In fact the digit for outgoing carry 1 must lie at most 63, and
incoming carries 0 and 1 decrease that digit by 0 and 1 respectively.

For each possible outgoing carry $c'\in\{0,\ldots,f'\}$, maximize
$b(x+48c'-e)$ over $0\le e\le f$ giving a legal digit. Call the
unique maximizing $e$ the predecessor. The chosen digit is the
highest in that prefix, so this is the correct choice independently
of the earlier tie values. Its lower prefix must itself be optimal
with outgoing carry $e$. Induction proves that imposing these local
predecessor rules and terminal carry zero recovers exactly the
maximizing representation of a leading sum below $48^r$.

The local state records $(f,c)$. Denote the three possibilities
$(0,0),(1,0),(1,1)$ by $N,L',H'$ respectively. A proposed move
$(f,c)\to(f',c')$ on digit $x$ is legal precisely when (2) holds,
the new carry is feasible, and $c$ is the predecessor calculated
above. Retain the chosen $n$ for the inclusion test.

## 3. The transfer

Take a local state for each of $X,Z$ and an addition carry $i$.
To form $X+Z=W$ the next base-48 digits $x,y$ must satisfy
$$
                        x+y+i=42+48i',\qquad i'\in\{0,1\}.
$$
For each of the 48 choices of $x$, this fixes $y$ and $i'$.
Make both legal moves from Section 2, retaining them if the bits of
the chosen digit of $X$ are a subset of the chosen bits of $Z$.

In order, the reachable states and their transition counts are
$$
 (N,N,0),\quad(L',N,0),\quad(N,H',0),\quad(N,N,1),
 \qquad
 M=\begin{pmatrix}
 5&8&8&3\\
 4&9&7&3\\
 3&5&5&1\\
 3&5&5&2
 \end{pmatrix}.
$$
For example the first row uses the following values of $x$.

| Destination, indexed from zero | Values |
|---|---|
| 0 | 16, 17, 19, 20, 21 |
| 1 | 0, 1, 3, 4, 5, 11, 12, 13 |
| 2 | 27, 28, 29, 32, 33, 35, 36, 37 |
| 3 | 43, 44, 45 |

Begin and end in state 0. This forces both representation carries
and the addition carry to end at zero. Requiring the terminal flags
to vanish also discards some valid boundaries. A path with its
digit choices gives (1). Conversely a fixed $X$ determines every
$x$, hence every $y$ and addition carry. Both flag sequences are
determined forward, and the two representation carries are determined
backward from their terminal values by unique predecessors. Thus
different counted paths give different boundaries.

The count is $(M^r)_{00}$. The characteristic polynomial is the
quartic above. It crosses zero in the stated interval and is strictly
increasing for real arguments at least 19, by differentiation.
Since $M$ is positive, Perron–Frobenius gives this root as the
spectral radius and $(M^r)_{00}\gg\lambda^r$. Realizing the integer
order with prime logarithms and padding by larger primes as in
Section 1 of limit.md proves the bound for all $k$.

## 4. Small checks

Run the standalone standard-library check

~~~~
python3 -IB overlap.py
~~~~

It lists every admissible digit by transition, checks closure and
all matrix entries, computes the characteristic polynomial by signed
permutations and verifies the two root enclosures with rationals.
For one, two and three positions it also enumerates every ordinary
subset and optimizes directly within each leading sum, without the
predecessor rule. The restricted counts are $5,90,1730$, against
$13,257,4973$ successful boundaries before the terminal restriction.
For one and two positions it sorts every actual subset sum including
the special atom and checks these adjacencies. Replacing the signed
digit priorities by the usual binary order or deleting the $x=16$
case of (2) must change the transition calculation.
