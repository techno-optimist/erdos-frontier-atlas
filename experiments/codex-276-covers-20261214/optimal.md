# All seventeen-prime covers and their smallest starts

Let $x_0=a$, $x_1=b$ be coprime positive integers and $x_{n+2}=x_{n+1}+x_n$. A set of primes covers the sequence if each term is divisible by at least one member. This is unchanged if we require it only for sufficiently late terms.

**Proposed theorem, computer-assisted.** Exactly **22** sets of seventeen primes can cover such a sequence. All share the twelve primes
$$
             2,3,5,7,11,17,19,23,31,41,61,2521 .
$$
The number of assignments of zero residues, counting distinct primes as labeled and retaining all shifts, is **13,271,040**. Among all such covers the smallest possible $\max(a,b)$ is **106276436867**. Exactly two pairs attain it,
$$
            (106276436867,35256392432),\qquad
            (106276436867,71020044435).
$$
The same holds with all terms required to be composite.

The first pair is [Vsemirnov's 2004 example](https://cs.uwaterloo.ca/journals/JIS/VOL7/Vsemirnov/vsem5.pdf#page=2). His closing paragraph describes varying the residues for the same prime set. Here we include every seventeen-prime set. The second pair is obtained from $(a,b)$ by $(a,a-b)$, reversing the recurrence with alternating signs. Both use Vsemirnov's prime set. A smaller pair using a finite cover would require at least eighteen primes. We do not settle the starting-value question in general.

Among uniformly counted coprime starts $1\le a,b\le X$, the limiting proportion with such a seventeen-prime cover is
$$
                \approx 1.5303385248058246\times10^{-22}.
$$
The last section gives an exact rational expression. The number of distinct seventeen-prime sets for the **same** pair can be any integer from zero to nine, and cannot be larger.

## 1. The inverse of a rank exchange

Use the [rank classification](minimum.md). In particular sixteen primes cannot suffice. A rank is the first positive Fibonacci index divisible by the given prime. For each of the six saturated rank lists take all its covering assignments of residues. The six lists use the following twelve ranks,
$$
         3,4,5,8,9,10,15,18,20,24,30,60,
$$
and the five further ranks in the table. Equal ranks occupy distinct slots.

| Further ranks | Period | Translation orbits |
|---|---:|---:|
| 16,27,27,48,54 | 2160 | 768 |
| 16,36,45,48,90 | 720 | 768 |
| 16,45,48,90,90 | 720 | 2304 |
| 27,27,36,54,72 | 1080 | 768 |
| 27,27,36,54,108 | 1080 | 384 |
| 36,45,72,90,90 | 360 | 2304 |

The code `covers` gives a direct way to recover these numbers. For ranks in increasing order, if the period of the preceding ranks is $L_0$, the next residue modulo $r$ can be taken in $[0,\gcd(r,L_0))$. Translation by a multiple of $L_0$ acts transitively on the possible residues with one given remainder modulo the gcd. This gives exactly one representative per simultaneous translation orbit by induction. Test the masks in the full period, excluding branches in which a new class covers no new point or the sum of the maximum possible numbers newly covered by individual remaining classes is too small. All selected classes must be essential by the lower bound seventeen.

To recover all covers before the exchanges, fix one such assignment with period $L$. Each slot of rank $r$ has a nonempty set $T$ of **private** residues in $[0,L)$ hit by it and no other slot. Write
$$
           h=\min T,\qquad d=\gcd\big(\{L\}\cup\{t-h:t\in T\}\big).
$$
Any original cover leading to this one has a single original class for this slot, of rank $u$ a multiple of $r$, contained in the enlarged class. Each integer congruent modulo $L$ to an element of $T$ must be in that original class, since no other class could have covered it. Consequently
$$
                 r\mid u\mid d,\qquad \text{residue }h\bmod u .
$$
This includes exchanges that change the prime used at another step. It does not require a unique exchange sequence.

Try all these $u$ and every prime of rank $u$. To list those primes exactly, strip all factors shared with earlier positive Fibonacci terms from $F_u$ by repeated gcds, then use trial division. Require distinct labels and test the union of the resulting classes over period $L$. This is sufficient since the classes have ranks dividing $L$. Every successful assignment can be realized by positive coprime starts by the Chinese remainder argument in the rank classification. Thus neither incomplete lift choices nor unnecessary choices can create spurious covers.

Sort by the prime labels and normalize again by successive gcds as above. Deduplicate identical normalized assignments and multiply their counts by the final period, since translation acts freely modulo that period. This gives the following table, including all possible primes outside the common twelve. The order is by increasing product.

| Further primes | Period | Orbits |
|---|---:|---:|
| 47, 107, 181, 541, 1103 | 720 | 768 |
| 47, 53, 109, 1103, 5779 | 2160 | 768 |
| 53, 107, 109, 5779, 6263 | 1080 | 384 |
| 47, 107, 181, 1103, 109441 | 720 | 768 |
| 47, 107, 541, 1103, 109441 | 720 | 768 |
| 53, 107, 109, 5779, 103681 | 1080 | 768 |
| 47, 181, 541, 1103, 109441 | 720 | 2304 |
| 53, 109, 5779, 6263, 103681 | 1080 | 384 |
| 53, 107, 109, 5779, 11128427 | 1080 | 384 |
| 107, 181, 541, 103681, 109441 | 360 | 2304 |
| 47, 107, 181, 1103, 10783342081 | 720 | 768 |
| 47, 107, 541, 1103, 10783342081 | 720 | 768 |
| 53, 109, 5779, 103681, 11128427 | 1080 | 384 |
| 47, 181, 541, 1103, 10783342081 | 720 | 768 |
| 53, 107, 109, 5779, 177962167367 | 1080 | 384 |
| 47, 107, 1103, 109441, 10783342081 | 720 | 768 |
| 47, 181, 1103, 109441, 10783342081 | 720 | 768 |
| 107, 181, 541, 103681, 10783342081 | 360 | 768 |
| 47, 541, 1103, 109441, 10783342081 | 720 | 768 |
| 53, 109, 5779, 103681, 177962167367 | 1080 | 384 |
| 107, 181, 103681, 109441, 10783342081 | 360 | 768 |
| 107, 541, 103681, 109441, 10783342081 | 360 | 768 |


## 2. A short vector for each assignment

Let $D$ be the product of a set of labels. With $F_{-1}=1$, the congruence for prime $p$ and residue $i$ has row $w=(F_{i-1},F_i)$ on the pair $(a,b)$, with $w\ne0\bmod p$. Start with the standard basis $X,Y$ of $\mathbb Z^2$. Intersect successively with the congruences, swapping vectors as necessary so $wX\ne0\bmod p$. This is possible since the previous determinant is coprime to $p$. The new basis is
$$
         pX,\quad Y+tX,\qquad t=-wY/(wX)\bmod p .
$$
Indeed both vectors satisfy the new condition and their relative index is $p$, the index of its kernel. The final lattice has determinant $D$. The map $(a,b)\mapsto (b,a+b)$ gives the lattice for the next shift because it advances the sequence by one and is unimodular. Iterate over one complete period.

Use Gauss reduction after each shift, ordering the basis by length and subtracting the nearest multiple of the shorter vector from the longer. Round a halfway case toward positive infinity. A nonzero subtraction reduces the sum of squared lengths except in the positive half case, which leaves the lengths unchanged and the ratio at negative one half, where the algorithm stops. The reduced $X$ is shortest since
$$
             |uX+vY|^2\ge(u^2+v^2-|uv|)|X|^2.
$$
For $A=106276436867$, every set in the table has $D>2A^2$. Two vectors of length at most $\sqrt2 A$ in the lattice must therefore be collinear, by the determinant bound. Any positive coprime vector with both coordinates at most $A$ must be $X$ or $-X$, as it would be shortest on its line even in $\mathbb Z^2$. Thus the simple box, sign, and gcd checks on $X$ test every possibility. Both successful pairs have both entries larger than the largest prime in their cover, so all terms are composite.

## 3. The density and the number of simultaneous covers

For each of the 26 primes occurring anywhere in the table, coprime starts determine a point of the projective line over $\mathbb F_p$. For a prime of rank $r$, each of the $r$ possible vanishing residues corresponds to exactly one point, and these points are distinct by the rank property. Other points do not hit the sequence. All $p+1$ points occur equally often in the limit, independently across these primes.

Indeed fix the product $Q$ of these primes. For each pair modulo $Q$ with no common prime divisor of $Q$, the number of coprime positive starts up to $X$ in the two prescribed classes is
$$
       \frac{X^2}{Q^2}\sum_{(d,Q)=1}\frac{\mu(d)}{d^2}
                        + O_Q(X\log X).
$$
Apply Möbius inversion to the gcd, using the Chinese remainder theorem on both coordinates for each $d\le X$ and extending the sum at cost $O_Q(X)$. Each projective point has $p-1$ nonzero representatives. This proves uniformity, and requiring all terms composite in a covered sequence affects only $O_Q(X)$ pairs since it suffices for both starts to exceed the largest listed prime.

It remains to count which tuples of projective points allow one or more of the assignments. The common twelve labels have period 360. Normalize their residues up to translation and keep every extension by the other labels, including translations by multiples of 360 within its period. This gives 384 common patterns. Exactly 192 admit 60 extension rows each and 192 admit 132 each. A row specifies a point at each of five more primes. Distinct rows for the same prime set are mutually exclusive by the rank property.

For each pattern keep a mask of surviving rows. Process the fourteen other primes one at a time. For each distinct point prescribed by any row at $p$, retain the rows prescribing that point and all rows unconstrained at $p$. For all other points retain only the unconstrained rows, with multiplicity $p+1$ minus the number of distinct prescribed points. Starting with every row live and accumulating multiplicities by the number of live rows at the end gives the count for this pattern. Multiply by 360 to undo common translation, which preserves every equality between prescribed points at a prime.

Put $D_*=\prod_{p\mid Q}(p+1)$. The exact number of projective tuples allowing at least one set is
$$
                 56508538249861725524931508190540150702991581105953996800
$$
out of
$$
                 369255150634280458550494925787818149351358522847154556561505281692623962112000 .
$$
All multiplicities from zero to nine occur and exactly 29,859,840 tuples allow nine sets. No larger count occurs. These positive tuple counts give actual coprime starts by the density argument. Counts refer to distinct sets with seventeen primes, disregarding repeated prime powers and larger sets.

## Replay

After [the rank classification](minimum.md) run `python3 -IB optimal.py`. The script uses exact integers, checks all six orbit counts, verifies the classification and start bounds, and computes the full distribution. It cross-checks the first and second factorial moments of that distribution by summing individual assignment counts and counting compatible pairs directly. [The minimum-product proof](primefree.md) gives an independent calculation for Vsemirnov's prime set alone.
