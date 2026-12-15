# The smallest possible largest prime is 541

Consider coprime integer starts for the recurrence $A_{n+2}=A_{n+1}+A_n$.
Suppose every sufficiently late term has a prime divisor at most 541.
Then **the following 30 primes alone suffice for the same sequence, and
every one of them is necessary** among primes at most 541.

$$
\begin{aligned}
 &2,3,5,7,11,13,17,19,23,29,31,41,47,53,61,\\
 &83,107,109,167,181,211,223,241,271,281,379,421,449,503,541.
\end{aligned}
$$

Such covers exist, so the least possible largest prime equals 541,
even when the number of primes is unrestricted. The number of labeled
residue systems on this set is $2\,407\,897\,497\,600$, giving
$79\,626\,240$ orbits under shifts.

Only the elementary reduction of [the minimum-size proof](minimum.md)
is needed. Each prime $p$ that occurs contributes a class of indices
modulo its Fibonacci rank $r(p)$, the first positive $j$ with $p\mid F_j$.
Conversely arbitrary classes for distinct primes are realized by coprime
positive starts, which can be taken larger than all labels to guarantee
compositeness. The triples $(p,r(p),a_p)$ in the initial table of
[ceiling.cpp](ceiling.cpp) give one witness. The verifier computes all
ranks directly and checks the witness over its period 30240. It also
checks that the following coprime starts realize that exact table,
using unsigned 128-bit integers for the starts and their gcd.
$$
 (A_0,A_1)=(1193166046649584217920479120,2391922803066968782638651833).
$$
Every term is composite. No minimality of these starting values is
asserted.

## 1. Eliminating digits

Take an irredundant subcover. In the prime-power digit representation
of index classes, each used digit of size $q$ must have every one of
its $q$ values fixed by some class. Otherwise the unused slice would
be covered by classes independent of this digit, so they would
already cover the whole space. Starting with all primes at most 541,
whenever fewer than $q$ remaining ranks are multiples of $q^e$, remove
all those ranks. No irredundant cover can be lost. At termination the
verifier finds the 30 primes displayed above plus
$(p,r(p))=(71,70),(127,128),(383,384)$.

Only the last two ranks use the two binary digits beyond modulus 32.
Choose these two digits to avoid their at most two specified pairs out
of four. The other classes thus cover already, so discard those last
two ranks. It remains to cover the product of the indices modulo
$D=720=16\cdot9\cdot5$, the seven values modulo 7, the binary digit
beyond modulus 16, and the ternary digit beyond modulus 9.

Two rank-224 labels use the extra binary digit. Choose a value avoiding
one of these labels, avoiding the sole label if there is only one.
There is at most one projected class modulo 112. Choose a value for
the extra ternary digit avoiding both rank-27 labels. The labels of
ranks 270 and 378 project, if present on this slice, to ranks 90 and
126 respectively. We are left with a covering problem on
$\mathbb Z/D\times\mathbb Z/7$, with at most the following classes.

* The ordinary ranks on $\mathbb Z/D$ are
  $3,4,5,8,9,10,15,16,18,20,24,30,36,90,90,90,120$.
* Each further rank is $7g$. It specifies one of the seven slices and
  one residue modulo $g$ on $\mathbb Z/D$, for
  $g=1,2,3,4,6,10,12,16,18,24,72$.

There are no alignment conditions in this projected test. Missing
classes can always be added arbitrarily.

## 2. The finite check

The verifier proves two assertions.

1. Removing any one ordinary class or any one $7g$ class with
   $g\ne10$ makes a cover impossible.
2. In the order above, the only possible normalized ordinary residues
   are
   $$
     (0,0,0,2,1,1,2,6,13,13,11,29,x,a,b,c,23),
   $$
   where $x\in\{22,34\}$ and $(a,b,c)$ permutes $(7,43,79)$.

Here is a specification of the search. Within each prime-power
component use digits from least significant upward. At every prefix
one may freely permute its next digit values, carrying along the
subtrees below them. Such permutations preserve congruence modulo
each divisor of $D$. Normalize each next digit by first occurrence
among the ordinary classes specifying it at that prefix. The function
`canonical` implements this by requiring all smaller values already
seen at the same prefix.

Let $U$ be the part of $\mathbb Z/D$ missed by the ordinary classes
chosen so far. Append one ordinary class at a time, retaining choices
that hit $U$. For existence this loses nothing, since a class missing
$U$ may be changed to hit any point in it and normalization can then be
applied. If $U$ ever empties the verifier stops with a failed check.
After assertion 1 is established, every ordinary class is essential,
so this same search also records every normalized ordinary assignment.

Write $c_r$ for the most entries of $U$ in one residue modulo $r$.
Each remaining ordinary class can remove at most $c_r$ entries. Every
entry left for the $7g$ classes needs seven hits. After ignoring any
$j<7$ of those labels, it still needs at least $7-j$ hits. Thus their
total capacity in entries is bounded above by
$$
 \min_{0\le j<7}\left\lfloor
 \frac{\text{sum of all the }c_g\text{ except the }j\text{ largest}}{7-j}
 \right\rfloor .
$$
The verifier prunes if the capacities cannot cover $U$. When trying
one ordinary residue it replaces that rank's capacity by its actual
number of hits.

Once all ordinary classes have been chosen, the $g$ labels must split
into seven disjoint groups each covering $U$. A label capable of
covering all of $U$ by itself can be put on its own slice. Indeed,
in any successful assignment it can cover its assigned slice alone,
and if unused it can replace any group. Repeat for all such labels.
To complete a slice, take its first missed entry and try every unused
label to hit it, forcing the residue. Each later slice now requires
at least two further labels. This is the recursion `slices`.

~~~sh
c++ -std=c++17 -O3 ceiling.cpp -o ceiling
./ceiling
~~~

The 25 distinct single omissions take 1,068,406 ordinary search nodes
and 694 terminal group tests, with no solutions. The full run takes
464,721 nodes and 1,008 terminal tests, yielding the 12 assignments
in assertion 2.

## 3. The remaining slices and the original ranks

For the ordinary assignments above, direct subtraction gives
$U=A\cup B$, with
$$
\begin{aligned}
 A&=\{14,158,206,254,398,446,494,638,686\},\\
 B&=\begin{cases}
 \{142,286,574,718\}&x=22,\\
 \{94,238,382,526\}&x=34.
 \end{cases}
\end{aligned}
$$
All entries are 14 modulo 16. Thus the four compulsory labels
$g=1,2,4,16$ each cover one whole slice, all different. On the
remaining three slices take the other six compulsory labels and
allow also the optional $g=10$. No single one can cover a slice.
The four labels $3,6,12,24$ each distinguish exactly $A$ from $B$.
The two labels $18,72$ each have $B$ as a whole class on $U$ and
split $A$ into triples. Finally $g=10$ can hit at most three of $A$
and one of $B$.

Consequently $g=10$ is always redundant. If on a remaining slice,
at most two others can share it, since the other two slices require
two each. One of the others must cover $B$, and then the other must
cover $A$ in full. After dropping $g=10$, each of the three slices
gets a pair. The labels $18$ and $72$ must cover $B$ on separate
slices, each with a partner covering $A$.

Return now to the extra binary and ternary digits. Every mandatory
projected class has a private point. The two 224 labels must occur
on opposite binary values, or else there would be a slice with no
projected 112. The classes 270 and 378 must both occur on the chosen
ternary value $e$ avoiding the 27 labels, since their projected 90
and 126 classes are required. Varying just this ternary digit at a
private point of either one gives two points that only the 27 labels
can cover. Thus both 27 labels occur, on the other two values, and
the classes of ranks 27, 270 and 378 all agree modulo 9.

The projected 90 from 270 is 7 modulo 9. The projected $g=18$ from
378 covers $B$, hence is 16 modulo 18 when $x=22$ and 4 modulo 18
when $x=34$. Only $x=22$ is possible. These congruence agreements are
invariant under the normalization. At ternary value $e$, both binary
slices are covered without the optional rank 70 by the preceding
argument. On varying the ternary digit any loss of 270 or 378 is
replaced by one of the 27 labels. Hence the optional rank 70 is
redundant globally. All other 30 labels were forced, proving the
claimed statement for the original starts.

## 4. Counting

Each of the six normalized ordinary choices with $x=22$ represents
$$
 (2\cdot4\cdot4\cdot2)(6\cdot6)\,120=276480
$$
ordinary choices before normalization. At any prefix where $m$ values
of a digit of size $p$ occur, their distinct names can be chosen in
$p!/(p-m)!$ ways. Multiplying gives the displayed factors level by
level for 2, 3 and 5.

For a fixed ordinary assignment choose distinct partners for 18 and
72 from $3,6,12,24$ in $4\cdot3$ ways. The last pair can cover $A,B$
in either order. This forces all the residues on $U$, and we can
assign the resulting seven groups to slices in $7!$ ways. The two
224 labels necessarily have the same lower residue modulo 112.
Indeed on either binary slice the other six groups are fixed, and
the missing group has $g=16$, with its residue fixed by $U$. The
two labels can take the two binary values in either order. Finally
choose the common ternary value for 270 and 378 and order the two
27 labels on the other values, giving $3!$ choices. Every such lift
works because both ranks agree modulo 9 and the other ternary
slices are then covered as in §3.

The count is therefore $6\cdot276480\cdot24\cdot7!\cdot2\cdot3!$.
Shifting all residues has orbit size equal to the lcm 30240.


## 5. The two optima cannot occur for the same starts

No sequence covered by primes at most 541 admits *any* cover by 17
primes, even a different set containing larger primes. Indeed the
zero classes for 3 and 23, of ranks 4 and 24, have opposite parity
by §2. The normalization preserves equality or inequality of parity.
In every 17-prime cover the same two primes occur and their zero
classes have equal parity.

To see the latter directly from [the minimum-size check](minimum.md),
reduce by rank exchanges. The normalized saturated classes of ranks 4
and 24 have equal parity in all 66 cases. This survives reversing the
exchanges, as follows. For a saturated class, take its private indices
modulo the period $L$. Let $d$ be the gcd of $L$ and the differences
of these indices. The original class occupying that slot has rank
a multiple of the saturated rank and dividing $d$, since it must
contain every private index and all its translates by $L$. This gcd
is unchanged by the digit permutations, since congruence modulo each
divisor of $L$ is preserved.

The gcd for rank 4 is always 4. For rank 24 it is 24 in 30 rows and
48 in the other 36. In those 36 rows the rank-48 slot is present and
has gcd 48, so it must keep its label. Ranks 4, 24 and 48 each
have just one available prime, respectively 3, 23 and 1103, by
factoring as in the minimum-size check. Thus the original 24 slot
must also have kept its label. The following is a short replay with
Python 3.9 or later, using the compiled `minimum` verifier.

~~~python
from collections import Counter
from math import gcd, lcm
from subprocess import check_output

out = Counter()
for line in check_output(["./minimum", "--patterns"]).splitlines():
    data = list(map(int, line.split()))
    ranks, a = data[::2], data[1::2]
    L = lcm(*ranks)
    private = [[] for _ in ranks]
    for x in range(L):
        hits = [i for i, r in enumerate(ranks) if x % r == a[i]]
        if len(hits) == 1:
            private[hits[0]].append(x)
    def d(r):
        if r not in ranks:
            return 0
        t = private[ranks.index(r)]
        return gcd(L, *(x-t[0] for x in t))
    parity = (a[ranks.index(4)] - a[ranks.index(24)]) % 2
    out[parity, d(4), d(24), d(48)] += 1
print(out)
~~~

The counts are 30 for $(0,4,24,0)$ and 36 for $(0,4,48,48)$.

The relative density of starts covered by primes at most 541 among
uniformly counted coprime positive pairs in increasing squares is
$$
 \frac{2407897497600}{\prod_{p\text{ in the list of 30}}(p+1)}
 =\frac{1}{1192852542928336514747630393282663546880000}.
$$
Indeed, for a fixed prime $p$ a vanishing residue specifies a single
projective point of the initial pair modulo $p$, since vanishing is
one nontrivial linear condition. Different residues give different
points. All tuples of projective points occur equally often in the
limit. For the product $Q$ of these primes, every pair of residue
classes modulo $Q$ with no common prime factor of $Q$ has
$X^2 Q^{-2}\sum_{(d,Q)=1}\mu(d)/d^2+O_Q(X\log X)$ coprime positive
representatives up to $X$, by Möbius inversion on the gcd. Each point
at $p$ has $p-1$ nonzero representatives. Requiring all terms composite
does not change the density since both starts greater than 541 suffice
within this family.
