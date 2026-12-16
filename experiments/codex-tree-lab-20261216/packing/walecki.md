# Rooting every path at prime order

Write $P_j$ for a path on $j$ vertices. In a [rooted packing](rooted.md)
each $P_j$ has a prescribed vertex, and those vertices must take distinct
host labels. An endpoint is a special choice. For example, the induction
for paths and stars in [Gyárfás and Lehel, p. 465](https://www.renyi.hu/~gyarfas/Cikkek/10_GyarfasLehel_PackingTreesOfDifferentOrderIntoKn.pdf#page=3)
asks for distinct endpoint representatives of the leading paths before
the first star in descending order.

**Prime-order theorem.** For every prime $p$, the paths $P_1,\ldots,P_p$
pack into $K_p$ with **arbitrary** prescribed roots, including interior
vertices on any or all of them. Consequently one can attach a new leaf
at each prescribed position and pack the resulting trees into $K_{p+1}$
with all those leaves at a single vertex.

The [offset argument](path-offsets.md) also works at odd composite
orders. A [finite replay](even.md) handles even orders through 20.
Here the prime case adds freedom to prescribe how the paths share cycles.

For odd $p=2m+1$ the proof permits any $m$ pairs of paths of positive
**edge lengths** adding to $p$ within each pair, together with a
singleton. Lengths may repeat. Even after fixing the step and orientation
of each pair as below, one may forbid **two rotations per pair**
independently. This uniform allowance is sharp.

## Why two paths reduce to one difference

Work in $\mathbb F_p$. Choose one nonzero step from each pair
$\{u,-u\}$ and assign the $m$ chosen steps bijectively to the pairs
of paths. Stepping by $u$ gives a Hamilton cycle. Every edge belongs
to exactly one cycle by its difference up to sign.

For one pair, write $L,p-L$ for the lengths. Orient the paths so that
the prescribed roots lie $a,b$ edges from their respective starts, where
$a\le L/2$ and $b\le(p-L)/2$. Cut the cycle into these two consecutive
arcs. They share both endpoints. Their roots, in order, have labels
$$
                  x,\quad x+d,\qquad d=(L-a+b)u\ne0,
$$
since $0<L-a+b<p$. More generally any orientations giving noncoincident
roots work. Every $x$ occurs under a unique rotation of this cut, with
first arc starting at $x-au$.

We need disjoint pairs of labels with prescribed nonzero differences.
The [seating-couples theorem of Preissmann and Mischler](https://doi.org/10.4169/193009709X470119)
solves this problem over prime fields. The singleton gets the unused
label. For $p=2$ place the edge and use its nonroot endpoint for the
singleton.

## Two forbidden rotations

Here is a self-contained proof with the extra flexibility. It uses the
cross-pair polynomial of [Kohen and Sadofschi, pp. 3–4](https://arxiv.org/pdf/1006.2571#page=3).
A paired-row determinant computes the needed coefficient directly.

For $i=1,\dots,m$ put $z_{2i-1}=x_i$, $z_{2i}=x_i+d_i$.
Divide the Vandermonde determinant
$$
       \det(z_r^s)_{1\le r\le 2m,\ 0\le s<2m}
        =\prod_{r<t}(z_t-z_r)
$$
by $\prod_i d_i$ to obtain $F$. This removes the within-pair factors.
Hence $F$ is nonzero at exactly the valid placements and has total
degree $4\binom m2=m(p-3)$.

We claim
$$
      [x_1^{p-3}\cdots x_m^{p-3}]F=\frac{(2m)!}{2^m}\ne0
      \quad\text{in }\mathbb F_p.
$$
In the determinant expansion collect the two orders of the columns
assigned to each pair of rows. For column exponents $r<s$ the local
factor, after division by $d_i$, is
$$
       \frac{x_i^r(x_i+d_i)^s-x_i^s(x_i+d_i)^r}{d_i}.
$$
Its degree is $r+s-1$, with leading coefficient $s-r$. The total
of these degrees over the pairs is exactly $m(p-3)$, so each factor
has to contribute its leading term. This forces $r+s=2m-1$. The
complementary pairs of columns are nested, hence the permutation
listing them in increasing order within each pair has even sign.
Each pair of nested blocks contributes two inversions in either block
order. There are $m!$ assignments of column pairs to row pairs and
each gives $1\cdot3\cdots(2m-1)$, proving the claim.

For each $i$ take any $p-2$ allowed rotations, expressed as a set
$A_i$ of first-root labels. Sum $F(x)$ over their product grid with
weight
$$
               \prod_i\ \prod_{y\in A_i\setminus\{x_i\}}(x_i-y)^{-1}.
$$
By one-variable Lagrange interpolation each coordinate sum kills
powers below $p-3$ and sends power $p-3$ to one. By the total-degree
bound every other monomial has at least one exponent below $p-3$.
The weighted sum is the nonzero coefficient just computed. Thus one
allowed choice works.

The uniform bound of two cannot be increased to three with steps and
orientations fixed. For the ordinary list take the pair of lengths
$L,p-L$ with step $L^{-1}$ for $L=1,\ldots,m$. These steps represent
all sign classes. Root both paths at their starts so $d_i=1$ for
every pair. Forbid $x_i=p-3,p-2,p-1$ in each. All $2m$ root labels
would have to lie among $0,\ldots,p-3$, only $2m-1$ points.

With at most one exceptional **pair** and endpoint roots elsewhere,
no search is needed in the absence of forbidden rotations. Use the
same inverse steps. Assign the exceptional roots $0,d$.
On the unit cycle remove these labels. Of the two remaining arcs one
has odd size. Leave its last vertex to the singleton and match all
others consecutively. Each such pair realizes a unit difference.

## Even order and one exception

**Theorem.** At every even $n$ a single path may be rooted anywhere,
with all other paths rooted at endpoints.

Write $n=2m$. Use the Hamilton paths
$$
            H_i=(i,i-1,i+1,i-2,i+2,\ldots,i-m)
            \pmod {2m},\qquad 0\le i<m .
$$
These are [Walecki's rotating zigzags, as recorded by Lucas, pp. 162–164](https://bobson.ludost.net/books/lucas/N0003944_PDF_1_-1DM.pdf#page=171)
with the extra common vertex deleted. The $m$ edges at alternate steps
have endpoint sum $2i-1$ and the $m-1$ others have sum $2i$, modulo
$2m$. These distinct sum classes and the total edge count prove the
partition. The original endpoints $i,i+m$ cover every label once.

Leave one Hamilton path whole. Split each other Hamilton path at one
interior vertex to realize one pair of lengths
$\ell,n-1-\ell$, for $\ell=1,\ldots,m-1$ in any bijection.
Each fragment can use its original endpoint as root. The whole path
normally chooses one of its two endpoints. This leaves one label for
the singleton. An interior root changes only two of the rows.

* For an exceptional $P_k$ with $k<n$, put its length-$k-1$ arc
  first on $H_0$. Its root image $x$ is internal to $H_0$. Leave
  the unique Hamilton path ending at $x$ whole, rooting it at its
  **other** endpoint. The remaining arcs use original endpoints.
* For exceptional $P_n$, leave $H_0$ whole. Its root image $x$ is
  an endpoint of another Hamilton path. Cut that path at label $0$,
  an interior vertex there. This determines its length pair. The
  arc ending at $x$ takes root $0$ instead of $x$. No other rooted
  endpoint uses $0$.

In either case distribute the remaining length pairs arbitrarily and
give the singleton the unused label.

## A fixed layout and its limit

Here is another approach, valid at arbitrary order for endpoint roots.
The alternating extreme labels are the type used by [Cahit, §3, Lemma 2](https://www.researchgate.net/publication/235946424_PACKING_GRACEFUL_PATHS_AND_STARS)
for graceful paths. We give the exact intervals and an independent
check via ordinary sums. Label the host $0,\ldots,n-1$.

* On $[0,2a]$ take the edges of sums $2a-1,2a$ for $P_{2a+1}$.
* On $[n-2a,n-1]$ take sums $2n-2a-1,2n-2a$ for $P_{2a}$.

The odd paths read $2a,0,2a-1,1,\ldots,a$, and the even paths read
$n-2a,n-1,n-2a+1,n-2,\ldots,n-a$. Each listed sum uses no other
vertices. Together they exhaust the possible sums $1,\ldots,2n-3$
exactly once. Ignore empty boundary sums. The two endpoints of each
nontrivial path are
$$
                 t,\quad 2t\bmod n,
$$
where $t=a$ on odd paths and $t=n-a$ on even paths. The first
endpoints run through $1,\ldots,n-1$ exactly once.

For one internal root at label $x$, denote the exceptional path's
first endpoint by $t_*$. If the forward orbit of $x$ under doubling
reaches $0$ or $t_*$, shift each preceding path's root to its second
endpoint. This frees $x$ without collisions. It always works for
powers of two, and also at odd primes with 2 a primitive root. It
need not work in this fixed layout for other orders. With multiple
exceptions, at every $n\ge7$ the center of $P_3$ is forced to $0$,
the center of $P_7$ to $1$, and a next-to-end root of $P_5$ has only
those same two options. The prime theorem at seven shows why a
failure here must be distinguished from a packing obstruction.

## Replay

Use [walecki.py](walecki.py) with Python 3.9 or later.

```sh
python3 -IB walecki.py
python3 -IB walecki.py roots 0 0 1 2 1 3 3
python3 -IB walecki.py 18 13 6
```

The first command checks all 234 nonzero displacement tuples for
$p=3,5,7$ by direct interpolation and constructs all 158 rooted lists
through those primes up to reversal, with two forbidden rotations
per pair. It verifies all 3,128 even and 1,756 odd-prime cases through
$n=32$ with one path and one position distinguished. Over all orders
$1,\ldots,32$ the fixed layout succeeds in 4,210 of 5,984 such tests.
Each construction checks every path, edge and root directly.

The second command accepts one zero-based position per path for any
odd prime order or any even order. For even orders it searches the
[row splits](even.md), proved sufficient through 20. General instances
use finite backtracking, which may be slow at large orders. The third accepts $n,k,r$, asking for root
position $r$ on $P_k$ with all others at position zero. At odd
composite order it tries the fixed layout in both orientations of
$P_k$ and reports if that method fails. Use the [odd-order
construction](path-offsets.md) for the unrestricted odd case.
