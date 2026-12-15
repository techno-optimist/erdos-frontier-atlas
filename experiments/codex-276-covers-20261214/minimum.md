# Seventeen primes are necessary and sufficient for finite divisibility covers

Write $A_{n+2}=A_{n+1}+A_n$ with coprime integer starts. Suppose each
sufficiently late term is divisible by some member of a fixed finite set
of primes. Then this set has at least **17** members. The same bound holds
for a list of integer divisors greater than one, by choosing a prime
factor of each.

The positive coprime starts $(106276436867,35256392432)$ and 17 primes in
[Vsemirnov, Theorem 1 and the table on page 2](https://cs.uwaterloo.ca/journals/JIS/VOL7/Vsemirnov/vsem5.pdf#page=2)
give equality. The verifier checks this example directly. All its terms
are larger than all the listed primes, so these divisibilities certify
compositeness throughout. The question in [Erdős #276](https://www.erdosproblems.com/latex/276)
about sequences without a finite divisibility cover remains separate.

The computation also identifies the six possible rank multisets after
all possible exchanges for smaller divisors, defined below. It uses
only integer arithmetic.

## 1. Reduction to residues

Put $F_0=0,F_1=1$ and let $r(p)$ be the least positive index at which
$p\mid F_{r(p)}$. The recurrence on pairs is invertible modulo $p$ and
hence periodic. A prime dividing one term cannot divide the next, since
successive gcds are invariant. From any zero $A_j\bmod p$,
$$
 A_{j+t}\equiv A_{j+1}F_t\pmod p \qquad(t\ge0).
$$
The next zero therefore comes after exactly $r(p)$ steps. Thus any
prime that occurs gives exactly one residue class of zero indices,
of modulus $r(p)$. In particular $p\mid F_t$ precisely for multiples
of $r(p)$. Periodicity makes eventual coverage equivalent to coverage
of all indices, and the residue classes cover $\mathbb Z$.

Conversely, give distinct primes any such residue classes. Prescribe
the consecutive residues $(0,1)$ at the desired index and its successor
for each prime. Invert the recurrence and combine by the Chinese
remainder theorem. Choose the first start positive and large, then
choose the second large and positive, imposing also residue 1 at all
prime factors of the first outside the prescribed set. This gives
coprime starts. Thus we may work purely with covering classes, with each
prime label available once.

Suppose a chosen rank $r$ is divisible by a smaller rank $d$ for which
an unused prime is available. Replace the class by the containing class
modulo $d$ with that label. A table is **saturated** if no such exchange
is possible. To find a cover of minimum size it suffices to consider
irredundant saturated covers. Indeed exchanges decrease the product
of ranks and preserve coverage. Every cover of minimum size remains
irredundant throughout.

## 2. Bounding the period

Let $L$ be the lcm of the ranks in an irredundant cover, and let
$w(n)=\sum_p(p-1)v_p(n)$. For each proper divisor $D\mid L$,
$$
 \#\{i:r_i\nmid D\} > w(L/D). \tag{1}
$$
This is the single-cover case of
[Sun, *Covering the integers by arithmetic sequences II*, (3), p. 4281](https://citeseerx.ist.psu.edu/document?doi=e22fb7d83a2676544b01fe7c82ec1c2a720aa54b&repid=rep1&type=pdf#page=3).
The case $D=1$ is Simpson's bound. We give the argument here.

By the Chinese remainder theorem, the indices modulo $L$ form a
product of digits, $v_p(L)$ digits of size $p$ for each prime $p$.
Each class of rank $r$ fixes the first $v_p(r)$ digits for each $p$,
starting with the least significant. Every digit is fixed by some
class. For digits $I$ let $N(I)$ be the classes fixing at least one
of them, and $c(I)$ the sum over $I$ of the digit sizes minus one per
digit. We claim $|N(I)|>c(I)$ for every nonempty $I$.

Otherwise take an inclusion-minimal nonempty failure $I$. For any
nonempty $T\subseteq N(I)$ let $J\subseteq I$ be the digits fixed by its members.
Now $J$ is nonempty, so minimality gives
$$
 |N(I)\setminus T|\ge |N(I\setminus J)|\ge c(I\setminus J),
 \quad\text{so}\quad |T|\le c(J).
$$
Hall's theorem, with $p-1$ copies of a digit of size $p$, assigns
each class in $N(I)$ to a digit it fixes in $I$, using at most $p-1$
copies per digit. Set these digits to avoid all assigned values.
The remaining classes must cover this entire slice and are independent
of its fixed digits, so those classes alone already cover. This
contradicts irredundancy. Taking $I$ to be the digits beyond the
initial blocks for $D$ proves (1).

With at most 17 classes, $w(L)\le16$, so all prime factors of $L$
are at most 17 and $L\le 2^{16}$ by $p\le2^{p-1}$.

## 3. Rank enumeration

For each $r\le120$ with $w(r)\le16$, compute the exact number of
available labels. Process these $r$ in order. Remove all powers of
previously found prime factors from $F_r$, then factor the residual
by trial division. Every prime dividing $F_r$ has rank dividing $r$.
All proper divisors have smaller cost, so exactly the newly found
primes have rank $r$. The residual is checked below $2^{62}$. The
Fibonacci calculation through $F_{121}$ fits unsigned 128-bit integers,
since $F_n\le 2^n$.

For larger ranks allow 17 labels each, even fictitious ones. Require
saturation only by proper divisors at most 120. This relaxes the
conditions and admits every genuinely saturated table. All surviving
tables turn out to have ranks at most 108, for which these tests are
exact.

Enumerate nondecreasing rank lists, appending a rank if there is
capacity, every required smaller divisor has already used its full
capacity, and the updated period still satisfies the bounds of §2.
A rank whose required divisors already consume 17 labels can be omitted.
At a prefix of length $k$ and total density $s=\sum_i 1/r_i$, the next
rank $r$ must satisfy
$$
 s+(17-k)/r\ge 1.
$$
Every later class has density at most $1/r$. Stop the loop at the first
failure. Each prefix is tested as a possible complete list whenever
$s\ge1$, using (1) and the assignment test below. Failure as a complete
list does not prevent further extension.

## 4. Digit assignment

Use the digit model from §2, with primes in decreasing order, always
least significant digit first within a prime. At a digit of size $p$,
assign each class that fixes the digit to one of $p$ values. Every
value must occur, since an unused value would make an entire slice
covered by the classes independent of this digit. We may rename the
$p$ values in order of first use. Independent permutations at each
digit preserve every shape of class and every covering condition.
The code orders labels by their position in the rank list, retaining
distinct positions for equal ranks.

After some digits have been assigned, take each possible prefix of
an index. Its mask lists the classes consistent with this prefix.
For the next digit value retain in the mask just the classes that
either do not fix the digit or were assigned that value. If any
remaining class has no further restrictions, discard this prefix as
covered. Equal masks can be merged because all future steps are
identical. If a class still has restrictions but occurs on no
unfinished prefix, it cannot be essential. At the end there must be
no unfinished prefix. Every reported solution is checked again by
ordinary congruences over the full period, including a residue covered
privately by each class.

Here is the volume test used initially and on every unfinished prefix.
Write $u_i>1$ for each surviving class's remaining modulus and let the
remaining digit blocks have sizes $P$, one prime power per prime.
Classes confined to a single block of size $P$ cover at most
$\sum_{i:u_i\mid P} P/u_i$ entries of that block. Write
$$
 b_P=P-\sum_{i:u_i\mid P}P/u_i.
$$
If any $b_P\le0$, the test imposes no restriction. Otherwise choose
exactly $b_P$ missed entries in each block. All products of the chosen
entries must be covered by classes restricting multiple blocks. A
necessary condition is therefore
$$
 \sum_{i:\ u_i\ \mathrm{has\ at\ least\ two\ distinct\ prime\ factors}}
 \prod_P\min\{b_P,P/\gcd(P,u_i)\}
 \ \ge\ \prod_P b_P.
$$
The mask and digit depth determine this bound within a fixed rank
list, allowing memoization. No disjointness assumption is made.

## 5. Replay and classification

Compile [minimum.cpp](minimum.cpp) with a C++17 compiler supporting
unsigned 128-bit integers.

~~~sh
c++ -std=c++17 -O3 minimum.cpp -o minimum
./minimum
./minimum --patterns
~~~

The second run emits one row per canonical assignment, listing
alternating ranks and ordinary residues. In the first run the
numbers of rank multisets at the final filters are as follows.

| size | passed (1) and density | passed volume | feasible |
|---:|---:|---:|---:|
| 1–13 | 159 | 0 | 0 |
| 14 | 222 | 14 | 0 |
| 15 | 560 | 47 | 0 |
| 16 | 1507 | 144 | 0 |
| 17 | 4425 | 638 | 6 |

Thus 17 is minimal. Each feasible saturated multiset contains
$3,4,5,8,9,10,15,18,20,24,30,60$ and five more ranks as listed below.
Counts are for fixed labels.

| five more ranks | period | canonical assignments |
|---|---:|---:|
| 16,27,27,48,54 | 2160 | 4 |
| 16,36,45,48,90 | 720 | 8 |
| 16,45,48,90,90 | 720 | 24 |
| 27,27,36,54,72 | 1080 | 4 |
| 27,27,36,54,108 | 1080 | 2 |
| 36,45,72,90,90 | 360 | 24 |

Since each digit uses every value, each canonical assignment gives
exactly $\prod_{p\mid L}(p!)^{v_p(L)}$ labeled assignments. Translation
acts freely on the labeled assignments modulo $L$, since the shift
must preserve every residue separately. Thus the number of translation
orbits is the canonical count times $\prod_{p\mid L}((p-1)!)^{v_p(L)}$.

As a consequence, the only possible rank lcms for *any* 17-prime cover,
including unsaturated ones, are $360,720,1080,2160$. Indeed every
17-prime cover is irredundant. During an exchange, if the period
dropped from $L$ to a proper divisor $D$, only the exchanged old
rank could fail to divide $D$, contrary to (1). Every listed lcm is
attained by §1.
