# The minimum finite covering integer for Fibonacci-like sequences

Let $a,b$ be positive coprime integers, $x_0=a,x_1=b$ and
$x_{n+2}=x_{n+1}+x_n$. Call $D>1$ a covering integer if
$\gcd(x_n,D)>1$ for every $n\ge0$.

**Proposed theorem, computer-assisted.** Over all such pairs with a
covering integer, the minimum possible $D$ is
$$
  P=1821895895860356790898731230,
  \qquad
  P=2\cdot3\cdot5\cdot7\cdot11\cdot17\cdot19\cdot23\cdot31
      \cdot41\cdot47\cdot61\cdot107\cdot181\cdot541\cdot1103\cdot2521 .
$$
Also, any covering integer has at least **17 distinct prime factors**.
The same minima hold if all $x_n$ must be composite, or if coverage
is required only for sufficiently large $n$.

The upper bound in both statements is
[Vsemirnov's construction (2004), Theorem 1](https://cs.uwaterloo.ca/journals/JIS/VOL7/Vsemirnov/vsem5.pdf#page=2),
with $a=106276436867$ and $b=35256392432$. The product also appears
in [Filaseta and Juillerat (2021), p. 4](https://math.colgate.edu/~integers/graham12/graham12.pdf#page=4).
[Ismailescu and Son (2014), §1](https://cs.uwaterloo.ca/journals/JIS/VOL17/Ismailescu/ism8.pdf#page=2)
highlighted minimizing this product as a route toward small starting
values and left open whether a better covering system could be found.
The lower bounds below concern the finite cover. A larger product
might still give smaller starting values. The question in
[Erdős #276](https://www.erdosproblems.com/276) asks for an
all-composite sequence **without** a covering integer and remains
unresolved by this argument. No priority claim is made.

The computation is small because a cover with few primes must use
short periods, and choices of residues have many permutations which
preserve all the allowed congruences.

## 1. Prime ranks and freedom of residues

We may discard repeated prime factors of $D$. Let $F_0=0,F_1=1$ be
the Fibonacci sequence. The rank $r(p)$ of a prime $p$ is the first
positive $r$ with $p\mid F_r$. This exists because the recurrence
acts invertibly on pairs modulo $p$. Whenever $p\mid x_h$ the next
term is nonzero modulo $p$ by coprimality, and
$x_{h+i}\equiv x_{h+1}F_i\bmod p$ for $i\ge0$. In particular
$p\mid F_i$ exactly at multiples of its rank, by restarting at
each vanishing Fibonacci term. Thus the indices hit by any one
prime form either the empty set or a single residue class modulo
$r(p)$, using periodicity also for the indices before $h$.
For a finite set of primes, eventual coverage is full coverage.

Conversely assign any one class $h_p\bmod r(p)$ to each of finitely
many distinct primes. Prescribe $(x_{h_p},x_{h_p+1})=(0,1)$ modulo
$p$ and run the recurrence backwards modulo $p$. Combine the
residues for the two initial terms by the Chinese remainder theorem.
Choose a positive representative $a$ first. For any prime divisor
of $a$ outside the prescribed set require $b$ to be one modulo
that prime as well. This gives $\gcd(a,b)=1$ and we may take both
$a,b$ larger than every selected prime. Thus any such congruence
cover gives an all-composite example.

It remains to cover the integers by congruence classes, with
**one available class of modulus $r(p)$ per prime $p$**, even when
two different primes have the same rank. Give that class cost $p$.
The two objectives are the number of classes and the product of
their costs.

## 2. Restrictions on an extremal cover

For the first objective choose a cover minimizing the number of
classes and then minimizing the product. For the second choose
a cover minimizing the product. Both choices are irredundant,
and the following two facts hold for each.

1. If $p$ is selected, every cheaper prime $q<p$ with $r(q)\mid r(p)$
   is selected too. Otherwise replace $p$ by $q$ and reduce its
   chosen residue modulo $r(q)$. The replacement covers a superset
   at lower product, by the freedom of residues in §1.
2. Let $L_*$ be the least common multiple of all selected ranks.
   If $q^e$ is the full power of a prime $q$ in $L_*$, $e>0$,
   at least $q$ selected ranks are divisible by $q^e$. Indeed there
   is a residue modulo $L_*/q$ missed by all the remaining classes,
   by irredundancy. It has $q$ lifts modulo $L_*$. A class of rank
   divisible by $q^e$ can hit only one lift.

In particular all prime factors of the ranks are at most the
number of selected classes. More generally if a partial selection
already has a rank divisible by $q^a$, a final cover needs at least
$q$ classes with ranks divisible by $q^a$, even if a higher power
is introduced later.

To rule out cardinality at most 16 we allow up to $n=16$ classes
with no price ceiling. The minimum-product search then needs just
$n=17,18,19,20$, since $P$ is attainable and the product of the
first 21 primes exceeds $P$. For these searches $n$ is the intended
exact cardinality and the ceiling is $P$, inclusive.

## 3. A finite rank table with a checked cutoff

Use $R=180$. For each $2\le r\le R$ having all prime factors
at most 20, start with $F_r$. Remove all factors shared with
$F_d$ for proper positive divisors $d\mid r$, by repeated gcds.
By §1 what is left has precisely the prime factors of rank $r$.
Remove the primes below 5000 by trial division, entering each
one once in the table at its exact price. For the remaining factor
$V$ enter $\lfloor\log_{5000}V\rfloor$ further slots, each at
price 5000. This overestimates the number of remaining distinct
primes of that rank and underestimates their costs. There are
80 known slots and 159 of these supplementary slots. The code
also checks by direct Fibonacci remainders that every prime below
180 has rank at most 180. Thus each rank beyond $R$ has price at
least $R$.

Use increasing rank order, and within each rank increasing price
order. By §2 the primes of each selected rank are taken from a
prefix of the available ones. The supplementary slots represent the
unknown primes in their true order, followed by any excess slots.
No divisibility condition on a different rank will be inferred from
leaving a supplementary slot unused.

At a search node put $L$ equal to the current period, the least
common multiple of ranks chosen so far, initially one. Let $U$
be the set of uncovered residues modulo $L$, initially $\{0\}$.
Let $m$ be the number of places still available. If $U$ is not
empty, any next rank $r$ leading to a solution satisfies
$$
                     r\le\left\lfloor Lm/|U|\right\rfloor .        \tag{1}
$$
Indeed the remaining density $|U|/L$ can be covered by at most
$m$ classes of density at most $1/r$. After the exclusions in
§4, the replay checks before every branching step that the right
side of (1) is at most $R$, **or**, for the fixed-cardinality
product searches, that
$$
                     C R^m>P,                                    \tag{2}
$$
where $C$ is the product of chosen prices. In the latter case
taking the next rank above $R$ is unaffordable, since all remaining
ranks would exceed $R$. This test is essential. The maximal right
sides in (1) at the branching steps for $n=16,17,18,19,20$ are
respectively $75,270,231,95,98$.

## 4. Exclusions before branching

Let the list of remaining slots be $T$. In the searches with ceiling
$P$ use the list of their prices augmented by $m$ prices $R$ for
possible ranks beyond the table. The product of its cheapest $m$
prices times $C$ cannot exceed $P$. Also delete any slot whose price,
multiplied by $C$ and the product of the cheapest $m-1$ prices,
exceeds $P$. Using a slot twice in such a lower bound only weakens
the exclusion.

For a remaining rank $r$ put $g=\gcd(r,L)$. The amount of $U$ a
single new class can cover, measured per period $L$, is at most
$$
       V_r=\frac gr\max_{0\le h<g}
                        \#\{u\in U:u\equiv h\bmod g\}.
$$
Indeed each matching residue has $r/g$ lifts to the new period
$Lr/g$ and exactly one is hit. To bound all ranks beyond the table
use $m$ additional slots of capacity $L/R$ apiece. If the largest
$m$ capacities sum to less than $|U|$, no extension is possible.

There is a refinement for each prime $q\mid L$. Put $v=q^{v_q(L)}$
and let $b$ denote $q$ minus the number of selected ranks divisible
by $v$. If $b>0$, at least $b$ such ranks are needed among the $m$
remaining ones by §2. Stop if $b>m$. Otherwise take the $b$ largest
capacities among slots with $v\mid r$, then the $m-b$ largest
among all slots left. This is an upper bound by exchange. Ranks
beyond the table may be counted in both groups, giving extra slack.
Again this upper bound must reach $|U|$.
All capacity calculations are exact after multiplication by
$\operatorname{lcm}(1,\ldots,180)$.

## 5. Branching and symmetries

Try all possible next slots in order up to (1).
After trying one slot of rank $r$ and price $p$, the alternatives
skipping that slot skip the entire remaining part of rank $r$.
If $p$ is a known prime, they also skip any multiple of rank $r$
with price at least $p$, by §2. The slot and every later slot of
a given rank are interchangeable as to the available congruences.
Only price and availability differ. In the branch using the slot,
remove it from the list and retain the subsequent slots.

For a chosen rank $r$, it suffices to try residues $h$ with
$0\le h<g=\gcd(L,r)$, since translation by a multiple of $L$
fixes all previous classes and moves a residue to any other
congruent modulo $g$. The following further symmetry reduces
the computation.

Write each residue in base $q$ at every prime power in $g$, starting
at the least significant digit. At the digit for $q^j\mid g$ the
**siblings** of $h\bmod q^j$ are the residues agreeing with it
modulo $q^{j-1}$. A sibling is occupied if some previous class of
modulus divisible by $q^j$ has that residue modulo $q^j$.
It suffices at each digit to use any occupied sibling or the first
unoccupied sibling in increasing order. A previously occupied sibling
is always allowed, even if there is a smaller unoccupied one.

Indeed consider the full period of a putative completion. By the
Chinese remainder theorem, independently in each prime-power
coordinate one can permute the next digit at any fixed prefix of
lower digits. This bijection takes every congruence class to a
class of the same modulus. Interchanging two unoccupied siblings
fixes every previous class. Proceed from lower to higher digits to
put the proposed new class in the required form. The final translation
by a multiple of $L$ leaves these digits unchanged. These symmetries
apply because all future residues are free.

Lift $U$ to period $M=\operatorname{lcm}(L,r)$ and delete the
class $h\bmod r$. Ignore a choice removing nothing, by irredundancy.
In the replay, bit $u$ of an integer indicates membership in $U$.
Lifting the mask to $M$ is multiplication by
$(2^M-1)/(2^L-1)$, which simply repeats the bits. The class to be
deleted is the mask $(2^M-1)/(2^r-1)$ shifted left by $h$.

## 6. Replay and conclusion

Run the standard-library checker in this directory.

    python3 -IB primefree.py

The script tests Vsemirnov's pair directly through period 720,
rejects a changed start and checks the reuse of an occupied sibling.
The searches give these counts. A terminal
here means that $U$ is empty within the applicable ceiling.

| Slots | Nodes visited | Largest period visited | Terminals |
|---:|---:|---:|---:|
| 16 | 1641 | 47880 | 0 |
| 17 | 10366 | 47880 | 4 |
| 18 | 49603 | 95760 | 0 |
| 19 | 11700 | 95760 | 0 |
| 20 | 1207 | 95760 | 0 |

Thus a minimum-cardinality system with at most sixteen labels is
impossible. For the product problem, each of the four terminal
paths has assigned product exactly $P$. Since assigned prices are
lower bounds on true prices, no system below $P$ is possible.
The paths are representatives after symmetry reduction. Their
count makes no claim about uniqueness of initial pairs.


## 7. Starting values at the minimum product

One can also check the starting values exactly for this product.
[Vsemirnov, final paragraph](https://cs.uwaterloo.ca/journals/JIS/VOL7/Vsemirnov/vsem5.pdf#page=3)
reported finding no better choice on varying the residues for the
same primes. Our supplementary check gives the following result.
For $D=P$ the minimum possible $\max(a,b)$ is $106276436867$,
and exactly two ordered pairs attain it. They are
$$
 (106276436867,35256392432),\qquad
 (106276436867,71020044435).
$$
The pairs are related by replacing $(a,b)$ with $(a,a-b)$, which
changes $x_n$ to $(-1)^n x_{-n}$ on extending the recurrence.
This assertion uses the fixed product. It leaves open whether
larger products could admit smaller starts.

To undo the residue symmetries of §5, take each of the four
terminal paths, in order of rank and then price. These use all
17 primes of $P$ at exact prices since any supplementary price
would make the assigned product divisible by 5000. The full
period is $720=16\cdot9\cdot5$. For each $q=2,3,5$ separately,
let $v_i$ be the $q$-part of rank $r_i$ at slot $i$. Enumerate
vectors $t_i\bmod v_i$ such that
$$
       \gcd(t_i-t_j,v_i,v_j)=\gcd(h_i-h_j,v_i,v_j)
                                 \qquad\text{for all }i,j,
$$
where $h_i$ are the residues of this terminal path. This includes
every vector obtained before the reductions, since digit permutations
and translations preserve the length of the common prefix in the
least-significant-digit order. There are $32,36,120$ choices in
the three coordinates respectively. Combine them independently
by the Chinese remainder theorem to obtain congruences
$x_{H_i}\equiv0\bmod p_i$.

Here is the short lattice calculation for any such congruences.
If $H_i=0$, impose $p_i\mid a$. Otherwise impose
$$
            b\equiv -a F_{H_i-1}/F_{H_i}\pmod{p_i},
$$
with an invertible denominator by the rank property. Let $g$ be
the product of the primes in the first case, $t=P/g$, and $c$
a simultaneous representative of the ratios in the second case.
The possible pairs lie in the lattice generated by
$(g,gc\bmod t)$ and $(0,t)$, of determinant $P$.
Write $A=106276436867$. Since $2A^2<P$, any two lattice vectors
of length at most $\sqrt2 A$ must be collinear. Thus any coprime
positive pair in the desired box is, up to sign, a shortest vector.
Indeed every integer vector on its line is an integer multiple of it.

Use two-dimensional Gauss reduction. Arrange the basis $u,v$ in
order of increasing length. If $2|u\cdot v|>|u|^2$, subtract from
$v$ the nearest multiple of $u$, strictly reducing the sum of
squared lengths, and repeat. Otherwise $u$ is shortest since
$|iu+jv|^2\ge(i^2+j^2-|ij|)|u|^2$ for all integers $i,j$.
The check processes $4\cdot32\cdot36\cdot120=552960$ cases
and verifies both resulting pairs against the original recurrence.

    python3 -IB primepairs.py


## 8. A second implementation

[dual.py](dual.py) checks the same two minimum claims with
explicit lists of uncovered residues, a rank bound of 300, and
unknown prime costs set to 6000 after trial division. It iterates
the recurrence to identify first vanishings, strips gcds against
the product of all earlier Fibonacci numbers, and rounds all
capacities upward to multiples of $10^{-6}$. For a required
number of ranks divisible by a prime power it tries each possible
split of the remaining places into divisible and other ranks.
Instead of the digit test, two potential next residues are identified
if the gcds of their differences from previous residues, each taken
with the gcd of the two ranks, agree. This is valid by the digit
permutations in §5. At the first differing base-$q$ digit neither
child can be occupied, since a previous occupant would distinguish
the two gcds. Interchange the children, and freely choose any higher
digits below them. The earlier classes stay fixed.

    python3 -IB dual.py

For the five searches this visits $1641,10220,43598,10503,790$
nodes. Again only four paths reach coverage, all at product $P$.
The checker tests the four actual collections of congruences
through a complete period.



## 9. Independent check for arbitrary sets of seventeen primes

We can check the same starting-value bound for every set of
seventeen primes without a price ceiling.

    python3 -IB all17.py

Begin with any such cover. Whenever a selected prime can be
exchanged for an unused cheaper prime of dividing rank, make the
exchange and reduce its assigned residue. This process preserves
coverage and terminates since the product decreases.
Every intermediate cover is irredundant by §6.
For $n=17$ and no ceiling, the same checker now uses $R=270$.
It visits $12046$ nodes and produces $42$ terminal representatives.
This includes all outcomes of the exchange procedure up to the
symmetries of §5. As before the price placeholders can generate
additional representatives that need not be realizable.

In an outcome of period $L$, take each class $h\bmod r$ and list
the residues modulo $L$ which it covers privately, i.e. which
no other class covers. Write $U$ for this nonempty list, select
$u\in U$ and calculate
$$
                d=\gcd(L,\{v-u:v\in U\}).
$$
The original rank $b$ occupying the slot satisfies $r\mid b\mid d$.
Indeed the exchanges only enlarged the classes. Thus the original
class at this slot had to cover every lift of every member of $U$.
This argument also applies to the canonical representatives because
the symmetries preserve each $\gcd(L,v-u)$.

Pooling all possible $b$ gives $23$ ranks, at most $216$.
Factor the primitive parts for these ranks exactly by trial division,
obtaining $26$ primes in all. Rerun the same search on just those
slots with one identical placeholder price for each. This suppresses
the cheaper-divisor rule across distinct ranks. Skipping later slots
of the same rank remains valid because their prime labels will be
assigned separately. The second search visits $11264$ nodes and
yields $64$ terminal representatives on $16$ distinct multisets of
ranks. Test each representative through a full period.

For each rank used $k$ times, try all $k$-subsets of its primes in
increasing order. The slot residues were considered in order, so no
further permutations are needed. This gives $82$ labeled
representatives on $22$ prime sets. The twelve primes common to all
sets are
$$
                 2,3,5,7,11,17,19,23,31,41,61,2521 .
$$

For a given ordered list of prime labels use the signature
$(\gcd(r_i,r_j,h_i-h_j))_{ij}$. This determines a single orbit.
Indeed for each prime-power digit tree two tuples with the same
signature have the same partition of their labels by common
prefixes at every depth, among labels reaching that depth.
The resulting correspondence of occupied children extends to
permutations of all children, recursively from the root. Thus
each tuple counted by §7 gives a cover, and conversely. The checker
verifies that the labeled representatives have distinct
(label list, signature) pairs. Summing the coordinate count of §7
gives exactly $13271040$ assignments including translations.

Finally take each labeled representative and choose **any** sublist
of its labels with product exceeding $2A^2$, checking that condition
directly. The particular scoring used in the code serves only to
speed up the computation. Retain all $q$-part assignments for this
sublist consistent with the restricted signature. Every restriction
of an original assignment occurs, so the lattice check of §7 applied
to these sublists includes every coprime pair of interest. For
identical sublists with identical restricted signature, this lattice
check need only be performed once. There are $56$ distinct tests in
this sense, with $1168560$ lattices together and $1310$ distinct
candidate pairs in the box. Test every candidate directly against all
$22$ prime sets over $2160$ indices, a multiple of all the ranks.
Only the same two pairs of §7 survive, both with product $P$.
Hence any coprime positive pair with strictly smaller maximum having
a finite cover would require **at least eighteen primes**.


## 10. Independent multiplicity distribution

Here is a direct intersection count for the number of distinct
seventeen-prime sets that cover a given coprime pair.

    python3 -IB moments.py

Among coprime positive starts in $[1,X]^2$, each prime $p$ in
the list of $26$ gets a projective point $(a:b)$ modulo $p$. These
points are independent and uniform in the limit $X\to\infty$.
Indeed for $Q$ the product of the primes and each fixed pair of
residues modulo $Q$ that are not simultaneously zero at any prime,
Möbius inversion gives
$$
 \frac{X^2}{Q^2}\sum_{(d,Q)=1}\frac{\mu(d)}{d^2}+O_Q(X\log X)
$$
coprime lifts, by imposing common divisibility by $d\le X$ via
the Chinese remainder theorem. Each tuple of projective points
has $\prod_{p\mid Q}(p-1)$ representatives. For a prime of rank
$r$, the $r$ possible vanishing residues specify distinct projective
points by §1. The remaining $p+1-r$ points give no vanishing term.

The twelve common primes in §9 have just **two** possible signatures.
Each gives $69120$ assignments. Fix one assignment in each by the
digit permutations. These permutations act on each of the other
fourteen primes by permuting its vanishing residues and fixing points
without a vanishing term. They preserve the number of simultaneous
covers since they permute all indices modulo $2160$ while preserving
each class shape. Thus it suffices to count extensions of these two
representatives. For each labeled representative of §9, restrict the
coordinate lists there to ones agreeing with the fixed assignment.
This gives $132$ extension rows for one common signature and $60$
for the other. Each row specifies one projective point at five more
primes. Two distinct rows on the same prime set are incompatible.

For each of the two tables separately, enumerate the nonempty subsets
of mutually compatible rows by adding rows in order and retaining
only the later rows compatible with each addition. Compatibility
just means agreement on common labels, so pairwise compatibility
suffices. The numbers of subsets, summed across these tables, are
$$
  192,3750,18896,40374,48048,35166,15588,3888,432
$$
for sizes $1$ through $9$, and zero thereafter. Each subset of size
$k$ specifying extra labels $E$ contributes
$69120\prod_{p\text{ extra},p\notin E}(p+1)$ to the binomial moment
$M_k$. Put $M_0=\prod_{p\mid Q}(p+1)$. If $N_j$ counts projective
tuples admitting exactly $j$ sets, then
$M_k=\sum_{j\ge k}\binom jk N_j$. Recover the counts by descending
substitution. The replay verifies the exact numerator and denominator
of the positive density of at least one set, and finds every
multiplicity from zero through nine, with $N_9=29859840$.
