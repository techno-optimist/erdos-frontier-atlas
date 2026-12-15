# The nonspherical maximum at fixed distance ratio

Fix $m\ge2$, take $n$ sufficiently large in terms of $m$, and put
$h=n-1$. Consider Euclidean sets in $\mathbb R^n$ with the two
squared distances $2m-2,2m$ that lie on no sphere. Write $U(n,m)$
for the largest size. Use the packing notation of
[the fixed-ratio proof](packing.md).

**Proposed theorem.** There is a finite calculation depending only on
$m$ and $h\bmod m(m-1)$ which gives
$$
        U(n,m)=J(h,m)+c_m(h\bmod m(m-1)),
            \qquad P(h,m)\le U(n,m)\le P(h,m)+2m.
$$
For the first two ratios the answers are
$$
 \begin{aligned}
 U(n,2)&=\binom h2+3,\\
 U(n,3)&=J(h,3)+
 \begin{cases}
 2 & h\equiv 1,3\pmod 6,\\
 3 & h\equiv 0,2\pmod 6,\\
 4 & h\equiv 4,5\pmod 6.
 \end{cases}
 \end{aligned}
$$
For $m=2$ the maximizer is unique up to isometry. There is no
claim of a practical threshold in $n$.

The proof uses two dimensions outside a large incidence packing.
The remaining points are encoded by at most $2m$ vectors in a
plane and small sets of labels. Sphericity becomes one linear test.

## 1. The finite patterns and their realization

Use $1\le k\le2m$ extra points indexed by $i$. Choose a bit $e_i$,
put $\sigma_i=(-1)^{e_i}$, and choose a set $S_i$ of size $s_i$
from at most $2m^2$ marked labels. Define
$$
           b_i=m-\sigma_i s_i>0,\qquad g_i=m-s_i-2e_i\ge0.
$$
For each unordered pair of indices choose $q_{ij}\in\{0,1\}$.
Make a symmetric integer matrix $K$ by
$$
  K_{ii}=g_i,\qquad
  K_{ij}=q_{ij}-e_i-e_j-\sigma_i\sigma_j |S_i\cap S_j|\quad(i\ne j).
$$
Keep precisely the patterns for which
$$
 K\succeq0,\qquad
 \mathcal V=\operatorname{im}K+\mathbb R b\text{ has dimension at most }2,
 \qquad e\notin\mathcal V.                                      \tag{1}
$$
The forbidden graph $L$ on the marked labels is the union of the
complete graphs on the $S_i$.

Take a packing on $h$ labels in which no block covers an edge of
$L$. Suppose its incidence vectors affinely span the hyperplane
$\sum z_j=m$ in $\mathbb R^h$. Use this hyperplane times
$\mathbb R^2$ as the ambient space, with the packing at height
$(0,0)$. Append the points
$$
       (z_i,t_i),\qquad z_i=(b_i/h)\mathbf1+\sigma_i\mathbf1_{S_i},
 \qquad (t_i\cdot t_j)_{ij}=K+bb^\top/h.                       \tag{2}
$$
The heights exist by (1). Half the squared distance to a block
$B$ is $m-e_i-\sigma_i|B\cap S_i|$, with the intersection at most
one. Half the squared distance between two added points is
$m-q_{ij}$. Thus the distances have the required values.

Any sphere through the packing has center $((m/h)\mathbf1,y)$,
since the first components span the hyperplane affinely and
already lie on a sphere centered at $(m/h)\mathbf1$. For the new
points to lie on this sphere requires exactly
$$
                 y\cdot t_i=m b_i/h-e_i.                        \tag{3}
$$
Indeed the difference of squared distances to the center, comparing
the new point with a packing point, is
$s_i-s_i^2/h+g_i+b_i^2/h-2y\cdot t_i-(m-m^2/h)$.
The vectors $(y\cdot t_i)_i$ fill $\mathcal V$, the column space
of the height Gram matrix. This follows by intersecting the kernels
of the two positive semidefinite summands. Since $b\in\mathcal V$,
(3) has no solution by (1).

For a useful lower example take $S_1,S_2$ of size $m-1$ with one
common label, and $S_3$ of size $m-2$ disjoint from both. Use
$e=(0,0,1)$ and $K=ww^\top$ with $w=(1,-1,0)$. Thus
$q_{12}=0$, $q_{13}=q_{23}=1$, $b=(1,1,2m-2)$, and (1) holds.
In a maximum packing on $h$ labels there are two intersecting
blocks and a third disjoint from their union, by the quadratic
size and linear degree bounds. Choose the $S_i$ inside these
blocks, retaining their common label in the first two sets.
Remove the three blocks and add the three points. The remaining
packing still spans the hyperplane since its label degrees are
$h/(m-1)+O_m(1)$ and only $O_m(h)$ label pairs are missing, by
[the packing formula and rank argument](packing.md). This gives
$U(n,m)\ge P(h,m)$.

## 2. Why all large examples have this form

Suppose a nonspherical set has at least $P(h,m)$ points. Retain
the notation $v=n+1=h+2$, $D=m(m-1)$, $\epsilon=1/(8mD)$ of
[the packing proof](packing.md). In this paragraph write $H$ for
the number of high labels in its §3. Writing $r=v-H=O_m(1)$, that
section gives the upper bound $J(H,m)+\epsilon m v r+O_m(1)$.
For $r\ge3$ this is too small since
$$
        J(h,m)-J(H,m)\ge(r-2)v/D-O_m(1),\qquad r-2>r/8 .
$$
For $r=0$ the full set is a packing and hence spherical.
For $r=1$ it is spherical by the one-dimensional height argument
in [the threshold proof](stability.md). After the high subfamily
is obtained, that argument uses just its degree, rank and missing
pair properties. Therefore $H=h$.

Identify the high packing in the space of (2). Every additional
point admits the expression in (2) for its first coordinates, with
$|t_i|^2=g_i+b_i^2/h$. This is the same projection argument as in
§2 of [the threshold proof](stability.md), using the squared
length of the height in place of a scalar square. In particular,
before using integrality we have $s_i=O_m(1)$ from the norm bound.
It follows that $g_i\ge0$ for large $h$. All height-zero points
are ordinary incidence vectors and join the packing on $h$ labels.
Index just the other points by $i$, so $b_i>0$. Their distances
to the whole packing force all its blocks to meet each $S_i$ at
most once. Their mutual distances give the matrix $K$ as above.

For large $h$ this $K$ must be positive semidefinite, even without
knowing the number of extra points. Otherwise it has a negative
principal minor. On the other hand it has rank at most three,
as the difference of the height Gram matrix and $bb^\top/h$,
so any negative principal minor has order at most three. There
are only finitely many possible matrices and restricted vectors $b$
on at most three indices. Adding $bb^\top/h$ cannot repair any
such negative determinant when $h$ is sufficiently large.
Now the height Gram matrix has column space $\mathcal V$, hence
$\dim\mathcal V\le2$. Nonsphericity gives the last condition of
(1) by (3).

## 3. At most $2m$ points off the packing

Represent $K$ by vectors $w_i$ in a Euclidean space of dimension
$\operatorname{rank}K\le2$. Call points with $e_i=0$ type A,
and the others type B. There must be at least one B, since
otherwise $e=0$. The restrictions are
$$
\begin{array}{rl}
\text{A,A:}& 0\le w_i\cdot w_j+|S_i\cap S_j|\le1,\\
\text{A,B:}& |S_i\cap S_j|-1\le w_i\cdot w_j\le |S_i\cap S_j|,\\
\text{B,B:}& w_i\cdot w_j\le -1-|S_i\cap S_j|.
\end{array}                                                     \tag{4}
$$
A repeated A vector must be a unit vector, and its supports are
pairwise disjoint. Each A vector has squared norm $b_i=g_i\ge1$.

If $K$ has rank at most one, at most two B vectors can occur and
at most one A vector of each sign, allowing repetitions. Rank zero
is impossible since all vectors would be zero and (4) would permit
at most one point. Suppose a unit A vector occurs more than $m-1$
times. Every other support has at most $m-1$ elements, so it misses
some support in this repeated group. Therefore every A vector
has the same sign by (4), and every B vector is zero or of
opposite sign. There is at most one B. The repeated A rows and
the B row have independent pairs of values $(w_i,b_i)$ since
$b_i>0$. Thus $e$ lies in the span of the scalar $w$ column and
$b$, a contradiction.

If $K$ has rank two then $b\in\operatorname{im}K$. Fix a vector
$c$ in the plane with $w_i\cdot c=b_i$ for all $i$. There are at
most two B vectors, one on each side of the axis of $c$, since
their inner products are negative and all have positive projection
on that axis. A B vector on the axis precludes any other B.
Also $\|c\|>\sqrt m$ since a B vector has squared norm at most
$m-2$ and inner product at least $m$ with $c$.

There is at most one distinct A vector on each side of that axis.
Indeed $w_i\cdot c=\|w_i\|^2$ puts them on the circle of diameter
$[0,c]$, off the axis since their lengths are strictly between
zero and $\|c\|$. At angles $0<\theta_2<\theta_1<\pi/2$ to the
axis on the same side, the lengths are $\|c\|\cos\theta_i$,
so the inner product exceeds the smaller squared length.
This follows from
$\cos\theta_2\cos(\theta_1-\theta_2)>\cos\theta_1$.
It contradicts (4).

Again suppose a unit A vector occurs more than $m-1$ times.
Choose coordinates giving that vector $(1,0)$ and $c=(1,y)$
with $y>0$. By disjointness and (4), every B vector $(p,q)$
has $p\le0$, and then $yq=b_i-p>0$. There is just one B since
any two would have positive inner product. Every other A vector
has first coordinate 0 or 1, again by disjointness, (4) and
integrality. The circle equation forces it to be $(0,y)$ or
$(1,y)$. Either has inner product at least $b_i$ with the B vector,
larger than the size of its support. This contradicts (4). With
only one A vector repeated and one B, the column space of the
vectors already contains $e$, another contradiction.

In both cases there are at most $2(m-1)$ points of type A
and two of type B. This proves the stated bound and completes
the reduction to finite patterns.

## 4. Evaluating the packing loss

For a fixed forbidden graph $L$ write
$$
 d=\lfloor(h-1)/(m-1)\rfloor,\qquad a=h-1-d(m-1),
                   \qquad z=hd\bmod m\quad(0\le z<m).
$$
To attain $J(h,m)-t$ blocks the graph of uncovered pairs must
contain $L$ and have degrees
$$
      a+(m-1)D_j,\qquad D_j\ge0,\qquad \sum_jD_j=z+mt=:\ell .
$$
Here $D_j$ measures the deficiency from $d$ at the label $j$.
Test the nonnegative integers $t\le |E(L)|+1$ in ascending order.
This range suffices by deleting at most one block per forbidden
edge from a maximum packing.

* When $a=0$, test all simple graphs on the marked labels and
  $\ell$ further labels for these conditions. Every positive
  degree consumes at least one deficiency unit.
* When $a>0$, the test is exactly
  $$
        \sum_{j\ \mathrm{marked}}
        \max\big(0,\lceil(\deg_L j-a)/(m-1)\rceil\big)
                                          \le\ell.
  $$
  Necessity follows by degrees. For sufficiency choose these
  deficiencies and place any excess one each at new labels.
  Start with $L$, joining each marked label to as many distinct
  ordinary unmarked labels as needed to reach its degree. Use fresh
  ordinary labels of deficiency zero for every added edge, possible
  since $a\ge1$. On the unmarked labels the remaining degrees have
  even sum, bounded maximum, and all but a bounded number are
  positive. They are graphical by the Erdős–Gallai inequalities,
  as in §5 of [the fixed-ratio proof](packing.md).

Evenness here follows from the prescribed total degree
$h(h-1)-m(m-1)(J(h,m)-t)$. The chosen graph has bounded maximum
degree. Its complement therefore admits a clique decomposition for
large $h$ by the same theorem used in §5 of [the fixed-ratio proof](packing.md).
The resulting packing has full affine span by the degree and missing
pair bounds. This proves sufficiency of both tests. The first
successful $t$ is the loss $t_L$, depending only on the indicated
residue of $h$.

Consequently the answer is $J(h,m)+\max(k-t_L)$ over the patterns
in §1. This is finite for each fixed $m$. The corresponding maximum
packings have both distances by the same size argument as in the
fixed-ratio proof.

## 5. The two smallest ratios

We evaluate the finite calculation explicitly for $m=2,3$.

A B vector with $g_i=0$ is the zero vector. In this case it is the
only B by (4), and $K$ has rank one, since the positive entry $b_i$
forces $b$ outside $\operatorname{im}K$. Both signs of A must occur.
If they were all of one sign they would be a single type, possibly
repeated. Then the two columns $w,b$ would span $e$. At these values
of $m$, opposite A vectors of squared lengths $g_1,g_2$ must have
$g_1=g_2$ since $\sqrt{g_1g_2}$ is an integer and $1\le g_i\le3$.
Their supports overlap in at least $g_1$ labels by (4) and have size
$m-g_1$, forcing $g_1=1$.

For $m=2$ this is the only B type. The two signs of unit A have
one common singleton support and cannot repeat. The three-point
pattern is unique and requires no forbidden edges. The packing
on $h$ labels is the full set of pairs, so its isometry group acts
transitively on singleton supports. The height Gram matrix and
the projections are fixed up to permuting the two A points. This
proves both the value and uniqueness.

For $m=3$ we first exclude the remaining case in which all B vectors
have squared length one and empty supports. In rank one there are
at most two, opposite if there are two. Each A must have inner
product $0$ or $-1$ with each B, so if there are two there is
no A, and if there is one all A vectors are opposite units.
In either case $e$ lies in the span of $w,b$. In rank two orient
one B as $(1,0)$, so $c=(3,y)$ in the notation of §3. A second B
would be its opposite, impossible since both have positive inner
product with $c$. Orient so $y\ge0$. Each A vector has form $(p,q)$
with $p=0$ or $-1$ and
$$
       p^2+q^2=g,\qquad 3p+yq=g,\qquad g\in\{1,2,3\}.
$$
Thus $q>0$, and either $p=0$ and $y=\sqrt g$, or $p=-1$ and
$y=(g+3)/\sqrt{g-1}$ with $g=2$ or $3$. These five values of
$y$ are distinct. Hence there is only one A vector, allowing
repetitions. It is independent of the B vector, so the column
space contains $e$. This excludes the remaining case.

Therefore for $m=3$ the only possibility is two signs of unit A
and a single zero B, the latter with a singleton support. The
A supports are edges, disjoint on each side and meeting every
edge of the other side. These are also sufficient conditions.
Choose $K=ww^\top$ with the indicated signs and zero, and use
(4) to read off the permitted bits. The two signs give
$e\notin\operatorname{span}(w,b)$. The singleton B forces no edge
in $L$ and can always be chosen on a fresh label.

For $k=3$ one edge repeated achieves the least possible loss.
For $k=4$ the graph $L$ is a three-edge path, and for $k=5$ it is
a four-cycle. All three patterns exist, and no larger one occurs.
Here are the losses from §4.

| $h\bmod6$ | $a$ | $z$ | edge | path | four-cycle |
|---|---:|---:|---:|---:|---:|
| 0, 2 | 1 | 0 | 0 | 1 | 2 |
| 1, 3 | 0 | 0 | 1 | 2 | 3 |
| 4 | 1 | 1 | 0 | 1 | 1 |
| 5 | 0 | 1 | 1 | 1 | 1 |

For $a=1$ the required deficiency units on the marked labels are
$0,2,4$ respectively. For $a=0$ the uncovered graph has even
degrees and $z+3t$ edges. When $z=1$ use a four-cycle in every
case. For $z=0$ use a triangle, a six-cycle, or disjoint cycles
of lengths four and five respectively. These are minimal among
multiples of three. In particular a six-edge even graph containing
a four-cycle would leave a two-edge even graph after its removal.
The table yields the values stated at the start.
