# Optimal divisibility tables for the row construction

The two tables of [the row construction](better.md) solve different
finite optimization problems. Here is a classification within this
method. Put $q_{i+2}=q_{i+1}+q_i$ with $0<q_0<q_1$ coprime.
A finite set of moduli $d\ge2$ works if for each sufficiently large
$i$ some $d$ divides $q_i$ or $q_{i+1}$.

* The minimum number of moduli is six. After replacing each modulus
  by a prime factor, the only possible six-element sets are
  $$
  \begin{array}{c|rrrrrr}
  A&2&3&5&11&61&41\\
  B&2&3&7&47&23&1103\\
  C&3&7&47&2207&1087&4481 .
  \end{array}
  $$
  All three work for suitable starts. The least possible $q_1$
  with six moduli is $149$, attained with $q_0=4$ by set $A$.
  The corresponding continued fraction is $[0;4,37,\overline1]$.
* The least possible largest modulus is $41$. With all moduli
  below $61$, at least eight are needed. In fact the eight primes
  of the second table of the row construction must suffice by
  themselves after reduction to primes. The least possible $q_1$
  under this restriction is $68$, attained with $q_0=9$.
* The minimum product of the moduli is $825330$, attained by $A$.
  Indeed if the prime reduction has at least seven distinct labels,
  its product is at least $2\cdot3\cdot5\cdot7\cdot11\cdot13\cdot61$
  for seven and larger still for eight or more.

These claims concern a fixed finite divisibility table. The
upper bound on holes does not need the classification.
The classical construction for Fibonacci-like sequences of composite
numbers uses one divisibility condition per index. See
[Vsemirnov, §2](https://cs.uwaterloo.ca/journals/JIS/VOL7/Vsemirnov/vsem5.pdf#page=2)
and [Ismailescu–Son, §1](https://cs.uwaterloo.ca/journals/JIS/VOL17/Ismailescu/ism8.pdf#page=2).
Here each pair of adjacent indices needs one such condition.

## 1. Prime ranks

Replacing a modulus by any prime divisor preserves the covering
property. For a prime $p$ let $r=r(p)$ be its rank of apparition,
the least positive $r$ with $p\mid F_r$ for Fibonacci numbers
$F_0=0,F_1=1$. This exists by invertibility of the recurrence
on pairs modulo $p$. If $p\mid q_j$, then $q_{j+1}\not\equiv0$
and $q_{j+k}\equiv q_{j+1}F_k\bmod p$. Thus the vanishing
indices are exactly $j\bmod r$. Either the prime never occurs
or it covers the two consecutive classes $j-1,j\bmod r$ of
pair indices. In particular eventual coverage is full coverage
by periodicity.

Conversely, for distinct primes we can choose these pairs of
classes independently. Prescribe $(q_j,q_{j+1})=(0,1)$ modulo
each corresponding prime at its desired index and invert the
recurrence. Use the Chinese remainder theorem on the initial
pair. Choose a positive $q_0$ first. For primes dividing $q_0$
outside the prescribed set, require $q_1$ to be one modulo those
primes as well, then take $q_1>q_0$. This ensures coprimality.
For $A$ and $(q_0,q_1)=(4,149)$ the ranks and vanishing indices
in the displayed column order are
$$
       r=(3,4,5,10,15,20),\qquad j=(0,2,4,7,11,12).
$$

## 2. Six primes

Assume an irredundant cover by at most six primes. All ranks
have prime factors at most five. To prove this, let $P\ge7$
be a prime dividing their least common multiple $L$. Consider
the ranks divisible by the full power $P^e$ in $L$. Some class
modulo $L/P$ is missed by all remaining ranks, by irredundancy.
It has $P$ lifts to $L$. Each chosen rank covers at most one
lift unless its rank equals $P$, since otherwise the lifts agree
modulo $r/P>1$ and are distinct modulo $r$. Even an exceptional
rank covers at most two lifts. Thus $P\le 12$. For $P=11$ there
is at most one exceptional prime since $F_{11}=89$, so eleven
lifts are impossible. For $P=7$ there is at most one since
$F_7=13$. Hence we would need six ranks divisible by seven, one
equal to seven. Their total density is at most
$2/7+5\cdot2/14=1$, strictly smaller since only one prime has
rank fourteen ($F_{14}=13\cdot29$). This is impossible.

Now enumerate ranks in nondecreasing order, with any fixed order
for equal ranks. At depth $k$, let $L$ be the period so far and
$U$ the set of uncovered residues modulo $L$. If $U$ is nonempty,
any next rank $r$ leading to a solution must satisfy
$$
                 r\le 2(6-k)L/|U|
$$
by the total density of the remaining pairs. For each such rank
try a pair $h,h+1\bmod r$. Only $0\le h<\gcd(L,r)$ need be tried,
since translation by a multiple of $L$ preserves $U$ and shifts
all future choices freely. Lift $U$ to period $\operatorname{lcm}(L,r)$,
remove the two classes, and recurse when anything was removed.
A skipped pair would be redundant.

The exact check in [periods.py](periods.py) factors the relevant
Fibonacci numbers through index 96 by trial division. Removing
prime factors already seen is valid because the first rank of
each divisor prime divides the index and hence is also composed
of primes at most five. The script checks at every node that the
density bound on the next rank is at most 96. The largest bounds
at depths $0,\ldots,5$ are respectively $12,30,48,72,96,96$.
To represent an uncovered set, bit $i$ indicates an uncovered
residue $i$. Lifting a mask from $L$ to a multiple $M$ amounts
to multiplication by $(2^M-1)/(2^L-1)$.

The visited node counts are
$1,6,52,685,7382,55524,114844$. There are no terminal covers
before depth six. At depth six the successful paths have prime
lists $A,B,C$ above with counts $4,16,1$ respectively.
This proves the classification, since any smaller cover would
have an irredundant subcover. The check also tries all coprime
starts through the claimed minima by evaluating a full period.

## 3. Bounding the largest prime

Here are all prime ranks below the cutoff $61$.
$$
 \begin{array}{c|rrrrrrrrrrrrrrrrr}
 p&2&3&5&7&11&13&17&19&23&29&31&37&41&43&47&53&59\\
 r&3&4&5&8&10&7&9&18&24&14&30&19&20&44&16&27&58
 \end{array}
$$
Consider the primes
$$
             2,3,7,23,\qquad 5,11,31,41 .
$$
If a residue survives these primes modulo $120$, it lifts to a
survivor for all the others. First lift to modulus $240$ to
avoid rank $16$ since the two lifts differ by eight modulo that
rank. Multiply the modulus by three to avoid ranks $9,18$,
then by three again to avoid rank $27$. At each step every
listed rank hits at most one lift. Now multiply successively
by $7,11,19,29$ to avoid ranks $(7,14),44,19,58$ respectively.
Each rank hits at most two lifts. This proves the claimed
reduction to eight primes.

To see that all eight must occur, first avoid the first group
modulo $24$. After avoiding ranks $3,4$ we can take one class
modulo $3$ and two consecutive classes modulo $4$. For each
combination the two lifts modulo $24$ differ by four modulo
eight, so rank $8$ misses at least one. Rank $24$ hits at most
one of the survivors because they agree modulo three. Hence a
survivor always exists. Each survivor has five lifts to modulus
$120$. The second group can hit at most $2,1,1,1$ of these
respectively, so all four are needed. In particular **every**
first-group survivor must belong to a fixed pair of consecutive
classes modulo six and to a fixed pair modulo four for ranks
$30,20$ to hit any of its lifts.

Each omission in the first group violates this condition.

* Without rank $3$ take a residue modulo eight avoiding ranks
  $4,8$. Its three lifts modulo $24$ have the same parity and
  different residues modulo six. Rank $24$ can remove at most
  one, so two of the same parity remain.
* Without rank $4$ fix an allowed residue modulo three. For each
  residue modulo four there are two lifts modulo $24$, at most
  one hit by rank $8$. Rank $24$ removes at most one overall,
  leaving at least three residues modulo four.
* Without rank $8$ or without rank $24$, the above argument
  with one residue modulo three and two consecutive residues
  modulo four leaves both parities. They differ by three
  modulo six.

This proves necessity. Full-period checks of the eight primes
for starts through $q_1=68$ leave only $(9,68)$.
