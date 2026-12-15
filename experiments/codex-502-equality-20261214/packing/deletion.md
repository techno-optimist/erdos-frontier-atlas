# A linear stability estimate for every deficit

Use the notation of [the packing theorem](packing.md) and the proof of
[the polynomial bound](power.md) with the rank estimate of its §4.
For every $\eta>0$, if $v\ge C_\eta m^{12+\eta}$ and a two-distance
set of this ratio has $M$ points, put
$$
               \Delta=J(v,m)-M,\qquad t=D\Delta/v.
$$
Then $\Delta\ge0$ and deleting at most $O_\eta(m^{10+\eta}t)$ points
leaves a set isometric to a family of incidence vectors of an
$m$-uniform pair packing on $v$ labels. The empty family is allowed.
For fixed $m$ this is a bound of order $\Delta/v$, even far from the
maximum. The conclusion concerns an isometric subset of the original
set, with arbitrary relabelling of its coordinates.

## 1. Weighted basis lemma

Let $H$ be any zero-one matrix with at most $m$ ones per row and no
pair of columns meeting twice. Omit zero columns. Among its $c$
columns one can choose a basis such that the total number of ones
in the omitted columns is at most $(m-1)c$.

Indeed, let $d_i$ count the ones in column $i$, let $T$ be the Gram
matrix of the normalized columns, and let $P$ project onto the image
of $T$. Then
$$
 \sum_i d_i(1-P_{ii})
 \le\sum_i d_i\|e_i-Te_i\|^2
 =\sum_j\frac{\#\{i\ne j:\ i,j\ {\rm meet}\}}{d_j}\le(m-1)c.
$$
Each meeting occurs just once, giving the equality. Choose greedily
a column basis in decreasing order of $d_i$. At each prefix the
number chosen is the rank of the prefix of columns. This dominates
the sum of $P_{ii}$ on the prefix, since the principal compression
of $P$ is a positive contraction with rank that of the prefix.
Indeed $P$ and the normalized column matrix have the same kernel.
Summation by parts proves that the chosen basis has weight at least
$\sum_i d_iP_{ii}$, proving the lemma.

## 2. The number of high labels

Implicit constants may depend on $\eta$. For $t\le 1/4$ the
structural theorem applies, so take $t>1/4$. If the independent set
in §1 of the polynomial proof is absent then
$M=O(m^6v+m^{19.5}\log(2m))$, forcing $t\gg v$ for sufficiently
large $C_\eta$. This case is immediate by deleting all points.

Otherwise apply the polynomial proof through §3. There are $O(m^4)$
omissions, $O(m^{10+\eta}(1+v-r))$ unsaturated rows, and the remaining
rows have incidence matrix $H_0$ of rank $r\le v$. Here we have used
the sharpened rank step on all saturated rows. Let $h,l$ count high
and low columns at threshold $\epsilon_0 v=v/(8mD)$ and put $a=v-h$.
As before, $r\ge h+l/m-O(m^5)$, and
$$
   \frac{v^2}D-O(v)-tv/D
   \le\frac{h^2}D+\frac{v}{8D}(a+O(m^5))
              +O(m^{10+\eta}(1+v-r)).
$$
Absorbing the last term proportional to positive $a$ as in the
sharpened rank step gives
$$
     |a|=O(m^5+t),\qquad l=O(m^6+mt),\qquad 1+v-r=O(m^5+t).
$$

Fix a sufficiently small $c_\eta>0$. If $t\ge c_\eta v/m^7$,
then $m^5=O(t)$, so these estimates give $O(m^{10+\eta}t)$
unsaturated rows. Apply §1 to $H_0$, with at most $mv$ columns.
Deleting all rows meeting omitted columns costs $O(m^2v)$ rows,
which is $O(m^9t)$. The remaining rows form a packing on $r\le v$
labels, as desired.

## 3. Smaller deficits

For $t<c_\eta v/m^7$ restrict to the saturated rows using only high labels.
The rows lost to low labels number at most $\epsilon_0 vl$.
Consequently the number of missing pairs on the high labels is
$O(v(m^5+t))$, using $v\gg m^{12+\eta}$ and the estimates above.
Each high degree is still at least $\epsilon_0 v-O(m^6+mt)$.
The adjacency matrix of missing pairs has operator norm at most
$O(\sqrt{v(m^5+t)})$. The Gram
argument therefore gives full column rank on the high-only family,
since $(m^5+t)m^6/v\le 1/C_\eta +c_\eta$ can be made sufficiently
small by adjusting these constants.

It follows that $h\le v$, $r\ge h$ and $l\le ma$. For $a\ge1$ the
Johnson comparison at the end of the polynomial proof gives
$$
           \Delta\ge
     a\left(\frac{\lfloor(v-1)/(m-1)\rfloor}{m}
                -\epsilon_0mv-O(m^{10+\eta})\right)\gg av/D.
$$
Thus $a=O(t)$ and all unsaturated rows may be discarded within
the asserted bound. On the low columns alone the rank is at most
$a$, as they vanish on the high-only rows. Apply §1 to the low
columns and delete rows through the omitted ones. There are at
most $(m-1)l\le m^2a$ such rows. Every remaining row uses only
the $h$ high labels and at most $a$ further labels in total.
This proves the asserted stability estimate.

## 4. Sharp order at every scale for fixed $m$

Choose an integer $1\le k\le v/(2(m+2))$. Take a maximum packing
on $w=v-1-(m+2)k$ labels in $\mathbb R^w$. In orthogonal spaces
of dimension $m+2$, add $k$ disjoint copies of the star $K_{1,m+1}$
with Gram matrix $mI+A$ for its adjacency matrix $A$.
This is positive definite since the least eigenvalue of a star
with $m+1$ leaves is $-\sqrt{m+1}>-m$.
The total dimension is $v-1=n$ and all cross distances are long.
A packing cannot contain an induced star of this size, since the
leaves must be disjoint blocks meeting the same $m$-set. Thus at
least $k$ points must be deleted. The packing formula gives
$\Delta=O_m(kv)$, showing that the order $\Delta/v$ is sharp.
