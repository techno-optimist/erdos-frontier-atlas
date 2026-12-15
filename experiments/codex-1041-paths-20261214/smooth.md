# Degree families with prescribed prime factors

The counterexamples of [the sixteenfold argument](sixteen.md) extend to all
positive integers $n$ with prime factors at most 23 satisfying at least one
of the following conditions. Write $j=v_3(n)$ and $k=v_2(n)$.

* $n$ is divisible by at least one of $25,49,121,169$.
* $j=2$ or $j\ge4$.

Consequently there are at most $O((\log X)^4)$ omissions among
the order $(\log X)^9$ such smooth degrees up to $X$. Indeed an
omission has the exponents of $3,5,7,11,13$ bounded, leaving only
$2,17,19,23$ unrestricted. This concerns relative density within a
set of ordinary density zero.

The conclusion in every claimed degree is the full one of
[fourteen.md](fourteen.md), including simple roots in the open unit
disc, monic polynomials arbitrarily close to $z^n-1$, and length or
one-dimensional Hausdorff measure greater than two for paths or
connected sets joining distinct zeros in the open unit lemniscate.

Additional exact replays use Python 3.9+ and the standard library.
Keep them beside [multipliers.py](multipliers.py),
[interval.py](interval.py) and [evenpaths.py](evenpaths.py).

~~~sh
python3 -IB twentyeight.py
python3 -IB wide.py
python3 -IB finite.py
~~~

## 1. The arithmetic

Start from one row of this table. Every entry has an admissible
pattern with zero middle coefficient when even. When $k\equiv3\pmod4$, multiply
by 8 as the **last** step. In every column fill the remaining
power of 2 with factors of 16.

| Condition | $k\equiv0$ | $k\equiv1$ | $k\equiv2$ | $k\equiv3$ | Extra multiplier when $j$ is odd |
|---|---:|---:|---:|---:|---:|
| $49\mid n$ | 7 | 14 | 28 | 7 | 21 |
| $j=2$ or $j\ge4$ | 9 | 18 | 36 | 9 | 27 |
| $121\mid n$ | 11 | 22 | 44 | 11 | 33 |
| $169\mid n$ | 13 | 26 | 52 | 13 | 39 |
| $25\mid n$, $j$ even | 25 | 50 | 20 | 25 | — |
| $25\mid n$, $j$ odd | 15 | 30 | 20 | 15 | 15 only if $k\equiv2$ |

The congruences are modulo 4. Use the indicated extra multiplier
**first** so the finite-input restrictions of Section 3 are obeyed.
It consumes one factor of 3 except for 27, used only when $j\ge5$.
In the last row the factor of 3 either occurs in the start or in
that extra multiplier. The remaining exponent of 3 is nonnegative
and even. In every row the start and extra multiplier together
consume at most the available number of each other prime.
Use factors of $5,7,9,11,13,17,19,23$ as needed before any final
eightfold step. These are available by [near.md](near.md),
[neutral.md](neutral.md), [sevenfold.md](sevenfold.md) and
[evenseven.md](evenseven.md). The angle and slit estimates apply
at each step.

There are also examples in degrees $2^{4a+5}$ for every $a\ge0$,
by starting from 32. Together with the powers from
[sixteen.md](sixteen.md), this covers $2^k$ for $k\ge4$ with
$k\not\equiv2\pmod4$.

## 2. Additional starting degrees

Use [the same construction](interval.md) in degree 28 with the
data of [twentyeight.py](twentyeight.py). The extra starting
degrees $25,26,30,32,36,44,50,52$ use [wide.py](wide.py), with the following
changes in precision. In the four lists $a,b,d,w$ the divisors
are $10^{38},10^{28},10^8,10^4$. Take $\delta=10^{-22}$.
In the critical-level comparisons use
$\Re e_0+E<-5\cdot10^{-25}$ and $\Re e_0-E>10^{-23}$
respectively. For the two approximate directions it suffices that
their distance exceeds $1/2$ since the error radii are $10^{-6}$.
The remaining tests, including the slit circle of radius $.002$,
are unchanged.

To evaluate the Taylor coefficients efficiently, let $b$ be the
integer pair for the center before division, $D=10^{28}$ and
$S=10^{38}$. Integer Horner expansion gives the coefficients $c_j$
of $SD^n Q((b+t)/D)$, so $e_j=c_j/(SD^{n-j})$.
The numerical search used the continuation idea of [interval.md](interval.md)
followed by higher precision Newton corrections. The sign margins are
small enough that direct floating-point evaluation can misclassify
an outer critical level. The replay uses only integer and rational
arithmetic for all of these decisions.

The remaining starting degrees are from [the seven](seven.md),
[nine](paths.md) and [interval](interval.md) proofs.

## 3. Three fixed multipliers on specific inputs

The [multiplier proof](multipliers.md), [cubic calculation](near.md)
and [even input argument](neutral.md) give the following lifts
with the new checks in [finite.py](finite.py).

| Multiplier $q$ | Allowed inputs $m$ | Approximate values of $C$ in input order |
|---:|---|---|
| 27 | 9, 18, 36 | $21040.86,21040.86,21040.86$ |
| 33 | 11, 22, 44 | $-2.074,-2.055,-2.052$ |
| 39 | 13, 26, 52 | $93.74,93.74,93.74$ |

As before the input must be admissible and have zero middle coefficient
if even. Every even output retains this property. The lift at a given
input degree is a conditional statement, requiring such an input.

For each $q$ use $F(T)=T^q+\sum_{i=1}^{a}f_iT^i$, $a=(q-1)/2$.
The coefficients $f_a$ are respectively $2,-2,2$.
Use the vector order of [multipliers.md](multipliers.md), Section 1,
now with denominator $10^{24}$. The replay applies the same interval
Newton existence test at radius $10^{-17}$ and verifies correction
bounds $<10^{-18}$. It uses the resulting enclosure directly. Thus
$g=f_1\ne0$, and the $2a$ critical points are simple, have real
critical values, and consist of two real roots and $a-1$ conjugate
pairs.

For the mean and alternating modes use the same real matrices as
in the cited proofs. In the paired modes, with $M$ the largest input
on the row, verify invertibility for every $p=k/M$ with
$1\le k<M/2$. Every required frequency occurs since $m\mid M$.
The cubic check uses equation (1) of [near.md](near.md), now directly
at $p=r=\lfloor(m+1)/3\rfloor/m$, $s=1-2p$ for each input $m$.
All three indices are strictly below $m/2$. Checking $C(p,r,s)\ne0$
suffices, without interpolation. Thus the common level can be made
negative, and continuation, central convergence and angle control
hold just as for the earlier multipliers. In particular the projected
angle loss bound uses only $q\ge5$ and the prescribed real critical
values.

The finite checks retain the mesh $2^{-100}$ and outward rounding.
For sharper enclosures the new script performs row combinations before
interval elimination. A candidate matrix $R$ with entries integer
multiples of $2^{-100}$ is formed by approximate elimination on the
midpoints. The subsequent test encloses $RA$ for the original
interval matrix $A$ and checks all pivots in that product. This
proves $RA$, hence both square factors, invertible for every allowed
$A$. Each solve uses right side $Rb$ enclosed in the same manner.
Consequently no accuracy assumption on the approximate inverse is
needed. The determinant returned by this routine is for the product.
Only nonvanishing is used.

## 4. A shorter list for 13-smooth degrees

For every positive $n$ with all prime factors at most 13 we now
have counterexamples except possibly for
$$
       n=d\,2^k,\qquad d\in E\cup\{1,5,15,21\},
       \qquad E=\{3xyz:x\in\{1,9\},\ y\in\{1,11\},\ z\in\{1,13\}\}.
$$
When $k\ge4$ and $k\not\equiv2\pmod4$, only the eight odd parts
in $E$ need be excepted. In particular the possible omissions in
this smaller set of smooth degrees number $O(\log X)$ up to $X$.

Indeed the first claim of this note leaves only 48 odd parts,
namely $3^j5^a7^b11^c13^e$ with $j\in\{0,1,3\}$ and all four
other exponents zero or one. Run

~~~sh
python3 -IB degrees.py
~~~

The [replay](degrees.py) starts with the proved patterns, adjoining
the nine specific outputs of Section 3. It tests membership by
dividing out permitted multipliers recursively, allowing the
eightfold step only at the very end of a construction. The checks
for $0\le k\le7$ give both exception lists. For any $k\ge8$ use
the result for the congruent exponent in $[4,7]$ and insert the
required number of sixteenfold steps before any final eightfold
step. The possible exceptions describe only the limits of this
argument.
