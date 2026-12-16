# How often does the endpoint test miss?

Take the [mixed-pair construction](rooted-pairs.md) at order $2m$,
with $m\ge2$. In each pair require at least one endpoint root.
Allow the other root and the spanning root to be arbitrary.
There are $m^m$ such lists up to reversing each path. Can a short
displacement test cover almost all of them, even when many odd-order
roots may be central?

**Yes. The exponential rate depends on the least prime factor of $m$.**
For even $m$ the fraction missed is $\exp(-m+o(m))$. For prime $m$
the number of lists missed is at most $C^m$ out of $m^m$ for an
absolute constant $C$.

A miss means that the displacement test with $p=1$ does not certify
the list. The list could still have a rooted packing. Indeed the
[finite check](even.md) covers *all* lists through order 20, including
the misses below. The positive certificates here use only the
quadratic construction.

## 1. Two ways to count

Use the convention of [the constructor](rooted_pairs.py).
If both roots are endpoints, anchor the path on the left. Test all
attainable displacement sums with at most one mirror hit of each
type. Always accept a spanning endpoint by the separate anchor case.

* $P_m$ is the fraction of the $m^m$ lists missed.
* $Q_m$ is the fraction of the $m^{m-1}$ pair profiles for which
  *at least one* spanning choice is missed.

**Theorem.** Write $\ell$ for the least prime divisor of $m$.
Both $R_m=P_m$ and $R_m=Q_m$ satisfy
$$
              \log R_m = -m\log\ell + O(m)
$$
as $m$ grows, with an absolute constant. Along any sequence with
$\ell$ fixed,
$$
   \log R_m = -m\left(1+\frac{\ell-2}{\ell-1}\log\ell\right)
               + O_\ell(\log m).
$$
The logarithms are natural. Equivalently, in the fixed-factor case
the $m$th roots of both fractions converge to
$e^{-1}\ell^{-(\ell-2)/(\ell-1)}$.

## 2. Independent increments and a lower bound

Choose a uniform pair profile. Its $m-1$ rows are independent.
In row $h$ the variable root has two choices of displacement
differing up to sign by $u_h$. Include $u_h=0$ when the root is
central. The exact multiplicities among the $m$ row choices are

| Value | Multiplicity |
|---|---:|
| Each of $0,\ldots,h-1$ | 1 |
| $h$ | $m-h$ |

Indeed a variable left root has shorter distance $d=1,\ldots,h$
and $u_h=h-d$. The other $m-h$ choices have a variable right root.

For a divisor $q>1$ of $m$ the number of choices with $q\mid u_h$ is
$$
       N_h(q)=\lceil h/q\rceil + (m-h)\mathbf{1}_{q\mid h}.
$$
If all $u_h$ are divisible by $q$, every attainable sum is in a
single residue class modulo $q$, even before restricting mirror
hits. The $m$ possible spanning roots have all $m$ displacements
exactly once. At most $m/q$ pass the sum test, plus at most one
extra endpoint. Thus
$$
  \left(1-\frac1q-\frac1m\right)
  \prod_{h=1}^{m-1}\frac{N_h(q)}m
           \ \le\ P_m\ \le\ Q_m .                                      \tag{1}
$$
Taking $q=\ell$ and using $N_h(q)\ge h/q$ gives the lower bound
on the first logarithmic scale. Here $\sum_{h<m}\log(h/m)=-m+O(\log m)$,
for example by integral comparison.

For fixed $q$, separating the multiples of $q$ gives
$$
 \begin{aligned}
 \frac1m\sum_{h<m}\log\frac{N_h(q)}m
  &= \frac{q-1}{q}\int_0^1\log(x/q)\,dx\\
  &\quad +\frac1q\int_0^1\log(1-(1-1/q)x)\,dx
          +O_q(\log(m)/m)\\
  &=-1-\frac{q-2}{q-1}\log q+O_q(\log(m)/m).
 \end{aligned}                                                         \tag{2}
$$
The ceiling changes the sum of logarithms by $O_q(\log m)$ since
the error per nonmultiple is at most $q/h$. For the integrals,
the monotone sums on mesh $q/m$ have the same error bound after
handling the initial interval at zero separately.

## 3. From a miss to an incomplete subset sum

Set $z_h=u_h$ except in a row with a possible mirror hit, where
we put $z_h=0$. There are at most four such choices out of $m$
per row. For a variable right root one of $v,v+h$ would have to
equal $m/2$. For a variable left root one of the two physical
positions would have to be $m$ or $m+1$. The near position
$d+1\le h+1\le m$ reaches $m$ only at the center of the last
row, where the far position agrees with it.

The test can realize a translate of
$$
                   S=\sum_{h=1}^{m-1}\{0,z_h\}\subseteq\mathbb Z_m .
$$
In a row with a possible hit, freeze a choice avoiding the hit
unless it is forced. Only the center of the last left fragment
can force one. On the other rows reversing the sign of an
increment only translates its two-element set.

A miss therefore requires $S\ne\mathbb Z_m$. Divide by the
subgroup of translations fixing $S$. In the cyclic quotient of
order $q>1$, the subset sums of $v_h=z_h\bmod q$ have no
nonzero period. Call such a set aperiodic.

For a fixed quotient size $q$, at most $(q-1)(q-2)$ of the
$v_h$ can be nonzero. Indeed $q-1$ copies of any nonzero residue
would give an entire nontrivial subgroup of subset sums, producing
a period in the final set. At each other index there are at most
$N_h(q)+4$ row choices. Choosing the exceptional indices and
allowing all $m$ values there costs only a polynomial factor in
$m$ for fixed $q$. Moreover
$\sum_{h<m}\log(1+4/N_h(q))=O_q(\log m)$.
Consequently the log probability for this quotient is at most
$$
               \sum_{h<m}\log\frac{N_h(q)}m+O_q(\log m).               \tag{3}
$$

We need a uniform bound for growing quotient sizes. The next two
sections prove that the probability for any given $q$ is at most
$\exp(Cm)q^{-m}$ with an absolute constant $C$.

## 4. A growth bound in a finite abelian group

If $A+B$ is aperiodic, $A$ is nonempty and $|B|\ge2$, then
$$
                       |A+B|\ge |A|+|B|/2 .                            \tag{4}
$$

Here is an elementary proof of the needed bound. Translate $B$
to contain 0 and let $H$ be the subgroup it generates. Some
coset of $H$ meeting $A$ has its sum with $B$ strictly smaller
than the coset. Otherwise $H$ gives a period. It suffices to
prove the growth bound for this one coset, translated into $H$.

Among nonempty $X\subset H$ with $X+B\ne H$ minimize
$\kappa=|X+B|-|X|$, and choose a smallest minimizer $D$ containing 0
by translation. The negative of $H\setminus(D+B)$ is also
a minimizer. Indeed its sum with $B$ avoids $-D$, so the growth
is at most $\kappa$. Hence $2|D|+\kappa\le |H|$.

For $d\in D$, the sets $D$ and $D+d$ intersect. Their intersection
grows by at least $\kappa$ on adding $B$. Thus the union of their
sums with $B$ has size at most
$2(|D|+\kappa)-(1+\kappa)<|H|$. The union of the original sets
also grows by at least $\kappa$. Inclusion-exclusion now forces
equality for the intersection, which must equal $D$ by minimality.
Thus $D+d=D$ for all $d\in D$. It follows that $D$ is a subgroup.
Since $B$ generates $H$, it meets at least two cosets of this proper
subgroup. Therefore $\kappa=|D+B|-|D|\ge |D+B|/2\ge |B|/2$,
as claimed.

## 5. Counting aperiodic cases

In the quotient, remove the zero terms of the list $(v_h)$. Take a
largest subcollection having distinct subset sums, delete it and
repeat. Write $r_j$ for the successive block sizes. Each block
contributes a set of $2^{r_j}$ subset sums. Every partial sum of
these sets is aperiodic since a period would persist. Applying (4)
at each addition, starting from $\{0\}$, gives
$$
        \sum_j 2^{r_j-1}\le q-1,\qquad \sum_j r_j^2=O(q).                \tag{5}
$$

There are only $\exp(O(m))$ possible residue lists $(v_h)$.
To see this, record for each occurring size $r$ the first block of
that size. This requires $O((\log q)^3)$ bits since $r\le\log_2 q$.
At the time that block was selected, every remaining term was
a signed sum of its elements with coefficients in $\{-1,0,1\}$.
Otherwise adjoining the term would preserve distinct subset sums.
Hence each list entry in a block of size $r$ can be recorded by
its size in unary and $r$ coefficients referring to that first
block. A zero entry can be recorded with size zero. By (5) the
total cost is $O(m+\sum_j r_j^2)=O(m)$ bits.

Only $O(m/\log q)$ indices can satisfy $v_h=h\bmod q$. For
large $q$, use the threshold $L=\lfloor \log q/(2\log 3)\rfloor$.
The entries in smaller blocks and zero entries lie in a set of at
most $1+\sum_{r<L}3^r=O(\sqrt q)$ residues by the same encoding.
Each such residue occurs at most $m/q$ times among the indices.
The larger blocks contain at most $\sum_j r_j^2/L=O(q/\log q)$
entries. Bounded $q$ can be absorbed into the constant.

For any specified residue list, outside these exceptional indices
the option of multiplicity $m-h$ cannot help except for the
at most four choices frozen at zero. The row probability is at
most $(\lceil h/q\rceil+4)/m\le6/q$. Allow all choices on the
exceptional indices. Independence now bounds the probability of
the list by $\exp(O(m))q^{-m}$. The exponential count of lists
preserves that bound.

Summing over divisors $q\ge\ell$ proves the uniform estimate in
Section 1. For fixed $\ell$, the bound just proved makes all
sufficiently large $q$ exponentially smaller than the lower bound
(1) at $\ell$. For the finitely many remaining divisors use (2)
and (3). The function $(q-2)\log(q)/(q-1)$ increases for $q\ge2$,
so the largest rate comes from $q=\ell$. This concludes the proof.

## 6. Exact counts

Run `python3 -IB rooted_pair_rate.py` here. The
[finite counter](rooted_pair_rate.py) groups prefixes by attainable
residue sets at each of the four possible mirror-flag states.
For equal sums a state that has used fewer flags subsumes any
state using a superset of its flags.

| $m$ | Pair profiles missing a choice | Complete lists missed | Total complete lists |
|---:|---:|---:|---:|
| 3 | 3 | 4 | 27 |
| 4 | 26 | 41 | 256 |
| 5 | 132 | 183 | 3,125 |
| 6 | 1,289 | 2,509 | 46,656 |
| 7 | 5,621 | 8,384 | 823,543 |
| 8 | 88,272 | 185,888 | 16,777,216 |
| 9 | 204,247 | 356,352 | 387,420,489 |
| 10 | 6,200,095 | 14,328,837 | 10,000,000,000 |
| 11 | 7,262,773 | 11,299,354 | 285,311,670,611 |
| 13 | 216,592,495 | 341,415,380 | 302,875,106,592,253 |
| 15 | 14,507,099,168 | 52,303,117,794 | 437,893,890,380,859,375 |

The program cross-checks the counts through $m=6$ by enumerating
the pair profiles with the [ordinary constructor](rooted_pairs.py).
It also enumerates all 28,777 pairs of nonempty subsets with
aperiodic sums in cyclic groups of orders two through eight,
checking (4) whenever $|B|\ge2$.
