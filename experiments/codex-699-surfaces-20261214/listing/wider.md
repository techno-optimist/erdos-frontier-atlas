# Larger multipliers below the sixth-root threshold

This strengthens the large-multiplier part of [unified.md](unified.md).
We use the same boxes and the same reduced convention. Put
$$
 x_*=0.19999,\qquad u_*=0.1133,\qquad p=0.19998 .
$$

**Proposition.** In a box with $x\ge x_*$ and
$u+(x-x_*)/2\ge u_*$, a superset of the bad rows can be listed
deterministically in $O(H^p(\log H)^{O(1)})$ bit operations.

The key choice is to change the degrees after computing the first
equation. To project away the multiples of one of its factors we can
use *any* coefficient lattice containing the factor. A larger lattice
improves this projection even if its own first equation would have
factors of inconvenient degrees.

## 1. Parameter region

If $SU\le H^p$, enumerate $s,a$ directly as in Section 2 of
[listing.md](listing.md). Otherwise use
$$
 \begin{aligned}
 \alpha&=1-x-u-\Delta, & \chi&=1+x-\Delta,\\
 \sigma&=1-3x-2u-3\Delta, & \beta&=\sigma+u.
 \end{aligned}
$$
As in unified.md, $\Delta\ge-O(1/\log H)$ and
$\beta\ge p-O(1/\log H)$ even on empty boxes. Define
$$
 X_1=x-x_*,\qquad U_1=u-u_*+X_1/2,\qquad
 L=1-3x_*-u_*-p=0.08675 .
$$
Up to $O(1/\log H)$ in the parameters it suffices to use the tetrahedron
$$
 X_1,U_1,\Delta\ge0,\qquad 5X_1/2+U_1+3\Delta\le L.              \tag{1}
$$
In particular $\chi$ is bounded away from zero. In the coordinates
$(X_1,U_1,\Delta)$ call the origin $O$, and the three axis vertices
$X,U,G$, in that order. Write $M_O,M_X,M_G$ for the midpoints of
the edges from $U$ to $O,X,G$. Cut (1) by $U_1=L/2$. The lower
polytope has vertices $O,X,G,M_O,M_X,M_G$ and the upper one has
vertices $M_O,M_X,M_G,U$. The exact inequalities for real boxes differ
only by enlarging the right side of (1) and decreasing the lower bound
on $\Delta$ by $O(1/\log H)$. This moves the vertices of each piece
by $O(1/\log H)$. The actual cut and all scale tests can use integer
power comparisons.

Use Sections 1 and 2 of unified.md to write
$$
 q=s/a=Q_0 t^3,\qquad A=Z(t+\delta E),\qquad
 t=t_0+\rho T,\qquad 0\le T,E\le1 ,
$$
where $Z=H^\alpha$, $Q_0=Z^3/H^2$, $\delta=12H^{-\chi}$ and
$\rho=2^{-\lceil p\log_2H\rceil}$. Use the same $O(H^p)$ parts,
$1/8\le t_0\le4$. As there, use direct listing if $\delta>1/8$,
which requires bounded $H$.

## 2. Two degree choices

For degrees $(D,I)$ use the lattice of coefficient vectors in $T,E$
of
$$
 C_{D,I}P=U^D P\big(Q_0 t^3,Z(t+\delta E)\big)
$$
over integral polynomials $P(q,A)$ of bidegree at most $(D,I)$.
Here $U=H^u$ is the box scale. Put $N=(D+1)(I+1)$ and
$$
 \begin{aligned}
 w(j,k)&=p j+\chi k,\\
 B(D,I)&=\tfrac12 (D+1)(I+1)(D\beta+I\alpha),\\
 V(D,I)&=B(D,I)-\Omega(D,I),
 \end{aligned}
$$
where $\Omega$ is the sum of the $N$ smallest weights in
$0\le k\le I,\ 0\le j\le3D+I-k$. In the notation of unified.md
the covolume bound is $O(H^{V(D,I)})$.

**First equation.** Take $(D,I)=(17,6)$. The bound below gives
$V(17,6)<0$ uniformly. Thus LLL gives a nonzero integral polynomial
vanishing on the desired points of the part. Factor it over
$\mathbb Q$. The factors in $q$ alone give boundedly many rational
values, handled directly by primitivity of $s,a$ and cubic recovery.

**Second equation.** Fix a primitive irreducible factor $F$ of
degrees $(m,J)$, $0\le m\le17,\ 1\le J\le6$. In the nonzero
coefficient of $A^J$ let $h$ be the *largest* exponent of $q$
present for $U_1\le L/2$, and the *smallest* for $U_1>L/2$.
In either piece we know the coefficient of $q^h A^J$ is a nonzero
integer, and all columns with $A$-degree $J$ beyond that endpoint
may be omitted in the lower norm calculation.

Take the new degrees $(D,I)=(20,10)$ and set
$d=D-m,\ i=I-J,\ n=(d+1)(i+1)$. Project away all multiples of $F$
in this new lattice using Sections 3–4 of unified.md. For a minor
$\mathcal B_F$ on the possible columns of the factor and
$\mathcal B'$ on the full multiplier rectangle of degrees $(d,i)$,
define
$$
 \begin{aligned}
 L_F&=J\alpha+(m-h)u+h\sigma-\max_{\mathcal B_F} w(j,k),\\
 L'&=B(d,i)-\sum_{\mathcal B'} w(j,k),\\
 V_F&=V(20,10)-n L_F-L'.
 \end{aligned}                                                 \tag{2}
$$
The minors refer to the fixed integer matrix with entries
$$
       \binom{r}{k}\binom{3b+r-k}{j}
               \quad\text{in row }(j,k)\text{ and column }q^b A^r
$$
and zero for $r<k$. Their selection is given below.

The bounded inverse of the first minor and the nonzero endpoint
coefficient give $\|C_{m,J}F\|\gg H^{L_F}$, in either direction
of the column order. The second minor gives multiplier covolume
$\gg H^{L'}$. Multiplication by $C_{m,J}F$ increases this lower
bound by a factor $\gg H^{n L_F}$ by the unit-sphere argument in
unified.md. These are all multiples in the new lattice, since their
separate degrees add, and they form a saturated sublattice by Gauss's
lemma. The projected covolume is therefore $O(H^{V_F})$.

By (2) and the checks below $V_F<0$ uniformly, including $m=0$.
In each of the two reductions the required norm cutoff is
$2^{-D}/\sqrt M$ with the *current* degree $D$ and number
$M=\sum_{k=0}^I(3D+I-k+1)$ of coefficient rows. The projected
vector lifts to an integral polynomial $G$ not divisible by $F$.
On $F=0$ the removed component evaluates to zero. Multiplying the
remaining evaluation by $(a/U)^{20}$ therefore gives an integer
of modulus less than one at every desired point on $F=0$. Solve
the coprime pair $F=G=0$ as in unified.md for each factor.

The first lattice has 126 columns and the second has 231. The
larger degrees do not affect the bounded-height and bit complexity
arguments there. Test the two norm cutoffs exactly and use the
same direct fallback at bounded $H$.

## 3. Exact vertex calculation

Run the standalone standard-library check

~~~~
python3 -IB wider.py
~~~~

For each fixed $m$ put the columns in order of increasing $A$-degree
$r$. Within each $r$ take the powers of $q$ in increasing order in
the lower piece, decreasing order in the upper piece. The possible
factor columns are exactly the resulting prefix ending at $(h,J)$,
using all earlier rows of $A$-degree less than $J$. Use increasing
order for all multiplier rectangles.

To obtain minors for all prefixes with first degree bound $m$, use
the ambient degree $(m,10)$ in increasing order and $(m,6)$ in
decreasing order. Sort the coefficient rows by
$p j+(1+x_*)k$, breaking ties by $j,k$. For speed the checker takes
at most the number of ambient columns plus 16 of these rows. Process
the columns in order, eliminating against the preceding pivot columns
modulo the prime $65537$. Choose the earliest remaining nonzero row in
each new column. The checker verifies successful elimination for
every column. At each prefix the chosen rows therefore give a
nonsingular square minor over the rationals. They are valid also in
the smaller row set for that prefix, since rows outside it are zero
on every column of the prefix. The resulting selections are fixed
on each piece of (1).

For fixed $m,J,h$ expression (2) is convex piecewise affine. Indeed
$-\Omega$ is the maximum of finitely many affine functions, as is
the row maximum in $-L_F$. All slopes are bounded independently of
$H$. Thus the rounding in (1) affects the exponents by
$O(1/\log H)$, and one checks only the indicated vertices. For
$V(17,6)$ in order $O,X,G,U$ the results are
$$
 -30219/100000,\quad -5352837/50000,\quad
 -306467/3125,\quad -6300147/50000 .
$$
For (2) the maximum at each vertex across all 1,026 triples
$(m,J,h)$ is as follows.

| Order | Vertex | Maximum $V_F$ | $(m,J,h)$ |
|---|---|---:|---|
| Increasing | $O$ | $-8339/12500$ | $(3,1,2)$ |
| Increasing | $X$ | $-4462039/100000$ | $(2,1,2)$ |
| Increasing | $G$ | $-2178589/75000$ | $(2,1,2)$ |
| Increasing | $M_O$ | $-379497/100000$ | $(4,1,4)$ |
| Increasing | $M_X$ | $-555693/25000$ | $(3,1,3)$ |
| Increasing | $M_G$ | $-458867/30000$ | $(4,1,4)$ |
| Decreasing | $M_O$ | $-6166619/200000$ | $(3,1,1)$ |
| Decreasing | $M_X$ | $-1498443/25000$ | $(3,1,1)$ |
| Decreasing | $M_G$ | $-6757279/120000$ | $(3,1,1)$ |
| Decreasing | $U$ | $-183624/3125$ | $(5,1,5)$ |

The script checks 2,541 increasing and 1,197 decreasing prefix minors,
using integer exponents scaled by a common denominator. As controls,
reusing the first degrees in the projection at $O$, using increasing
order at $U$, or omitting the restriction on the factor support at
$O$ makes the corresponding upper bound positive. The three maxima
are $274101/50000$, $16411/3125$, and $4205241/100000$.
