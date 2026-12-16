# How many unrooted layouts do rooted paths need?

The [odd-order path construction](path-offsets.md) varies a decomposition when
the prescribed roots change. Some such variation is necessary. At order 101,
even **350 million** fixed decompositions cannot cover every list of path
roots. More generally the necessary number grows at least exponentially.
In the other direction, *every* ordinary decomposition into trees supports
many assignments of distinct roots, with a bound depending only on the
individual trees.

## Counting conventions

Fix an edge partition of $K_n$ into copies of $T_2,\ldots,T_n$, one tree
of each order. Call this a layout. We can relabel the host globally, choose any
isomorphism onto each fixed copy, and put $T_1$ on any label. All these moves
are free. The [rooted question](rooted.md) prescribes a vertex of each tree
and asks for all its images to be distinct.

* Count a **profile** by the automorphism orbit of the root in each tree.
  One profile therefore covers all choices differing only by isomorphisms.
* Count an **assignment** by the actual label in each copy chosen as root,
  requiring distinct labels. The singleton has exactly one remaining label.

Write $H$ for the number of supported profiles and $W$ for the number of
assignments. Each assignment determines one profile, so $H\le W$. For paths
the orbit is the distance to the nearer endpoint and the total number of
possible profiles is
$$
 R_n=\prod_{i=1}^n\lceil i/2\rceil
    =\lfloor n/2\rfloor!\,\lceil n/2\rceil!.
$$

## A ceiling by entropy

Let $A$ have entry 1 at row $i$, column $v$ when label $v$ occurs in the
copy of $T_i$, and 0 elsewhere. Give the singleton row all ones. Then $W$
is the permanent of $A$, the sum over permutations of the products of their
chosen entries. With $r_i$ the row sums, Brégman's inequality gives
$$
 H\le W\le U_n=\prod_{i=1}^n(r_i!)^{1/r_i}
       =(n!)^{1/n}\prod_{i=2}^n(i!)^{1/i}.
$$
One could first fix the singleton and sum over its $n$ locations, obtaining
the slightly weaker factor $n$ in place of $(n!)^{1/n}$.

Here is the [entropy argument of Radhakrishnan](https://doi.org/10.1006/jcta.1996.2727).
Assume $W>0$. Take a uniform assignment, with entropy $\log W$. Reveal its
rows in an independent uniform random order. By the chain rule conditional
on this order, each row contributes at most the expected logarithm of its
number of still available labels. To compute that expectation, fix the
whole assignment temporarily. The $r_i$ allowed labels in row $i$ are
used by $r_i$ rows, including row $i$ itself. Its rank among these rows is
uniform, so its available count is uniform on $1,\ldots,r_i$. Summing
$\log(r_i!)/r_i$ proves the bound.

For paths a collection covering all profiles thus has at least
$\lceil R_n/U_n\rceil$ layouts. Stirling's estimate gives
$$
 \log U_n=\log(n!)-n+O(\log^2 n),\qquad
 \log R_n=\log(n!)-n\log2+O(\log n).
$$
In particular the fraction any one layout covers is at most
$(2/e)^n\exp(O(\log^2 n))$. The required collection size has lower
exponential rate $e/2$ wherever universal collections exist.

| Order | Certified necessary number of path layouts |
|---:|---:|
| 21 | 2 |
| 51 | 841 |
| 101 | 350,968,260 |
| 201 | 517,617,016,240,784,755,949 |

This counts fixed decompositions into individual copies. A short algorithm
or a single formula may select among very many such layouts. The
[obstruction to a fixed split](rooted-fixed.md) involves a different
restriction, where whole groups of trees can rearrange their edges inside
preassigned hosts.

## A floor from the edges of the decomposition

For $i\ge2$ let $d_i(v)$ be the degree in the copy of $T_i$, zero at absent
labels. Set $\Delta_i=\max_v d_i(v)$ and
$$
 M_i=\max_{v\in V(T_i)} d_i(v)\,|\mathrm{Orb}_{T_i}(v)|.
$$
For **every** layout,
$$
 W\ge\frac{(n!)^2}{n^n\prod_{i=2}^n\Delta_i},
 \qquad
 H\ge\frac{(n!)^2}{n^n\prod_{i=2}^n M_i}.
$$

To see this, give each entry capacity $D_{iv}=d_i(v)/(i-1)$, and put
$D_{1v}=1/n$. There is a doubly stochastic matrix $B$ with $0\le B\le D$
entrywise. Indeed, send one unit from a source to each row and one unit
from each label to a sink, with the indicated row-to-label capacities.
By max-flow/min-cut we need only check, for any set $I$ of rows and set
$K$ of $k$ labels on the source side,
$$
 \sum_{i\in I,\ v\notin K}D_{iv}\ge |I|-k.
$$
If $k=0$, each full row has capacity at least one. For $k\ge1$ let $e_i$
be the number of edges of $T_i$ inside $K$. These numbers sum to
$\binom k2$ and $0\le e_i\le i-1$. Hence
$$
 \sum_{i=2}^n \frac{e_i}{i-1}\le k-1.
$$
In fact the decreasing weights favor filling rows $2,\ldots,k$ first,
whose combined capacity in edges is exactly $\binom k2$. Each edge outside
that initial allocation replaces a missing earlier edge of at least equal
weight. Every edge not internal to $K$ contributes at least one degree
outside $K$. Thus the nonsingleton rows in $I$ alone supply at least
$|I\setminus\{1\}|-(k-1)\ge |I|-k$, as needed.

By the [Egorychev–Falikman theorem, Theorem 37](https://arxiv.org/pdf/1403.4653#page=36)
([Falikman's paper](https://doi.org/10.1007/BF01163285)),
$\operatorname{per} B\ge n!/n^n$. Its positive terms are assignments.
Each term is at most
$$
 \frac{1}{n}\prod_{i=2}^n\frac{\Delta_i}{i-1}
      =\frac{\prod_{i=2}^n\Delta_i}{n!}.
$$
For one profile, sum over the specified orbits in rows $i\ge2$,
dropping the distinctness constraint for an upper bound. Each valid tuple
has only one singleton completion, of weight at most $1/n$. Degrees are
constant on an orbit, so the combined weight of the profile is at most
$\prod_{i=2}^n M_i/n!$. These two bounds prove the claims.

For paths and $n\ge3$, $M_2=M_3=2$ and $M_i=4$ for $i\ge4$. Consequently
$$
 \frac{H}{R_n}\ge
 \frac{16 n!\binom{n}{\lfloor n/2\rfloor}}{4^n n^n}
 \sim 32(2e)^{-n}.
$$
This lower bound measures coverage inside a given layout. It does not
control overlap between layouts or give an upper bound on the size of a
covering collection.

## Checks

Run `python3 -IB layouts.py` with [walecki.py](walecki.py) adjacent.
The [checker](layouts.py) uses exact integers. It checks the fixed-sum
path layout and the nested stars through order 14, plus one seeded
Walecki split at each even order in that range. Across 35 layouts it
verifies all 87,376 label subsets, maximizing the cut deficit over row
sets by including precisely the rows with positive deficit. It counts
assignments by subset dynamic programming. Through order 10 it separately
enumerates the assignments, deduplicates profiles and tests the entropy
bound after raising to a common integer power. For the large-order table
it rounds each factorial root **up** to the next multiple of $10^{-10}$
or leaves it exact, then takes a ceiling after division.
