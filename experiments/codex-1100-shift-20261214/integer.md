# A logarithmic saving at every higher integer transition

Use the notation of [regime.md](regime.md). For every fixed integer
$d\ge3$, with $r\to\infty$ and $k/r\to d$, put $s=(k-dr)_+$. Then
$$
  k^{d-1}(1+s)\ \ll_d\ g_r(k)\
          \ll_d\ \frac{k^d}{\log(k/(1+s))}.                   \tag{1}
$$
In particular the number of starts is $o(k^d)$, even if the ratio
approaches $d$ from above arbitrarily slowly. The two estimates need
not have the same order. The proof of the saving uses only the linear
structure of the subset sums.

## Lower estimate via a single moving carry

The diagonal order of [regime.md](regime.md) with $d-1$ groups gives
$\gg_d k^{d-1}$ starts. For $s\ge d-1$ we get the extra factor $s$
by putting a negative shift in one group, as in [strings.md](strings.md),
and using starts that cross from one value to the next.

In detail, take any $m\ge r+1$, use one group of size $r$ and $d-1$
groups of size $m$, and set
$$
 L_j=\frac{m^j-1}{m-1},\qquad L=L_{d-1}.
$$
Order first by the vector of group sizes. In the block with one atom
per group use indices $0\le x<r$ and $0\le y_j<m$ for $0\le j<d-1$.
Order this block next by
$$
                U=-xL+\sum_{j=0}^{d-2} y_j m^j
$$
and then by **decreasing** $x$. All rows are additive, using sums
of indices in each group. Complete the order by individual indicators
and take a sufficiently large radix to obtain positive integer weights
with distinct subset sums.

Each $0\le U\le(m-r)L$ gives exactly $r$ consecutive entries, one for
each $x$, since $0\le U+xL\le(m-1)L=m^{d-1}-1$. Every $r$ consecutive
entries in the union of these blocks form a successful window. Indeed
they have one of each $x$ and use values $U+\delta_x$ for a fixed $U$
and nondecreasing $\delta_x\in\{0,1\}$, by the decreasing tie order.
At each digit $j$ the resulting $y_j$ is the reduction modulo $m$ of
$$
          u_j+x+\left\lfloor\frac{(U\bmod m^j)+\delta_x+x L_j}{m^j}
                           \right\rfloor ,
$$
where $u_j$ is the corresponding digit of $U$. The floor is
nondecreasing in $x$ and lies in $\{0,1\}$ since $x L_j<m^j$.
This includes $j=0$, where it is just $\delta_x$. The unreduced
entries are strictly increasing with span at most $r<m$, so they
are distinct modulo $m$.

We obtain the explicit bound
$$
            g_r\big(r+(d-1)m\big)\ \ge\ 1+r(m-r)L.             \tag{2}
$$
Use $m=r+\lfloor s/(d-1)\rfloor$ and append any extra atoms with
weights larger than the current total. This proves the lower
estimate in (1).


## Trimming

Fix the weights, with $G>0$ successful starts, and set
$\rho=\min(1,G/k^d)$. Throughout the proof $k/r$ is close to $d$,
and implicit constants depend only on $d$. We can suppose
$\rho>1/\log k$, since otherwise (1) already holds for this order.

Count only windows that do not contain the empty set. Let $a$ be the
number of entries of size below $d$ in such a window. Summing $a$
over the windows gives $O_d(k^d)$ since a subset occurs in at most
$r$ windows. Retain at least $G/2$ starts with $a\le C_d/\rho$,
choosing $C_d$ large enough. The number of atoms outside entries
of size exactly $d$ is uniformly at most
$$
                     Q=O_d(s+1/\rho).
$$
Indeed the total excess over $d$ of the larger entries plus the
number of unused atoms equals $k-dr$ plus the deficits from smaller
entries, at most $s+da$. Each larger entry has size at most $d+1$
times its excess.

Choose starts in a single residue class modulo $r$. This gives
$\gg_d \rho k^{d-1}$ windows disjoint as intervals of positions,
in particular having no common subset. For each window let its
span be the difference of its last and first values. In this list
remove the first or last window if its span exceeds the gap from
the end of the first to the start of the last. Repeat until no such
removal is possible.

There are $O(k\log k)$ removals. Indeed the spans removed at the
first end, in reverse order, each exceed the sum of all the earlier
ones on that list. At each removal the later removals from the same
end lie strictly between the two current extremal windows (if the
list ever reaches one window, leave it). Thus $m$ such spans have
$2^m$ distinct subset sums, all signed integer combinations of the
$k$ given weights with coefficients in $[-m,m]$. Consequently
$2^m\le(2m+1)^k$. The last end works identically.

Since $d\ge3$ there remain $L\gg_d\rho k^{d-1}$ windows.
If their total range is $[a_0,a_0+\Delta]$, the gap between the
first and last windows is at least $\Delta/3$.

## Compressing the weights

Call the entries of size exactly $d$ edges. Each window supplies
a matching of edges covering all but at most $Q$ atoms. Delete each
atom occurring in edges in fewer than $L/2$ windows. At most $2Q$
atoms are deleted, by summing nonoccurrences. Discard all edges
touching them. Each remaining matching now misses at most
$(1+2d)Q$ of the remaining atoms.

If $2Q k^{d-2}\ge L/4$, then $Q\gg_d \rho k$ and we may skip
directly to the conclusion below. Otherwise every remaining atom
belongs to at least $L/4$ remaining edges. Indeed through a fixed
remaining atom and a deleted one there are at most $k^{d-2}$ edges
in the entire list, as no subset repeats.

Subtract $a_0/d$ from every remaining weight and divide by $\Delta$.
All remaining edge sums lie in $[0,1]$. Among the normalized atom
weights choose a maximal set $z_1,\ldots,z_h$ with all pairwise
distances greater than one. For each chosen atom, deleting it from
its incident edges produces at least $L/4$ distinct subsets of size
$d-1$. No such subset can arise for two chosen atoms since the two
edge sums would be more than one apart. It follows that
$$
         h\le 4\binom{k}{d-1}/L = O_d(1/\rho).
$$
Assign each atom to a center within distance one. Denote its
normalized weight by $z_j+e$, where $|e|\le1$.

For each remaining edge form its row of center multiplicities.
Let $A$ have all these rows. The entries of $Az$ have absolute
value at most $d+1$, and each row has Euclidean norm at most $d$.
There is a new vector $y$ with
$$
                  Ay=Az,\qquad \|y\|_\infty\le \exp(O_d(h)).
$$
Indeed choose a maximal nonsingular minor of size $p$. Set all
other coordinates to zero and solve on these $p$ rows. The solution
works on every row by the rank condition. The denominator in
Cramer's rule has absolute value at least one by integrality and
every numerator is at most $(2d+1)^p$ by Hadamard's inequality.

Replace each normalized weight $z_j+e$ by $y_j+e$. This keeps **all**
remaining edge sums unchanged and bounds every atom weight in
absolute value by $B=\exp(O_d(1/\rho))$. These auxiliary weights
need not induce the original order on any other subsets.

## Comparing two matchings

The first and last surviving matchings each cover all but $O_d(Q)$
of the same set of $k-O_d(Q)$ atoms. Their edge counts differ by
$O_d(Q)$. Each edge of the last matching has normalized sum at
least $1/3$ greater than every edge of the first. If $Q$ is smaller
than a sufficiently small constant times $k$, pairing as many
edges as possible and using $[0,1]$ on the rest shows that the
totals differ by $\gg_d k$. Yet after the replacement each total
is within $O_d(QB)$ of the sum of all remaining atom weights.
Therefore
$$
                    k\le Q\exp(O_d(1/\rho)).
$$
The same estimate is immediate if $Q\gg_d k$ or in the earlier case
$Q\gg_d \rho k$. Since $Q=O_d(s+1/\rho)$, taking logarithms gives
$\log(k/(1+s))\ll_d 1/\rho$, which proves (1).


## A class where the lower estimate is sharp

The bound $O_d(k^{d-1}(1+s))$ holds for **all** successful windows,
including those outside the construction block, in the following
class. Take $d$ groups of $m_i=r+o(r)$ atoms each and put the
group-size vector first, in any order making each block consecutive.
In the block taking one atom per group choose two groups $A,C$.
Number the atoms of $C$ from $0$ to $m_C-1$. Assume that among the
entries with a fixed choice $x$ of the atom from $A$, the index
$z$ taken from $C$ is nondecreasing. More generally it can drop by
at most $H$ between **any** earlier and later entries with the same
$x$, for a fixed $H$. The implied constant may then depend on $H$.
The construction of (2) has $H=0$ by using its highest digit as $C$
and the negative shift group as $A$.

First consider windows wholly within the block taking one atom per
group. They require every $m_i\ge r$, hence $m_i\le r+s$. Compare
the earliest and latest successful windows in this block. If none
exist or they overlap we are done. They share at least $r-s$ choices
$x$ of the atom from $A$. For each common choice write $z_x,z'_x$
for its two indices in $C$. The two lists of $r$ indices each omit
at most $s$ elements of $C$, and restricting to the common $x$ omits
at most another $s$ in each. Thus
$$
                   \sum_x (z'_x-z_x)\le 2s m_C .
$$
Between the two windows every occurrence of a common choice $x$ has
its index in $[z_x-H,z'_x+H]$. This interval contains at most
$z'_x-z_x+2H+1$ possibilities (the bound is nonnegative by the
hypothesis). Each permits at most $O_d(k^{d-2})$ entries. The
$O(s)$ other choices of $x$ contribute $O_d(s k^{d-1})$ entries in
all. Adding the two windows proves the bound in this block.

A block consists of a single entry if every group is taken in full
or omitted. There are at most $2^d$ such blocks. Every other block
contains at least $\min_i m_i>r/2$ entries for large $r$. Thus a
window meets at most three blocks of this latter kind and takes
at least $(r-2^d)/3$ entries from one. By disjointness all group
counts of that block are at most $4$ for large $r$. There are only
$5^d$ such blocks and at most $2r$ windows crossing the boundary
of each. Finally a window wholly inside a block can use at most one
atom per group per entry, since $m_i<2r$. Outside the block already
treated this leaves only $O_d(k^{d-1})$ entries.

## Finite checks

Run `python3 -IB integer.py` for (2). The program sorts 32 full
strict subset orders up to 15 atoms and checks all 726 predicted
starts in them. Including larger cases it checks 387,823 windows
using the digit formulas. As a negative control, increasing tie
order fails with $r=3$, $m=4$ and two positive digits.
