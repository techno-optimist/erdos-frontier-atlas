# Fractional disk covers on three or four components

For finitely many nondegenerate continua let $R_S$ be the enclosing
radius of those in the nonempty set of indices $S$. The disk cost
$H$ is the least sum over partitions. Consider also a fractional
cover by coefficients $p_S\ge0$ with $\sum_{S\ni i}p_S\ge1$ at each
index, paying $\sum_S p_SR_S$. At optimum we can take all constraints
to be equalities by moving excess weight from $S$ to $S\setminus\{i\}$
for the affected index $i$, discarding the empty set.

## Three components

For any three nondegenerate compact sets (even overlapping),
$$
       2R_{ABC}<R_{AB}+R_{BC}+R_{CA}.                       \tag{1}
$$
Indeed choose a diameter or an acute supporting triangle of the
global disk. If two sets, say $A,B$, contain the support then
$R_{AB}=R_{ABC}$, and $R_{AC}+R_{BC}>R_{ABC}$ by strict merging
of the two disks containing $C$. If the triangle has one point
in each set, its perimeter is at most twice the right side of (1)
and strictly above $4R_{ABC}$ by the sine rule.

The only nonintegral vertex of the fractional equality system on
three indices consists of half weight on each pair. Indeed a vertex
has linearly independent positive columns. A weight-one column
reduces the problem to at most two indices, so assume all positive
weights are less than one. No full column can occur with other columns
since it equals a positive multiple of their weighted sum. Thus each
row has at least two entries in at most three columns of size at
most two, forcing all three pairs. By (1) this vertex is suboptimal.
The covering LP and ordinary disk cover thus have the same value.
By LP duality there exist weights $r_i\ge0$ summing to $H$ with
$\sum_{i\in S}r_i\le R_S$ for every $S$. All clusters of optimal
partitions attain equality.

In particular the three pair partitions cannot all tie by (1).
If $AB|C$ and $A|BC$ tie, the weights must be $r_A=R_A$,
$r_C=R_C$ and $r_B=H-R_A-R_C$. The last is strictly positive since
$R_{AB}+R_{BC}>R_{ABC}\ge H$ by merging the disks sharing $B$.

## A single remaining pattern for four components

For four indices the only possible obstruction to the same conclusion,
up to relabeling, is
$$
             2H>R_A+R_{ABC}+R_{BD}+R_{CD}.                  \tag{2}
$$
The enumeration below uses only the fact that at a vertex the positive
columns are linearly independent. Extend them to a basis by adding
zero-coefficient columns and solve the four equations by Cramer's
rule. After removing integral partitions, the possibilities up to
permutation are

* $A$ at weight one, and $BC,BD,CD$ at one half each.
* $AB,ACD,BCD$ at one half each.
* All triples at one third each.
* $AB,AC,AD$ at one third each and $BCD$ at two thirds.
* $A,ABC,BD,CD$ at one half each.

The first two cases are excluded by (1), grouping $C,D$ together
in the second. For all triples choose one triple containing a support
of the global disk. The other three each contain one of its three
pairs, so (1) again suffices. In the fourth case take a triple
containing a global support. If it is $BCD$, the other three disks
share $A$ and together cost strictly more than $H$. Otherwise suppose
it is $ABC$. Then $R_{AB}+R_{AC}+R_{BCD}>2H$ by (1), while
$R_{AD}+R_{BCD}>H$ by strict merging. This leaves just (2).
The [four-segment construction](fraction.md) realizes (2).

The function `fractional` in [rays.py](rays.py) checks the five possible patterns by Cramer’s rule.
