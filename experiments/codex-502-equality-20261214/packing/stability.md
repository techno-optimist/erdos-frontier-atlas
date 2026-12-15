# The exact threshold for an incidence representation

Use the notation of [the fixed-ratio result](packing.md).
Fix $m\ge2$ and take $v=n+1$ sufficiently large in terms of $m$.
A packing representation means an isometry to the incidence vectors
of an $m$-uniform packing on at most $v$ labels, including the
requirement that every pair of labels occurs at most once.

**Proposed theorem.** Among sets in $\mathbb R^n$ with squared
distances $2m-2,2m$ admitting no packing representation, the
maximum cardinality is
$$
                       P(v-1,m)+1.
$$
Every such extremizer consists of a maximum packing on $v-1$ labels
together with one point outside its affine span. In particular
every set of size at least $P(v-1,m)+1$ is spherical.

For the lower example put $h=v-1$ and take a maximum packing on
$h$ labels in its affine hyperplane $\sum z_i=m$. The incidence
vectors have common squared radius $m-m^2/h$ around
$(m/h)\mathbf1$. Add a point above this center in one new
orthogonal dimension at squared height $m-2+m^2/h>0$. Its squared
distance to every block is $2m-2$. In a packing representation on
$v$ labels, at most $m\lfloor(v-1)/(m-1)\rfloor$ blocks can meet
a fixed one, by counting occurrences at its labels. This is too few
since $P(h,m)$ grows quadratically. Thus the example has no packing
representation, and both distances occur by §5 of the fixed-ratio
result.

## 1. At most one extra dimension

Start with a set $X$ of size at least $P(v-1,m)+1\ge J(v-1,m)$.
Apply §§1–3 of the fixed-ratio proof up to the last paragraph of
§3. Those steps require only $|X|\ge v^2/D-O_m(v)$, where
$D=m(m-1)$. They give $h$ high labels with $h\le v$, $v-h=O_m(1)$,
and
$$
        |X|\le J(h,m)+\epsilon m v(v-h)+O_m(1),
        \qquad \epsilon=1/(8mD).
$$
If $r=v-h\ge2$, then
$$
 J(v-1,m)-J(h,m)
 \ge (r-1)\lfloor(v-2)/(m-1)\rfloor/m-1
 \ge (r-1)v/D-O_m(1).
$$
This contradicts the size hypothesis since $r-1>r/8$.
For $h=v$ the original §4 gives a packing representation.
Assume $h=v-1$ henceforth.

There is a subfamily $Y$ isometric to the incidence vectors
of an $m$-uniform packing on $h$ labels with all label degrees
at least $\epsilon v-O_m(1)$ and only $O_m(v)$ missing label
pairs. It spans the hyperplane $\sum z_i=m$ in $\mathbb R^h$.
Identify the ambient space with this hyperplane times $\mathbb R$,
placing $Y$ at height zero.

## 2. Projecting the other points

Write another point as $(z,t)$ with $\sum z_i=m$. Let $S$ be
the set of coordinates of $z$ of absolute value at least $1/(3m)$.
As in §4, its size $s$ is bounded in terms of $m$. The sums of the
coordinates on blocks of $Y$ have just two possible values, one
apart. The sums on blocks disjoint from $S$ are constant since they
are all in $(-1/3,1/3)$. Those blocks have full column rank on the
other coordinates by the same Gram estimate. Indeed only $O_m(1)$
blocks are lost at each other label and $O_m(v)$ further pairs
can be lost overall. Hence all coordinates off $S$ have a common
value. At each label in $S$ there is a block meeting $S$ only in
that label. The coordinate must therefore differ from the common
value by one with prescribed sign.

More precisely, let $e=0$ for long distance to a block disjoint
from $S$ and $e=1$ for short distance. Put
$$
        \sigma=(-1)^e,\qquad b=m-\sigma s,\qquad g=m-s-2e.
$$
The larger of the two sums corresponds to short distance. Thus
$$
 z=(b/h)\mathbf1+\sigma\mathbf1_S,\qquad
                    t^2=g+b^2/h.                                \tag{1}
$$
The height follows since the squared distance in the hyperplane
to a disjoint block is $m+s-b^2/h$. Since $g$ is an integer and
$b$ is bounded, we have $g\ge0$ for large $h$. At height zero one
must have $g=b=0$, giving another ordinary incidence vector.
All the height-zero points therefore form a packing on $h$ labels.
All points at nonzero height have $b>0$.

## 3. Two nonzero heights

Given two distinct points at nonzero heights, add subscripts to
the notation in (1). Half their squared distance is
$$
     m-e_1-e_2-\sigma_1\sigma_2|S_1\cap S_2|-k,
              \qquad k=t_1 t_2-b_1b_2/h .
$$
In particular $k$ is a bounded integer. Equating the two expressions
for $t_1^2t_2^2$ gives
$$
 k^2-g_1g_2=
       (g_1 b_2^2+g_2 b_1^2-2k b_1b_2)/h .
$$
The numerator on the right is a bounded integer, so both sides
are zero for large $h$. Thus $k\ge0$, and the arithmetic and
geometric means of $g_i/b_i^2$ coincide. In particular the two
ratios are equal. If $e_i=0$ that ratio is $1/g_i\ge1/m$.
If $e_i=1$ it is at most $(m-2)/m^2<1/m$. This rules out mixed
types. Both $e_i=1$ would give half squared distance at most
$m-2$, also impossible.

It follows that both have $e_i=0$, the same $g_i=k\ge1$, and
$k+|S_1\cap S_2|\le1$. Consequently both supports have size
$m-1$ and are disjoint. If there are at least two off-plane points
this applies to every pair. Assign to each the block formed from
its support and the new label $v$. These blocks meet one another
in just the new label. For a height-zero block $B$, direct substitution
in (1) gives squared distance $2m-2|B\cap S_i|$ to point $i$, so
the intersection is at most one, with precisely the required
distance. This is a packing representation of the full set.

Thus the only remaining possibility for a set without a packing
representation is one additional point above a packing on $h$
labels. This proves the bound and the asserted form at equality.
The height-zero packing lies on a sphere centered at
$(m/h)\mathbf1$. Moving the center along the extra axis makes its
distance to the one off-plane point equal the common distance to
the packing, since the difference of squared distances is affine
in this displacement with nonzero slope. This proves sphericity.
