# Six odd inputs and exact multiplicities through 300

Erdős #1060 · Exact multiplicities · 14 December 2026

**Result for review.** Every integer $j$ between 1 and 300 occurs as the exact number of inputs to $k\sigma(k)$ at infinitely many targets. The only large primes needed are the entries of the [GIMPS table](https://www.mersenne.org/primes/). This does not settle the general question about arbitrary $j$. See [the short construction](README.md) for the recurrence lemma, references and smaller examples.

Set $h(k)=k\sigma(k)$ for positive integers. Let $f(n)$ count all inputs with $h(k)=n$, and $g(n)$ only the odd inputs. The following six seeds have $g(2C_i)=6$ and $f(C_i)=7+i$ for $0\le i\le5$.

## A recipe for the six seeds

Take
$$
\begin{aligned}
 K={}&3^2\cdot5\cdot7\cdot11^3\cdot17^6\cdot19^8\cdot31^3\cdot41\cdot43\cdot47^5\cdot53^3\cdot67^2\\
 &{}\cdot79\cdot131\cdot181\cdot229\cdot307\cdot313\cdot331\cdot409\cdot701\cdot757\\
 &{}\cdot1723\cdot2999\cdot3221\cdot3833\cdot13999\cdot14621\cdot45319\cdot70841 .
\end{aligned}
$$
Set $C_0=h(K)/2$ and $C_i=C_{i-1}h(Z_i)$, using these pairwise coprime multipliers, also coprime to $K$.

| $i$ | $Z_i$ | $v_2(C_i)$ | $f(C_i)$ | $g(2C_i)$ |
|---:|:---|---:|---:|---:|
| 0 | Initial seed | 53 | 7 | 6 |
| 1 | $137\cdot631\cdot1093\cdot11093\cdot88741$ | 60 | 8 | 6 |
| 2 | $59\cdot151\cdot337\cdot421\cdot673^4\cdot45293\cdot59221$ | 69 | 9 | 6 |
| 3 | $29^2\cdot89^3\cdot233^3\cdot449\cdot691\cdot6653\cdot95483851$ | 79 | 10 | 6 |
| 4 | $97^9\cdot257\cdot491\cdot983\cdot1153\cdot3169\cdot4231\cdot5573\cdot7213\cdot178813\cdot240813217$ | 95 | 11 | 6 |
| 5 | $191\cdot199\cdot2333\cdot5779^3\cdot41611\cdot12760031$ | 115 | 12 | 6 |

At every step the old inputs at both targets multiply by $Z_i$. The single additional input to $C_i$ has 2-adic valuation $7,3,5,2,13$, respectively. Run `python3 -IB family.py` to verify the table, those lift statements and the modular exclusions below. The program uses only the standard library and the adjacent `certify.py`. It regenerates the factorizations from the displayed recipe. The same six factorizations are recorded in `family.json`.

## How the examples were found

The positive rationals under multiplication have a free basis $B_2=2$ and $B_p=p(p+1)$ for odd primes $p$. Every prime factor of $p+1$ is smaller than $p$, so eliminating largest primes proves existence and uniqueness. Write $v(x)$ for the finite integer vector of a rational in this basis. Adjoining an unused odd prime $p$ to an input increases $v(h(k))$ by precisely one unit at $p$.

Start with two odd integers $A,B$ having only prime exponents zero or at least two. They can be completed to a collision by squarefree additions exactly when $d=v(h(A))-v(h(B))$ satisfies $d_2=0$, each other entry is $0,1$ or $-1$, an entry $-1$ occurs only at a prime absent from $A$, and an entry $1$ occurs only at a prime absent from $B$. Give the negative primes to $A$ and positive ones to $B$. This determines both additions up to common factors.

Remove all common equal prime powers from an ordered collision $(x,y)$. It can be applied to any larger odd input $k$ whose exponents agree with $x$ at **every** prime dividing $xy$, zeros included. Replacing $k$ by $(k/x)y$ preserves $h$. Different reduced collisions with consistent requirements on their common primes can all be applied individually to the same input. The union of the required exponents gives the smallest such input. This turns a search for many equal values into a search for mutually compatible pairs. For example the collision $315,351$ applies to $K$.

To extend an odd family at $Y$, pick an odd multiplier $z$ using no primes of the old inputs. Search in prime coordinates for a new $w$ with
$$
 v(h(w))-v(h(z))=v(Y)-\epsilon v(2).
$$
With $\epsilon=0$ seek an extra odd input to $Yh(z)$. With $\epsilon=1$ allow even $w$ and seek an extra input to $Yh(z)/2$. Try bounded prime powers at a finite set of bases. Off this set the remaining squarefree additions are forced as above. Efficient choices include indexing small bases by the coordinates at $2,3,5,7,11,13$ and matching the complementary coordinates from the other bases. Pairs of larger bases can be tried jointly when their two changes cancel at both of those bases.

In the first search, putting $u=47^5\cdot53^3\cdot67^2\cdot409\cdot1723\cdot14621$, the five odd inputs at $h(K/u)$ led to six at $h(K)$. In the second, compatible multipliers were merged by taking the union of the prescribed prime powers, counting a repeated prescription only once. The table lists only the fresh factors at each step. Discovery gives candidates. The next check establishes exact counts.

## Two independent exact counts

[certify.py](certify.py) uses the multiplicative coordinates. For each base $p\mid n$ include precisely the choices $e\ge0$ such that $h(p^e)\mid n$. These are finite since $p^e\mid n$. For an odd-input count force $e=0$ at 2. If an odd base has just the two choices $0,1$, defer it. All the deferred choices independently contribute zero or one in their own coordinates.

Enumerate the other choices, one per remaining base, adding $v(h(p^e))$. The sum must equal $v(n)$ except at deferred coordinates, where it can also be one less. Every successful sum therefore gives exactly one input. To prune a partial choice, bound every still possible coordinate by adding the separate minima and maxima of the remaining rows. An interval missing the required value or values eliminates that branch. The checker also reevaluates $h$ directly on each returned input.

[seeds.py](seeds.py) independently works with integers. Take the same allowable powers in an order selected to process primes with few possible sources first. At each stage divide the remaining target by the image of the next selected power, whenever possible. To prune, form the product over remaining bases of the least common multiple of their allowed images. Every possible remaining product divides this bound. Memoize solutions by position and remaining target. The checker compares the two complete input lists at each of the twelve counts. Both implementations recompute the image of each individual input. They share the seed data and the assumption of primality for the large Mersenne primes.

Run `python3 -IB seeds.py` from this directory with Python 3.9 or newer. This includes both inversions, verifies the factorizations against the recipe, checks the local exclusions, rejects a wrong multiplicity, an insufficient exponent cutoff and a composite factor, and checks coverage of the whole interval. The list of exponents is included so the calculation needs no network. The checker tests that the exponents are prime. Primality of the corresponding Mersenne numbers is a cited external input.

## From the seeds to 300

Use any subset $T$ of the 48 primes $M_p=2^p-1$ with exponent $p\ge13$ among the 52 entries of the [GIMPS table](https://www.mersenne.org/primes/). For each seed $C$ put $a=v_2(C)$. The finite checks give $M_p\nmid C$, $M_p\nmid h(q^e)$ for every odd prime power $q^e\mid C$, and $2^b-1\nmid C M_p$ for multiples $b$ of $p$ with $2p\le b\le p+a+1$. Checking all prime exponents through the greater of $a+1$ and the largest bit length of the local $h(q^e)$ suffices. Beyond that, the local terms and the prime divisors of $C$ are smaller than $M_p$, and the interval for $b$ is empty.

An input of $C\prod_{p\in T}h(M_p)$ has the form $2^{b-1}u\prod_{p\in T\setminus U}M_p$ with $u$ an odd divisor of $C$. Comparing images gives
$$
 2^{b-1}(2^b-1)h(u)=C\prod_{p\in U}2^p M_p .
$$
Each omitted $M_p$ forces $p\mid b$ by the order of 2. Also $b\le a+1+\sum_{p\in U}p$. Two or more omissions are impossible since the product of the distinct omitted exponents exceeds their sum by at least $13\cdot17-13-17=191>a+1$. A single omission forces $b=p$ by the checked exclusions, leaving $h(u)=2C$. No omission leaves the original $f(C)$ inputs. Hence the exact count is $7+i+6\lvert T\rvert$ for seed $i$. These six progressions give 7 through 300.

For $1\le j\le6$ use half the product of any $j$ distinct $h(M_p)$. The same comparison with no old odd part gives $b=\sum_{p\in U}p$ and $2^b-1=\prod_{p\in U}(2^p-1)$. Exactly one omission is necessary and sufficient by $(2^x-1)(2^y-1)<2^{x+y}-1$ for positive $x,y$. Thus these targets have exactly $j$ inputs.

Finally the [prime extension lemma](README.md#3-why-each-multiplicity-recurs-infinitely-often) supplies infinitely many targets for each attained multiplicity by adjoining the image of one sufficiently large prime congruent to 1 modulo 4.
