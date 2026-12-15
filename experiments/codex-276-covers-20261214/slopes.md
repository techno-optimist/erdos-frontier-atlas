# Independent check on the 17-prime starting pairs

[The optional replay](slopes.py) uses the saturated residue patterns as
input, so the exhaustiveness of that list remains a hypothesis here.
It allows all possible rank increases using private residues, then
re-enumerates the covers for the resulting sets from scratch. It does
not use the reduced two-dimensional lattice bases in the main proof.

For each row of an input cover, the indices modulo its period $L$
covered by that row alone must all survive any restriction to a
smaller congruence class. Their common divisor of differences,
taken together with $L$, must be divisible by the new rank. Indeed
each private index also represents all its translates by $L$.
This common divisor is preserved by the independent digit permutations
of the finite search, because divisibility of a difference by $q^a$
means equality in the first $a$ digits at $q$. For each multiple of
the old rank dividing this common divisor, factor the part of the
corresponding Fibonacci number left after removing repeated gcds
with **all** earlier Fibonacci numbers. This gives the exact possible
prime labels by trial division. Choose distinct labels and retain
each resulting set, without testing its original pattern further.

On each resulting set the replay enumerates actual residue assignments
in rank order with one class per prime. Only translations are factored
out. With current period $M$, the representative of a new class of
rank $r$ can be chosen uniquely in $[0,\gcd(M,r))$ by translating by
a multiple of $M$. The only exclusions are choosing a class removing
no new point, impossible by minimal cardinality, and having remaining
maximal capacities summing to less than the uncovered count. Finally
translate each assignment through its entire period.

Here is the separate check of the height. For each prime $p$, the
chosen index imposes a congruence $\alpha x+\beta y=0\bmod p$ on
the positive starting values. The row is never zero modulo $p$.
Let $X$ be the product of the primes with $\beta=0$ modulo $p$, put
$Z=(\prod p)/X$, and write $x=Xu$. The remaining congruences say
$y=C u\bmod Z$, with $0\le C<Z$ determined by CRT. With
$B=106276436867$ the replay checks $XZ>2B^2$.

We may assume $X\le B$ since $X$ divides the positive first
coordinate. In particular $Z>2B$. For any pair in $[1,B]^2$ write $y=C u-Z h$. Start the Euclidean
algorithm on $(Z,C)$ and stop at the first remainder $b\le B$.
At that stage there is a vector $(Xu_1,\pm b)$ in the congruence
lattice, corresponding to a primitive pair $(u_1,h_1)$ of coefficients
in the basis $(X,C),(0,-Z)$. Indeed start from the rows $(0,1)$ and
$(1,0)$ and perform the Euclidean row operations, reversing signs as
needed. The positive $u_1$ are the denominators of the convergents of
$C/Z$ and the signs of $b$ alternate.

For completeness, let $b_0>B$ be the preceding remainder and $u_0$
the preceding denominator, which is nonnegative. No candidate can have
$0<u<u_1$. Write its coefficient vector in the unimodular basis
of these last two rows. A nonzero coefficient of the preceding row
with the same sign as a nonzero coefficient of the final row has
$u\ge u_1$ or $u<0$. Opposite signs, or the preceding row alone,
give $|y|\ge b_0>B$. With just the last row, positive $u$ is at
least $u_1$. This proves the observation even if the run stops
at the initial $C$. Consequently if $X u_1>B$ no pair works. If
$Xu_1\le B$, any candidate must be collinear with the final vector,
since the absolute determinant would otherwise be at least $XZ$,
yet at most $2B^2$. The final row is primitive in the coefficient
basis, so a coprime positive pair must equal this vector itself.
Test the sign, size and gcd, then verify each surviving pair by
direct recurrence through a period.


## Replay

After compiling the ranked-cover checker in [the classification](minimum.md),
use its plain two-column-pair pattern format.

    ./minimum --patterns > patterns.txt
    python3 -IB slopes.py patterns.txt

The independent calculation gives 22 prime sets and 13,271,040
assignments including all translations. The only positive coprime
pairs at or below height $106276436867$ are the two in
[the start calculation](optimal.md).

## An extra check without saturation

The [rank replay](rankcheck.py) checks the set list independently
of the saturation exchange. It uses [the finite-cover code](primefree.py)
and the lower bound 17. Set the rank cutoff to 270 and relabel
every candidate at every rank as anonymous. With no price ceiling
this disables all deletions of proper multiples in the skip rule.
Skipping the remaining slots of the *same* rank is valid since
these are interchangeable when enumerating rank multisets. The
density, prime-power and symmetry restrictions remain valid for
all irredundant covers. Every 17-prime system must be irredundant.

The rank bound is checked at every branching step. The relaxed
enumeration gives 68 terminal paths and 17 rank multisets. Trial
division now gives the exact labels and their true numbers for
these ranks. One multiset asks for two primes of rank 180, where
only 10783342081 exists. Sixteen rank multisets survive and give
22 prime sets, exactly the earlier list. Each has assignments by
the separate enumeration. In particular there is no need for
a product bound or an assumption of saturation in this check.

    python3 -IB rankcheck.py . patterns.txt

The rank replay is an optional slower check. The directory argument
locates the finite-cover code, and the final path enables comparison
with the private-residue calculation.
