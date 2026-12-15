# Improving the exponent by separating residual lengths

We sharpen [the sampled-center packing theorem](central.md).
Keep its notation. Put $A_*=4.54$ and $D=m(m-1)$. We obtain
$$
                M\le v(v-1)/D+O(vm^{A_*}).
$$
For $v\ge C m^{6.54}$ with a sufficiently large absolute $C$, all
the Johnson, representation, deletion and sphericity conclusions
there hold, with deletion cost $O(m^{A_*}t)$ for
$t=D(J(v,m)-M)/v$. In particular the maximum is asymptotic to
$v^2/D$ uniformly in this range, by the same lower bound.
The sharper order estimate uses the ratio between the squared lengths
of the residuals and the inverse density of the local graphs.

## 1. Twelve instances of the spectral input

Use consecutive numbers $u,w$ in the following list, divided by 1000.
$$
        0,123,213,301,397,500,549,585,597,601,755,897,1000 .
$$
As in [the center argument](sample.md) §1, for each of the twelve
choices a graph on $l$ vertices with least eigenvalue at least
$-m$ and average degree
$$
           d\gg\max\{l/m^w,m^{A_*+u}\}
$$
contains a core. The same fixed positive $\delta<1/4$ can be used
throughout after decreasing it at the outset.

Indeed the pairs $(a,b)=(A_*+u,w)$ lie in the interior of the
stable region in [Yip, §§5, 7–8](https://arxiv.org/pdf/2610.01657v2#page=28).
Thus Corollary 8.12 applies exactly as in the center argument.
Here are the strict inequalities and a small replay for this input.

For $4+b<a<6$, $b>0$, the recursion of Definition 8.1 at zero
sends $(a,b)$ to $(a-1/r,1/r)$ where
$$
 r=\lceil f\rceil-1,\qquad
 f=1+\frac{a-3+\sqrt{(a-3)^2-4b}}{2b}.
$$
We may instead use any integer $r'\ge2$ with
$3+(r'-1)b+1/(r'-1)<a$. The larger root of
$b(x-1)^2-(a-3)(x-1)+1=0$ is $f$, so $r'<f$ and $r'\le r$.
The exact map is order-preserving for increasing $a$ and decreasing
$b$ by Observation 8.2, and dominates the update with $r'$.
Thus it suffices to reach a stable region by finitely many such
strict steps. This also proves interior membership by continuity
of the fixed-step maps and strictness of all tests.

For a stopping test use $4b<(a-4)^2$, still with $4+b<a<6$.
Write $x=a-4$. Since
$\sqrt{(a-3)^2-4b}\ge a-3-2b$ by $a-b>4$,
$r\ge(a-3)/b-1$. Thus $y=1/r$ satisfies
$$
             y<\frac{x^2}{4+4x-x^2}\le\frac{x^2}{4+2x}.
$$
Hence $4y<(x-y)^2$ and $2y<x$, preserving the stopping
conditions indefinitely. This proves stability directly.

Run `python3 -B layers.py` with the [exact rational checker](layers.py).
It obtains the following numbers of strict steps, in order.
```
[6, 7, 19, 11, 10, 4, 3, 3, 3, 28, 3, 11]
Rejected changed exponent at step 3
```
The last test changes $A_*$ to $4.53$ on the interval
$[0.755,0.897]$. The steps $r'=2,3,4$ then give
$(2521/600,1/4)$, outside the recursion domain. This checks
the rejection logic and makes no optimality claim.

## 2. The residual Gram estimate

It suffices to work for large $m$, as in [central.md](central.md).
Assume $M>vm^{A_*}$. We may suppose $v\ge m^{5.43}$ since for
smaller $v$ the estimate of [sample.md](sample.md) gives
$M\ll vm^{4.43}$. Follow central §§1–2, retaining the same $W$.
Now $b_i,q=O(m^{1-A_*})$ on $W$ and on the whole retained
set $b_i=O(m^{2-A_*})$. Thus the error $O(m^{-3.43})$ in
(2)–(3) there becomes $O(m^{-2.54})=o(m^{-2})$. All estimates
in §2 and the zero-sample step in §3 still apply. In particular
$\langle y_i,y_j\rangle=B_{ij}+o(1)$ on unsaturated rows,
where $B$ is the indicated principal submatrix of $G-HH^\top$,
and $\|y_i\|^2=\rho_i+o(1)$.

Partition the unsaturated vertices into the twelve ranges
$m^u\le\rho_i\le m^w$, assigning endpoints once. In each range
take the symmetric matrix $L$ with entries
$L_{ij}=B_{ij}/\sqrt{\rho_i\rho_j}$. It has diagonal one and
bounded entries by Cauchy–Schwarz. Its positive inertia is at most
$r_+(B)$ by restriction and congruence. Per row, discrepancies
due to shared clusters number only $O(m^3)$ by central §3, so
cost only $O(m^3)$ in squared entries.

For $i$ in this range the number of neighbors sharing no cluster
with $i$ is $O(\rho_i m^{A_*+u})$. Indeed central §3 produces a
subset of at least half this neighborhood on which $G$ is positive
semidefinite. Writing $l$ for its size, its average degree is at
least $l/(16\rho_i)-m$. For $l\ge C_1\rho_i m^{A_*+u}$ the
input of §1 would give a core, impossible as its members would
share its cluster with $i$. Each such neighbor in the same range
costs at most $1/(\rho_i m^u)$ in squared entries. Hence
$$
 (\operatorname{tr}L)^2\le r_+(B)\operatorname{tr}(L^2)
              \ll r_+(B)m^{A_*}\operatorname{tr}L.
$$
Summing the twelve cardinality bounds proves (4) of central
with exponent $A_*$.

## 3. Restoring the rank budget

Repeat central §4 with $T=\max(m^{A_*},v/(8D))$.
The proof through $h-r=O(m^3)$ is unchanged. To prove its (5),
use the stars of the remaining labels on $Y$ as before. For
$i\in Y$ subtract from the coordinate vector $e_i$ the uniform
probability vectors on the $m$ stars containing $i$, and denote
the resulting coefficient vector by $c$. On $Y$ we have exactly
$G=HH^\top$. Each star's mean incidence row equals its own label
vector plus a vector of squared norm at most $(m-1)/T$, because
all other labels in that star occur once. Thus
$c^\top Gc\le m^2(m-1)/T$ by the triangle inequality.
Since $\sum c_j=1-m$ and $b_j\ge0$, the new residual satisfies
$$
 \|y_i\|^2=c^\top Gc+2(m-1)c^\top b+(m-1)^2 q
       \le m^3/T+2m b_i+m^2q=O(m^{3-A_*})=o(1/m).
$$
Consequently its inner product with each retained $x_j$ is $o(1)$.
By (2)–(3) with the updated errors it equals
$G_{ij}-(HH^\top)_{ij}+o(1)$, so this integer vanishes.
This proves (5). Hence (6) and the asserted order bound follow
with $A_*$ throughout in place of $5.43$.

## 4. Full rank near the threshold

Assume $v\ge C m^{A_*+2}$, and first $M\ge J(v,m)-O(v)$.
As in central §5 we have $z=O(m^3)$ and $h=v+O(m^3)$.
Write $e=h-r$. Keep $h=v-z+e$ in the pair count of (6), so
its $O(mv)$ term improves to $O(ev/D)$. This gives
$z=O(m^2+e)$ after absorption of the term proportional to
$m^{A_*}z$. The number of missing pairs on $Y$ is therefore
$O(v(m^2+e))$.

Let $E$ be their adjacency matrix. On the kernel of the incidence
matrix of $Y$, the map $E$ agrees with
$\operatorname{diag}(d_i-1)+J$, with $J$ the all-ones matrix.
The latter has smallest eigenvalue at least $T-1$. Summing over
an orthonormal basis of this kernel gives
$$
            e(T-1)^2\le\|E\|_F^2\ll v(m^2+e).
$$
Thus $e\ll m^4(m^2+e)/v$, forcing $e=0$ by integrality.
In particular $\|E\|=O(m\sqrt v)=o(T)$. Now finish central
§§5 and 7 unchanged, including recovery since $m^4=o(T)$ and
$m^6=o(v)$. This proves the Johnson, representation and
sphericity conclusions.

For the deletion estimate repeat central §6, taking $t>1/4$
and $M>vm^{A_*}$ as there. The same bookkeeping gives
$z=O(m^2+e+t)$ and
$e\ll m^4(m^2+e+t)/v$. If $t\le m^2$ this forces $e=0$,
and the Johnson comparison yields $z=O(t)$. Otherwise
$z=O(t)$ directly. Whenever $e>0$, we have
$1\le e\ll m^4t/v$, hence $mv\ll m^5t$.
To avoid paying this last, larger power, note that the weighted
basis lemma is unnecessary on $Y$. Omit any $e$ columns outside
a basis. Every label occurs at most $(h-1)/(m-1)$ times by the
pair condition, so deleting all their rows in $Y$ costs
$O(ev/m)=O(m^3t)$. Outside $Y$ the costs of central §6 are
$O(m^4 z+m^2 z)$ as before. The discarded unsaturated and initial
rows cost $O(m^{A_*}t)$, proving the claim.
