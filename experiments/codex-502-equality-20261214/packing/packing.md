# Fixed distance ratio in sufficiently high dimension

**Proposed theorem.** Fix an integer $m\ge2$. For every sufficiently
large $n$ depending on $m$, the largest size of a Euclidean
two-distance set in $\mathbb R^n$ with squared distances $2(m-1),2m$
is precisely the maximum number $P(v,m)$ of $m$-subsets of $v=n+1$
labels such that each pair of labels occurs at most once.
Every maximizer is isometric to a family of incidence vectors of
such a maximum packing. In particular all maximizers are spherical.

More strongly, put $J(v,m)=\lfloor v\lfloor(v-1)/(m-1)\rfloor/m\rfloor$.
Some $c_m>0$ suffices so that **every** set of size at least
$J(v,m)-c_m v$ is isometric to such incidence vectors, with the same
pair restriction. For example, one can use $c_m=1/(4m(m-1))$.

This gives the sharp leading term $n^2/(m(m-1))$ and the exact integer
answer in §5. For $m=2$ the stronger small-threshold result of
[Bu et al.](https://arxiv.org/abs/2610.40367) is available.
The dimension threshold here depends on the ratio. The result does
not settle the unrestricted maximum of [Erdős #502](https://www.erdosproblems.com/502).

The clusters used below are closely related to the quasi-cliques of
Hoffman graph theory. See [Koolen, Yang and Yang, Sections 4–5](https://arxiv.org/pdf/1612.07085#page=16),
especially their Theorem 4.2 on intersections and internal missing
edges with a global lower bound on the adjacency spectrum.
Here the Euclidean input only guarantees positivity on the
sum-zero subspace. We supply a local reduction and the complete
cluster argument, then use the small rank to recover the packing
and even the points omitted during the reduction.

## 1. From conditional positivity to local positivity

Let $A$ be the adjacency matrix of the graph of short pairs,
and put $G=mI+A$. Its entries give half squared distances
$m-G_{ij}$. Thus $G$ is positive semidefinite on the vectors
of coordinate sum zero, and its rank is at most $n+2=v+1$,
by expanding distances in coordinates. We work with a set of size
at least $J(v,m)-c_m v=v^2/[m(m-1)]+O_m(v)$ in the sense of a
lower bound. Constants in all estimates below may depend on $m$.

**Claim.** For every fixed $s$, after omitting a bounded number of
vertices every principal submatrix of $G$ of order at most $s$ is
positive semidefinite. The omitted number may depend on $m,s$.

First there are independent sets of any fixed size when $v$ is large.
Here is the proof. For a clique $C$ of size $t$ the points form a
regular simplex with squared radius $(m-1)(1-1/t)$. For an outside
vertex joined to $p$ of its members, the squared distance to the
centroid of $C$ is
$$
           2m-2p/t-(m-1)(1-1/t),
$$
and the squared length of its projection relative to that centroid
onto the direction space of $C$ is $p(1-p/t)/(m-1)$.
Indeed its inner products with the centered vertices are the adjacency
indicators minus $p/t$, and the centered Gram matrix on the zero-sum
space is $(m-1)I$. Thus either $p$ or $t-p$ is bounded by a constant
$K=K(m)$, for instance $4m^2$.

For a maximum clique $C$ of sufficiently large size $t$, only $O_m(t)$
outside vertices have $t-p\le K$. Each misses some vertex $i\in C$.
Any two missing $i$ and satisfying $t-p\le K$ have projected inner
product at least $(1-K^2/t)/(m-1)$, since the sets of their missed
vertices intersect. Their full inner product relative to the centroid
is at most $O_m(1/t)$ by the distance formula. The perpendicular
components therefore have bounded norms and mutual inner products
at most $-1/(2(m-1))$ for $t$ large. Squaring the norm of their
sum bounds their number for each $i$.

To see that forbidding an independent set of size $b$ permits only
$O_{m,b}(v)$ vertices, induct on $b$ starting at $b=1$. If $t$ is
bounded this follows from Ramsey's theorem. Otherwise take $t>Kb$
as large as needed above. Delete $C$ and the $O_m(t)$ almost complete
neighbors. What remains has no independent set of size $b-1$, since
one could adjoin a member of $C$ missing all of its vertices.
Also $t\le v$. This proves the required induction.

Now choose a large fixed independent set $I$ of size $t$, a simplex
of squared radius $m(1-1/t)$. The same projection calculation with
frame constant $m$ instead of $m-1$ again gives the dichotomy
$p\le K$ or $t-p\le K$. In the second case the squared distance to
its centroid is at most $m-2+O_m(1/t)$. Since the minimum squared
distance is $2(m-1)$, the full inner products there are at most
$-1/2$ for large $t$. Thus only boundedly many vertices are in this
second case. Omit them and $I$.

For any coefficients $a$ on at most $s$ remaining vertices, put
$S=\sum a_i$. Extend by $-S/t$ on each member of $I$. Conditional
positivity and the bound $p\le K$ give
$$
               a^\top G a\ge -O_{m,s}(1/t)\|a\|^2,
$$
where the left side uses the original coefficients. There are only
finitely many possible principal matrices of order at most $s$.
Choose $t$ large enough that every negative eigenvalue of every
such matrix would violate this bound. This proves the claim.

## 2. Large cliques give coordinates

Choose a sufficiently large fixed integer $L=L(m)$ and apply the claim
with $s=(m+3)L+10m^2$. Work on the remaining vertices. Whenever
at most $s$ vertices are used at one time, take vectors with Gram
matrix the restriction of $G$. All calculations with these vectors
depend only on the indicated Gram entries. Denote vertex vectors by
$x_i$ in this section, so $\|x_i\|^2=m$.

For every clique $C$ of size $L$ put $u_C=L^{-1}\sum_{i\in C}x_i$.
Its squared norm is $1+(m-1)/L$. By the dichotomy in §1,
$\langle u_C,x_i\rangle$ lies within $O_m(1/L)$ of either 0 or 1,
including for members of $C$. Define a *cluster* to be the set of
vertices with this inner product above $1/2$, identifying equal sets.
Every $L$-clique belongs to its defining cluster.

For two such cliques either their clusters coincide or
$\langle u_C,u_D\rangle=O_m(1/L)$. In fact, putting
$b_i=\langle u_C,x_i\rangle$ on $D$, we have
$$
          \sum_{i\in D}(b_i-\bar b)^2\le(m-1)\|u_C\|^2
$$
by the centered simplex Gram matrix. The two possible ranges of
$b_i$ are separated by at least $1/2$, so only $O_m(1)$ terms can be
in the minority range, by the pairwise formula for variance.
If the majority is near 1 then $\bar b=\langle u_C,u_D\rangle
=1+O_m(1/L)$, giving $\|u_C-u_D\|=O_m(L^{-1/2})$.
Testing on each vertex separately with $C,D$ shows that their
clusters coincide. In particular any $L$-clique inside a cluster
defines that same cluster.

Each vertex lies in at most $m$ clusters. Indeed if $m+1$ distinct
ones contain $i$, then the squared norm of $x_i$ minus their sum
of defining means is $m-(m+1)+O_m(1/L)<0$.
For a vertex in exactly $m$ clusters, called *saturated*, the
analogous squared norm is $O_m(1/L)$. Taking inner product with
any vertex $x_j$ now shows, by integrality,
$$
          G_{ij}=\#\{\text{clusters containing both } i,j\}
                      \quad\text{if } i\text{ is saturated}.       \tag{1}
$$
All choices of $L$ here are justified by uniform bounds depending
only on $m$, and each calculation uses at most $s$ vertices.


Write $H$ for the incidence matrix of all retained vertices versus
clusters. The off-diagonal support graph of $B=G-HH^\top$ has bounded
degree. We verify all three possible discrepancies.

* The neighbors of a given vertex sharing no cluster with it contain
  no $L$-clique, by the definition. They contain no independent set
  of size greater than $m^2$, since projecting the vertex vector onto
  $m^2+1$ orthogonal neighbors of squared norm $m$ already exceeds
  its squared norm. Thus Ramsey's theorem bounds their number.
* Inside a cluster, independent sets have bounded size. Project its
  defining mean onto orthogonal vertex vectors, using that their inner
  products with the mean exceed $1/2$. Already $8m+1$ such vertices
  are impossible. For a vertex in the cluster its nonneighbors inside
  cannot contain an $L$-clique, as that clique would define this same
  cluster. Ramsey's theorem gives the bound.
* The intersection of two distinct clusters contains no $L$-clique,
  for the same reason. Again the size is bounded. Each vertex is in
  at most $m$ clusters.

The diagonal entries of $B$ at unsaturated vertices are positive.
An independent set of such vertices in the discrepancy graph has
positive definite principal matrix in $G$, since it is a positive
diagonal plus an incidence Gram matrix. Greedy coloring and the
rank bound on $G$ show there are just $O_m(v)$ unsaturated vertices.
Together with (1), this proves that deleting $O_m(v)$ points gives
an $m$-uniform packing, for now with an unspecified number of labels.

## 3. Dense packings and the rank budget

Use just the saturated rows and write $H_0$ for their incidence
matrix with empty columns deleted. Its rank $r$ is at most $v$
since its rows realize the original distances in an affine space
of dimension at most $n$, and span a linear space of at most one
more dimension. Each row contains $m$ ones and any two rows intersect
in at most one position, by (1). Consequently any two columns meet
in at most one row. There are at most $mr$ columns, as every column
meets some row of a row basis.

Write $D=m(m-1)$ and fix $\epsilon=1/(8mD)$. Separate columns of
degree $d_i$ into $h$ high columns with $d_i\ge\epsilon v$ and $l$
low ones. We first prove
$$
                    r\ge h+l/m-O_m(1).                            \tag{2}
$$
Normalize the columns to unit length and call their Gram matrix
$T$. Its norm is at most $m$, by Cauchy–Schwarz within each row,
and its diagonal is one. For the orthogonal projection $P$ onto
its image, we have $P\succeq T/m$, so each low diagonal contributes
at least $1/m$ to the trace. At the high columns,
$$
 \sum_{i\ \mathrm{high}}(1-P_{ii})
 \le\sum_{i\ \mathrm{high}}\|e_i-Te_i\|^2
 \le\sum_j\frac{(m-1)d_j}{d_j\,\epsilon v}=O_m(1).
$$
Indeed each column $j$ has $(m-1)d_j$ other columns meeting it.
This proves (2).

The rows meeting low columns number at most $\epsilon v l$,
and all other rows number at most $h(h-1)/D$ by pair counting.
Since only $O_m(v)$ vertices have been omitted or are unsaturated,
$$
 \frac{v^2}{D}-O_m(v)\le
 \frac{h(h-1)}D+\epsilon v l
 \le \frac{(v+C_m)(v+C_m-l/m)}D+\epsilon v l
$$
by (2) with a suitable constant $C_m$. It follows that $l=O_m(1)$
and $h=v+O_m(1)$.

Let $Y$ be the saturated rows using high labels only. These have
size at least $v^2/D-O_m(v)$ as a family. Each high column loses
at most $l$ rows on restriction to $Y$, and all but $O_m(v)$
pairs of high labels still occur. Hence the Gram matrix of these
columns on $Y$ is
$$
           \operatorname{diag}(d_i'-1)+J-E ,
$$
where $J$ is all ones, $d_i'\ge\epsilon v-O_m(1)$ and the zero-one
matrix $E$ of missing pairs has zero diagonal and Frobenius norm
$O_m(\sqrt v)$. The Gram matrix is positive definite for large $v$.
In particular the high columns have full rank already on $Y$,
and $h\le v$. The low columns of $H_0$ vanish on $Y$, so their
rank is at most $v-h$. The row basis argument gives
$$
                         l\le m(v-h).                             \tag{3}
$$

The unsaturated vertices now number just $O_m(1)$. Indeed let $U$
be any independent set of such vertices in the discrepancy graph.
On $Y\cup U$, the matrix $G$ is $HH^\top$ plus a diagonal supported
on $U$ and strictly positive there. Its rank is at least $h+|U|$,
as seen by adjoining the weighted coordinate columns on $U$ to
$H$, whose high columns are independent on $Y$. Thus $|U|\le v+1-h$.
Use bounded degree once more.

If $h<v$, the number of original vertices is at most
$$
 J(h,m)+\epsilon m v(v-h)+O_m(1)
 \le J(v,m)-
       (v-h)\big(\lfloor(v-1)/(m-1)\rfloor/m-\epsilon m v\big)
       +O_m(1).
$$
Here $J(h,m)$ bounds $|Y|$ by counting occurrences at each label,
and (3) bounds the other saturated rows. This contradicts the assumed
lower bound with $c_m=1/(4D)$ for large $v$. Thus $h=v$.

## 4. Recovering every omitted point

The incidence vectors of $Y$ affinely span the hyperplane
$\sum_{i=1}^v z_i=m$ because they have linear rank $v$. Their
distances are those of the corresponding original points.
Identify the original space with this hyperplane by an isometry
carrying these points to their incidence vectors. This is possible
by equality of the Gram matrices of differences from a base point.

Consider any further point $z$. Its norm is bounded by
$\sqrt m+\sqrt{2m}$ by the triangle inequality. For each block $B$
of $Y$ its coordinate sum on $B$ lies in
$$
 \left\{\frac{\|z\|^2-m}{2},\ \frac{\|z\|^2-m}{2}+1\right\}.
$$
Call a coordinate large if $|z_i|\ge1/(3m)$. There are $O_m(1)$
large coordinates. The blocks avoiding them have the same sum,
since all such sums lie in $(-1/3,1/3)$. Their incidence vectors
on the remaining labels have full column rank, by exactly the
Gram argument in §3. Each remaining label loses only $O_m(1)$
occurrences and the number of missing pairs stays $O_m(v)$.
It follows that all remaining coordinates have a common value $t$,
since the constant vector with that value solves the same equations
for the block sums.

For each large coordinate there is a block containing it and no
other large coordinate, by the degree bound and pair restriction.
Thus its value is $t+1$ or $t-1$, with a common choice of sign
since the all-small blocks already use one of the two sums.
Write $z=t\mathbf1+\sigma\mathbf1_S$, where $\sigma=\pm1$ and
$s=|S|=O_m(1)$. We have $vt=m-\sigma s$. The squared distance to
a block disjoint from $S$ is
$$
                   m+s-\frac{(m-\sigma s)^2}v.
$$
Since this is an integer and the subtracted term is less than one
for large $v$, we get $\sigma s=m$. So $z$ too is the incidence
vector of an $m$-subset. The distances force any two of the resulting
blocks to meet in at most one label. This completes the structural
proof, including the bounded set omitted in §1.


## 5. Exact value and isometry classes

Write
$$
 b=\lfloor(v-1)/(m-1)\rfloor,\qquad
 a=v-1-b(m-1),\qquad z=vb\bmod m\quad(0\le z<m).
$$
For fixed $m$ and sufficiently large $v$ the known packing formula is
$$
            P(v,m)=J(v,m)-\mathbf1_{\{a=0,\ z>0\}} .
$$
See [Caro and Yuster, Theorem 1.1](https://math.haifa.ac.il/raphy/papers/pack.pdf#page=2).
Here is a derivation using the later decomposition theorem of
[Barber, Kühn, Lo and Osthus, Theorem 1.2](https://arxiv.org/pdf/1410.5750#page=2).

Every label lies in at most $b$ blocks. Thus $J(v,m)$ is an upper
bound. To achieve it we must leave uncovered a simple graph on the
labels with degrees $a+(m-1)t_i$, for nonnegative integers $t_i$
summing to $z$. This follows on taking $t_i$ to be the deficiency
from $b$ in the number of occurrences at $i$. When $a=0$ and $z>0$,
the support has size at most $z<m$ but a positive degree is at least
$m-1$, which is impossible.

In this exceptional case instead take $t_i=1$ on $m+z$ labels, zero
elsewhere. Use an $(m-1)$-regular graph on these $m+z$ labels,
possible as $(m-1)(m+z)$ is even and $m-1<m+z$. One may use the
cyclic construction with opposite pairs added for odd degree.
In all other cases take $t_i=1$ on $z$ labels and zero elsewhere.
The degree sequence is graphical for large $v$. It is either all zero,
or has every entry at least one and maximum at most $2m-3$.
The sum is even because it equals $v(v-1)$ minus a multiple of
$m(m-1)$, in both constructions. For the latter sequence the
Erdős–Gallai inequalities hold immediately for prefixes of size at
least the maximum degree plus one. For the bounded shorter prefixes
the left side is bounded and the right side grows with $v$.

Remove this graph from the complete graph. All degrees are multiples
of $m-1$, the edge count is divisible by $\binom m2$ and the minimum
degree is $v-O_m(1)$. The cited decomposition theorem gives a
$K_m$-decomposition when $v$ is large, realizing the required
packing. Its incidence vectors in the affine hyperplane of sum $m$
give the two desired distances. Both occur since disjoint blocks
alone would give at most $v/m$ blocks, and a pairwise intersecting
family has at most $1+m(b-1)$ by counting around one block.
Thus the maximum Euclidean size reaches the range of §§1–4 and
cannot exceed $P(v,m)$.

Finally, throughout the stability range each label occurs in at
least $b-(m c_m v+m)$ blocks, by the sum of the deficiencies.
This exceeds $m^2$ for large $v$. Every pairwise intersecting family
of more than $m^2$ blocks has a common label. Otherwise, fix a member
$B$ and for each $i\in B$ choose a member missing $i$. At most $m$
members contain $i$, as they must meet that chosen member at distinct
labels. Summing over $i$ proves the assertion. Consequently the
maximal short cliques of size above $m^2$ are exactly the stars of
the labels. The incidence relation can be recovered from the distances.
Isometry classes therefore correspond exactly to packing isomorphism
classes, with no general assertion that the packing is unique.
