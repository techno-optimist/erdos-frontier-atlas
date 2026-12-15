# Sharp leading term and stability from a sampled center

Let $v=n+1$, $m\ge2$ integral, $D=m(m-1)$ and
$J(v,m)=\lfloor v\lfloor(v-1)/(m-1)\rfloor/m\rfloor$.
Write $M$ for the number of points of a two-distance set in
$\mathbb R^n$ with squared distances $2(m-1),2m$.

**Proposed bounds.** With absolute implied constants,
$$
              M\le \frac{v(v-1)}{D}+O(vm^{5.43}).                 \tag{1}
$$
For $v\ge C m^{7.43}$ and a sufficiently large absolute $C$,
$M\le J(v,m)$. In that range every set of size
$M\ge J(v,m)-v/(4D)$ is isometric to the incidence vectors of an
$m$-uniform pair packing on $v$ labels.

Consequently the maximum is asymptotic to $v^2/D$ for
$m=o(n^{100/743})$, uniformly along such sequences. The lower
bound is the same elementary construction as in §5 of
[the polynomial argument](power.md). In fact the same asymptotic
holds throughout $v\ge C m^{7.43}$ by the Johnson bound above.

This combines [the sampled center](sample.md) and
[the fixed-ratio packing proof](packing.md). All asymptotic errors
involving $m$ below are uniform in the other parameters. It
suffices to work for sufficiently large $m$, by the fixed-ratio
theorem for each bounded $m$, increasing the absolute constants.
We may suppose $M>v m^{5.43}$ and $v\ge m^{5.43}$. Indeed (1)
is immediate otherwise by the absolute bound $M=O(v^2)$, and
the near-maximum hypothesis with $v\ge C m^{7.43}$ implies these
two inequalities for large enough $C$.

## 1. One center for almost all points

Keep $A,G=mI+A$ from the sampled-center proof. Let $W$ be the
subset retained on the fourth pass of its §§4–5. Thus $w=|W|\gg M$,
and its induced short graph has maximum degree $O(mv)$ by (4)
there, since $m^{6.43}\le mv$ and the density entering that pass
is $O(m^{-2.29})$.

Center at the centroid of $W$, writing $x_i$ for the centered vectors
on the entire set. Put
$$
       b_i=\frac1w\sum_{j\in W}G_{ij},\qquad
       q=\frac1w\sum_{i\in W}b_i,\qquad
       \langle x_i,x_j\rangle=G_{ij}-b_i-b_j+q .
$$
For $i\in W$ we have $b_i=O(mv/M)=O(m^{-4.43})$.
The Gram matrix on $W$ is the compression of $G_W$ off constants
and has norm $O(mv)$ by the row sums. For any outside point $i$,
the sum of its squared inner products with these vectors is therefore
$O(mv)\|x_i\|^2=O(m^2 v)$. It follows that
$$
 w b_i(1-b_i)=\sum_{j\in W}(G_{ij}-b_i)^2
       \ll m^2v+w(mv/M)^2.
$$
Thus $b_i$ is within $O(m^{-3.43})$ of 0 or 1.
The points near 1 have pairwise inner products at most $-1/2$
and squared norms $O(m)$, so there are only $O(m)$ by squaring
their sum. Omit them for now. Uniformly on all retained vertices,
$$
                   \langle x_i,x_j\rangle=G_{ij}+O(m^{-3.43}).
                                                                    \tag{2}
$$

## 2. Clusters and the saturated vertices

Let $\delta_0>0$ be the exponent in the spectral input of
§1 of [sample.md](sample.md) and choose
$0<\delta<\min(1,\delta_0)$. Use all cores in the retained set,
meaning subsets $C$ with $h=|C|\ge m^{4+\delta}$ and maximum
missing degree at most $hm^{-2-\delta}$. The strict decrease in
exponent absorbs the constants in the spectral input. For each $C$,
its associated cluster consists of
the vertices $i$ with $h^{-1}\sum_{j\in C}G_{ij}>1/2$.
By §2 of that proof, within this cluster every vertex has $O(m^2)$
nonneighbors, and in particular the maximum missing degree in
$C$ is $O(m^2)$. We improve the other side of the dichotomy.

A vertex outside this cluster has at most $O(m^2)$ neighbors in $C$.
Indeed center temporarily at the core's own centroid.
The inner products of distinct centered core vectors are at most
$O(m^2/h)$ by the missing-degree bound and the centering identity.
An outside vertex has inner product at least $1/3$ with each of
its $r$ neighbors in $C$, by that identity and the definition
of the cluster. All squared norms are $O(m)$. Thus
$r^2\ll m(mr+r^2m^2/h)$ by Cauchy–Schwarz on the sum of the
$r$ neighbors, giving the assertion.

Return to the fixed center of §1. For $u_C$ the mean of the vectors
in $C$ and $H_{iC}$ the indicator of cluster membership, we now have
$$
 \langle x_i,u_C\rangle=H_{iC}+O(m^2/h+m^{-3.43}),
 \qquad \|u_C\|^2=1+O(m^2/h+m^{-3.43}).                         \tag{3}
$$
For two cores $C,C'$ the fraction $\theta$ of $C'$ in the cluster
of $C$ satisfies $\min(\theta,1-\theta)\ll m^2/|C'|$.
Indeed the Gram matrix of $C'$ centered at its own centroid
has norm $O(m^2)$, so the sum of squared deviations of
$\langle x_i,u_C\rangle$ from its mean on $C'$ is $O(m^2)$.
The two groups of values are separated by at least $1/2$ by (3).
If $\theta>1/2$, then $\langle u_C,u_{C'}\rangle=1+o(m^{-2})$,
so $\|u_C-u_{C'}\|=o(1/m)$ and their memberships coincide by (3).
Use one representative per distinct cluster. For different clusters
we have
$$
                   |\langle u_C,u_{C'}\rangle|=o(m^{-2}).
$$

For any $k\le m+1$ clusters containing $i$,
$$
              \left\|x_i-\sum_{C}u_C\right\|^2=m-k+o(1).
$$
Thus each vertex belongs to at most $m$ clusters. Use $H$ for the
matrix of memberships, set $\rho_i=m-\sum_C H_{iC}$, and put
$y_i=x_i-\sum_C H_{iC}u_C$. A vertex with $\rho_i=0$ is called
saturated. We have $\|y_i\|^2=\rho_i+o(1)$, and uniformly
$$
           \langle y_i,y_j\rangle=G_{ij}-(HH^\top)_{ij}+o(1).
$$
For two saturated vertices the left side tends to zero, forcing
exact equality of the two integral entries. The saturated incidence
rows therefore form a pair packing, with precisely the original
distances. We do not yet need equality between saturated and
unsaturated vertices.

## 3. An estimate for the unsaturated rows

Restrict $G-HH^\top$ to the unsaturated indices, and call this
principal submatrix $B$. If $r_+$ denotes its positive inertia,
then
$$
     \#\{\text{unsaturated vertices}\}\ll m^{5.43}r_+,\qquad
                     r_+\le\operatorname{rank}G\le v+1.         \tag{4}
$$
We prove $\sum_j B_{ij}^2\ll m^{5.43}\rho_i$ on these rows and
then apply the squared-trace inequality as in §3 of
[power.md](power.md).

Distinct clusters meet in $O(m)$ vertices. Indeed, subtract both
representative means from the vectors of the common members.
The resulting squared norms are $O(m)$ and pairwise inner products
are at most $-1+o(1)$ by (2)–(3), giving the bound.
Thus for a fixed $i$ at most $O(m^3)$ vertices can share two or
more clusters with it. Also only $O(m^3)$ vertices sharing any
cluster with $i$ are nonneighbors of $i$. These discrepancies
contribute $O(m^5)$ in total since each entry is at most $m$
in absolute value. The diagonal is harmless as well.

Consider the set $S$ of neighbors of $i$ sharing no cluster with it.
We have $\langle y_i,x_j\rangle=1+o(1)$ there by (2)–(3).
For any subset $T\subseteq S$ of size $t>0$, Cauchy–Schwarz gives
$\|\sum_{j\in T}x_j\|^2\ge t^2/(8\rho_i)$. By (2) its induced
short graph has average degree at least $t/(16\rho_i)-m$.

If $S$ is nonempty there is such a $T$ of size at least $|S|/2$ on which $G_T\succeq0$.
Take an empirical sample of $100m^2$ independent uniform draws from
$W$. With positive probability the corresponding $q'$ is at most
$1/(4m)$, the sampled average $b_i'$ is zero and at least half the
vertices of $S$ have $b_j'=0$. Indeed $\mathbb E q'\le q+1/(100m)$,
and each individual nonzero-average probability is at most
$100m^2 b_j=o(1)$ by nonnegative integrality. Use Markov's inequality
and a union bound. Keep the $j$ with zero average, and project
off the newly centered vector of $i$ as in §4 of the sampled-center
proof to obtain $G_T\succeq0$.

If $|S|\ge C_1\rho_i m^{5.43}$ for a sufficiently large constant
$C_1$, then the degree is $\gg\max(t/m,m^{5.43})$.
The spectral input gives a core in $T$. Its cluster contains $i$
since $i$ is joined to all its members, impossible by definition of
$S$. This proves the row bound. Since $G$ minus the subtracted Gram
matrix has positive inertia on these rows at most $\operatorname{rank}G$,
we now have
$$
       (\operatorname{tr}B)^2\le r_+\operatorname{tr}(B^2)
                    \ll r_+ m^{5.43}\operatorname{tr}B.
$$
This proves (4).

## 4. Removing labels of low degree

The matrix $H_0$ of saturated rows, after omitting empty columns,
has rank at most $v$. Indeed the rows realize distances from an
affine space of dimension at most $v-1$. Let
$$
                T=\max\{m^{5.43},\ v/(8D)\}.
$$
While any remaining label occurs in a positive number less than $T$
of the remaining rows, select it and remove every row containing it.
Discard all empty labels. Denote the final set of rows by $Y$, its
number of labels by $h$, and its linear rank by $r$. Put $z=v-r$.

There were at most $z$ removal steps. In each step one removed
row has a one at the selected label and zeros at previously
selected labels. These rows give a triangular minor, and all rows
of $Y$ vanish on these selected labels. Thus the number of removed
rows is at most $Tz$.

For the remaining labels normalize the columns to unit length and
let $R$ be their Gram matrix. Each pair of columns meets at most
once, and column $j$ of degree $d_j$ meets exactly $(m-1)d_j$
other columns. Hence
$$
          h-r\le\|I-R\|_F^2
                 \le\sum_j\frac{(m-1)d_j}{T d_j}
                 \le mh/T.
$$
Consequently $h\le2v$ and $h-r=O(mv/T)=O(m^3)$.
Since $|Y|\le h(h-1)/D$, the original size is at most
$$
     \frac{(v+O(m^3))^2}{D}+Tv+O(vm^{5.43}).
$$
For $v\le 8D m^{5.43}$ this proves (1).

For $v>8D m^{5.43}$ we improve (4) to
$$
                           r_+\le v+1-r .                     \tag{5}
$$
In fact every remaining label has a star of at least $T\ge m^{5.43}$
saturated rows in $Y$. This star is a clique by saturation, so
qualifies as a core.
Its cluster is the original cluster of the label. Indeed the whole
star lies in the original cluster, so the majority test in §2
identifies them.

Use these stars as the representative cores for the remaining
labels. On such cores the errors in (3) are now $O(m^{-3.43})$.
The same variance proof gives cross inner products
$O(m^{-3.43})$ for different such means, since the smaller
fraction is $O(m^2/T)$. For each $i\in Y$ the updated residual
therefore has $\|y_i\|^2=O(m^{-1.43})=o(1/m)$.
Its inner product with any retained $x_j$ is $o(1)$ and differs
from $G_{ij}-(HH^\top)_{ij}$ by $o(1)$. Integrality gives exact
agreement on this entire row, including the unsaturated columns.

Thus $Y$ is in the kernel of $G-HH^\top$ in the sense of coordinate
vectors. The positive eigenspace of $B$, extended by zero, together
with an $r$-dimensional subspace supported on $Y$ on which $HH^\top$
is positive definite, is a positive subspace for $G$. This proves
(5).

We conclude, including the initial $O(m)$ omissions,
$$
 \begin{aligned}
 M&\le |Y|+Tz+O(m^{5.43}(1+z))\\
  &\le\frac{(v-z)^2}{D}+\frac{vz}{8D}
                     +O(mv)+O(m^{5.43}(1+z)).                  \tag{6}
 \end{aligned}
$$
Since $0\le z\le v$, this proves (1) also in the remaining range.

## 5. Near the Johnson bound

Assume $v\ge C m^{7.43}$ for a sufficiently large constant and
$M\ge J(v,m)-v/(4D)$. Thus $M\ge v^2/D-O(v)$. By taking $C$
large enough, the term $O(m^{5.43}z)$ in (6) is at most $vz/(4D)$.
We obtain $z=O(m^3)$, hence $h=v+O(m^3)$. The first line of
(6) shows that $Y$ has at least $v^2/D-O(mv)$ rows, since
$Tz=O(mv)$ and $m^{5.43}(1+z)=O(mv)$.

Thus $O(m^3v)$ pairs of the $h$ labels are missing from $Y$.
Their adjacency matrix has norm $O(m^{3/2}\sqrt v)=o(T)$
by the Frobenius bound. The unnormalized column Gram matrix is
the diagonal of degrees minus the identity, plus the all-ones
matrix, minus this adjacency matrix. It is positive definite as
each degree is at least $T$. Consequently $h=r=v-z$.

If $z\ge1$, the Johnson bound $|Y|\le J(h,m)$ in (6) gives
$$
 M\le J(v,m)-z\left(
 \frac{\lfloor(v-1)/(m-1)\rfloor}{m}
               -\frac{v}{8D}-O(m^{5.43})\right)
$$
where the bounded rounding error in comparing the floors is
absorbed into the last term. The parenthesis exceeds $v/(4D)$,
a contradiction. Hence $h=v$.

Apply the recovery argument in §4 of [packing.md](packing.md)
to every omitted point. The large-coordinate set has $O(m^3)$
members, and each remaining label loses $O(m^3)$ rows when
removing blocks touching that set. For clarity, full column rank
on the small coordinates still holds here. Start with the
principal submatrix of the column Gram matrix on those coordinates,
whose least eigenvalue is at least $T-o(T)$. The deleted rows
contribute a Gram matrix with maximum row sum $O(m^4)$ by the
pair condition, so its norm is $o(T)$. Each large coordinate
has a block seeing no other large coordinate. Finally the
integrality test in that proof applies since
$(m-\sigma s)^2/v=O(m^6/v)=o(1)$ for $s=O(m^3)$.
Thus every point belongs to one pair packing on $v$ labels.
The Johnson bound follows, completing the proof.

## 6. A deletion estimate for all deficits

The same proof improves the [deletion estimate](deletion.md).
For $v\ge C m^{7.43}$, put $t=D(J(v,m)-M)/v$. Then deleting
$O(m^{5.43}t)$ points suffices to obtain a packing on $v$ labels.

For bounded $m$ this follows from the earlier estimate.
Take $t>1/4$, since smaller deficits need no deletions.
If $M\le vm^{5.43}$ we have $t\gg v$ for large enough $C$,
so deleting everything suffices. Otherwise (6) gives
$z=O(m^3+t)$, and $h=v+O(m^3+t)$.
The first line of (6) now gives $|Y|\ge v^2/D-O(v(m^3+t)/D)$.
The number of missing pairs on its $h$ labels is $O(v(m^3+t))$.

If $t\le v/m^{4.43}$, their adjacency matrix has norm $o(T)$
as in §5, so $h=r$. In this case the same Johnson comparison
gives $z=O(t)$. If $t>v/m^{4.43}$, we already have $z=O(t)$
since $v\ge C m^{7.43}$. In both cases the omitted and
unsaturated rows cost $O(m^{5.43}t)$ deletions by (4)–(5).

Select a basis among the $h$ columns on $Y$ by the weighted
basis lemma in §1 of [deletion.md](deletion.md).
Delete the rows of $Y$ meeting omitted columns. When $h=r$
there are no such rows. Otherwise this costs
$O(mh)=O(mv)=O(m^{5.43}t)$ by the larger-deficit condition.
There are at most $m z$ additional labels appearing in the
saturated family but absent from $Y$. Indeed their columns
have rank at most $z$ by vanishing on $Y$ and a row basis
meets all of them. Outside $Y$, each saturated row meets one
of these labels, so at most $(h-r)mz=O(m^4 z)$ further rows
meet the omitted columns by the pair condition.
Finally apply the weighted basis lemma to just the additional
labels, deleting rows meeting omitted columns at cost $O(m^2 z)$.
The remaining rows use only the $r$ selected labels on $Y$
and at most $z$ more. This proves the estimate.

## 7. One more uniform cutoff

Still for $v\ge C m^{7.43}$, every set of size at least $J(v-1,m)$
is spherical. If such a set has no packing representation on $v$
labels, it consists of a packing on $v-1$ labels and one point
outside its affine span. Also the elementary obstruction to attaining
$J(v,m)$ from §5 of [packing.md](packing.md) still applies to the
Euclidean maximum in this range. None of these statements assumes
that the fixed-$m$ packing formula holds uniformly in this range.

Indeed we need only consider large $m$. The proof of §5 through
$h=r=v-z$ used only $M\ge v^2/D-O(v)$, which still holds.
If $z\ge2$, repeat the comparison using
$$
 J(v-1,m)-J(h,m)
           \ge(z-1)\frac{\lfloor(v-2)/(m-1)\rfloor}{m}-1 .
$$
This exceeds $Tz+O(m^{5.43}(1+z))$ for $C$ sufficiently large
since $z-1\ge z/2$, contradicting (6). For $z=0$ use §5 above.
For $z=1$ apply §§2–3 of [the one-extra-dimension proof](stability.md)
to the family $Y$. Its projection argument remains valid by the
same estimates as in §5 above. In (1) of that proof, initially
$s=O(m^3)$, so $b^2/h=o(1)$, implying $g\ge0$. Then $s\le m$
and $b\le2m$. The integer $k$ for a pair is $O(m)$, so the
numerator of the expression for $k^2-g_1g_2$ is $O(m^3)=o(h)$.
The remainder of that proof uses no large-dimension estimate.
Finally the obstruction to the Johnson bound for packings applies
by §5 here, since a set of size $J(v,m)$ would have to be a packing.
