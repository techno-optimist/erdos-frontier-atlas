# A polynomial range of distance ratios

Let $m\ge2$ be an integer, $v=n+1$, $D=m(m-1)$, and let $g_m(n)$
be the largest size in $\mathbb R^n$ with squared distances $2(m-1),2m$.
We use [the fixed-ratio proof](packing.md), with the following
changes to make the estimates uniform.

**Proposed theorem.** For every fixed $\eta>0$,
$$
          g_m(n)\le \frac{v(v-1)}{m(m-1)}+O_\eta(m^{10+\eta}v).
                                                                    \tag{1}
$$
When $v\ge C_\eta m^{12+\eta}$, every such set of size at least
$J(v,m)-v/(4D)$ is isometric to an $m$-uniform pair packing on $v$
labels, written as incidence vectors. In particular $g_m(n)\le J(v,m)$
there. The following consequences hold for any fixed $\epsilon>0$,
as $n\to\infty$.

* Uniformly for $2\le m\le n^{1/12-\epsilon}$,
  $g_m(n)\sim v^2/(m(m-1))$.
* For $3\le m\le n^{1/10-\epsilon}$,
  $g_m(n)\le(1/6+o(1))n^2$. Thus this entire range is separated
  from the size $n(n+1)/2$ of the Johnson construction at $m=2$.

The last exclusion is extended further in [the sampled-center argument](sample.md), with different methods. The key extra input here is
[Jin, Milojević, Tomon and Zhang, Theorem 1.2](https://arxiv.org/pdf/2509.03490#page=3),
from their work on Chowla's cosine problem. For fixed
$0<\gamma<1/10$ a graph of sufficiently large average degree $d$
with smallest adjacency eigenvalue at least $-d^\gamma$ contains a
clique of size at least $d^{1-4\gamma}$. We also explain how to
apply this to a matrix with only conditional positivity.

## 1. Extracting an independent set

Use the short graph $A$ and $G=mI+A$ of the fixed-ratio proof.
Set $t=\lceil A_0 m^4\rceil$, $L=\lceil A_0 m^5\rceil$ for a sufficiently large absolute
constant $A_0$. We first show that an induced subgraph with no
independent set of size $t$ and no clique of size $100m^2 t$
has order $O(m^{19.5}\log(2m))$. All constants in this section are
absolute.

Write $w$ for its order, $\mathbf1$ for the constant vector and
$$
     a_i=(G\mathbf1)_i/w,\qquad p=\mathbf1^\top a/w.
$$
We may suppose $w\ge m$, so $a_i\le2$. By Turán's theorem
$p\ge1/t$. The indices with $a_i\ge3p/4$ have total weight at
least $wp/4$ under the weights $a_i$. Split their values into
intervals of ratio $1+m^{-5}$ starting at $3p/4$. There are
$O(m^5\log(2m))$ intervals. If $w$ exceeds a sufficiently large
constant times $m^{19.5}\log(2m)$, one interval $[u,u(1+m^{-5})]$
has weight at least $10m^{10.5}$. Restrict to
$s=\lceil m^{10.5}/u\rceil$ vertices in that interval.

Let $P$ project off the constants in the original $w$ coordinates.
We have
$$
             G=PGP+a\mathbf1^\top+\mathbf1a^\top-pJ,
                   \qquad PGP\succeq0 .
$$
On the selected principal submatrix the last three terms are
$(2u-p)J+e\mathbf1^\top+\mathbf1 e^\top$ with
$\|e\|^2\le s u^2 m^{-10}$ and $2u-p\ge2u/3$.
Completing the square in the coordinate sum shows that their
smallest eigenvalue is at least $-\|e\|^2/(2u-p)\ge-O(m)$.
Their entries are all at least $2u-p$, so the average short degree
in this subgraph is at least $(2u-p)s-m\gg m^{10.5}$, using positivity
on the constant vector for the restricted $PGP$.
With $\gamma=0.097$, the cited theorem gives a clique of size
$\gg m^{10.5(1-4\gamma)}=m^{6.426}$ up to a constant factor, too large
for sufficiently large $m$. Bounded $m$ is covered by Ramsey's
theorem, increasing the absolute constant.

Suppose the original set has no independent set of size $t$.
Whenever a maximum clique has size $s\ge100m^2t$, delete it
and all its almost-complete neighbors as in §1 of the fixed-ratio
proof. Only $O(m^2s)$ vertices are deleted. Indeed two almost-complete
neighbors missing the same clique member have projected inner product
at least $(1-K^2/s)/(m-1)$ and full inner product at most
$(m-1+2K)/s$ relative to the centroid, with $K=4m^2$.
Their perpendicular components have inner product at most
$-1/(2(m-1))$ and squared norms at most $2m$. This gives the claimed
bound on squaring the norm of their sum. The independence number
drops at each step since $s>Kt$. As $s\le v$, this proves the bound
$$
                    O\big(m^6 v+m^{19.5}\log(2m)\big)                \tag{2}
$$
in the absence of the independent set. If $v\ge m^{10}$ this is
$O(m^{10}v)$, sufficient for (1). If $v<m^{10}$ use the absolute
bound $O(v^2)$. The stability hypothesis when
$v\ge C_\eta m^{12+\eta}$ makes (2) impossible.

## 2. The cluster calculation with a small error


Take the independent set of size $t$ and omit it and its almost
complete neighbors. Only $O(m)$ of the latter occur, by §1 of
the fixed-ratio proof. Center at the centroid of the independent
set. The actual Euclidean vectors $x_i$ left after this omission
satisfy
$$
 \langle x_i,x_j\rangle=G_{ij}+\frac{m-p_i-p_j}{t}
                       =G_{ij}+O(m^2/t) \tag{3}
$$
with $p_i$ the number of neighbors in the independent set. This
holds also on the diagonal.

Use these vectors to repeat the cluster argument. For any $L$-clique
its mean $u$ has squared norm $1+O(m^2/t)$ and its inner products
with vertices are within $O(m^2/t)$ of zero or one. The centered
simplex calculation of the variance is exact on every clique.
So the minority on another clique has size $O(m)$. In the
near-one majority case the two means are within $O(m/\sqrt t)$
in norm, and their vertex tests differ by $O(m^{3/2}/\sqrt t)$.

We use the sign of the last two terms in the numerator in (3) to
improve the **upper** bound on the inner product of the means of
two distinct clusters. In this case the minority is near one, so
at most $O(m)$ members of one defining clique are in the other
cluster. All other members have at most $4m^2$ neighbors there.
Averaging $G$ gives $O(m^2/L)$ and the correction in (3) adds at
most $m/t$. Hence the inner product is at most $O(m^2/L+m/t)$.
It is also bounded below by $-O(m^2/t)$.

For any $k\le m+1$ distinct clusters containing a vertex $i$, this
one-sided bound on the cross terms gives
$$
        \left\|x_i-\sum_{a=1}^k u_a\right\|^2
            \le m-k+O(m^4/L+m^3/t)=m-k+O(1/(A_0m)).
$$
Indeed the terms involving $x_i$ or a diagonal mean square cost
$O((k+1)m^2/t)$ and the cross terms $O(k^2(m^2/L+m/t))$.
This rules out $k=m+1$. For $k=m$ take the inner product with
any $x_b$. The discrepancy in (1) of the fixed-ratio proof is
$O(1/\sqrt{A_0}+m^3/t)$, hence zero by integrality for $A_0$ large.
Keep the notation
$$
          \rho_i=m-\#\{\text{clusters containing }i\},
          \qquad y_i=x_i-\sum_{a:\,i\in C_a}u_a ,
$$
where $C_a$ here denotes the cluster. Thus $\|y_i\|^2\le 2\rho_i$
when $i$ is unsaturated.

## 3. A trace estimate for the unsaturated vertices

Put $B=G-HH^\top$ on all retained vertices, with $H$ the vertex
by cluster incidence matrix. It is supported on unsaturated
vertices. We show that for each such vertex $i$,
$$
                   \sum_j B_{ij}^2\ll_\eta m^{10+\eta}\rho_i .     \tag{4}
$$

Within a cluster with defining mean $u$, put $z_i=x_i-u$.
Then $\|z_i\|^2\le2m$ and for distinct members
$$
            \langle z_i,z_j\rangle=G_{ij}-1+O(m^2/t).
$$
For one member with $b$ nonneighbors in the cluster, sum the vectors
of the latter to get $w$. Then $\langle z_i,w\rangle\le-b/2$ and
$\|w\|^2\le2mb+O(b^2m^2/t)$. By Cauchy–Schwarz $b=O(m^2)$,
using $t\ge A_0m^4$. Similarly, subtract both means from vectors
in the intersection of two distinct clusters. This time the
pairwise inner products are at most $-1+O(m^2/t)$ and the squared
norms at most $2m$, so the intersection has size $O(m)$. As a
vertex is in at most $m$ clusters, these two sources of discrepancy
contribute only $O(m^3)$ possible partners per vertex, each
contributing at most $m^2$ to (4).

It remains to count neighbors of $i$ sharing no cluster with it.
Call their set $S$. For each $j\in S$,
$\langle y_i,x_j\rangle=1+O(m^3/t)$ since all subtracted means
belong to clusters missing $j$. Hence any subset $W\subseteq S$
of size $w>0$ satisfies
$$
   \left\|\sum_{j\in W}x_j\right\|^2\ge\frac{w^2}{8\rho_i},
   \qquad
   \frac1w\mathbf1^\top A_W\mathbf1\ge\frac{w}{16\rho_i}-m,
$$
by Cauchy–Schwarz and (3).

We can arrange $w\ge|S|/2$ with $G_W\succeq0$. From the original
independent set choose uniformly $a=8m^2$ vertices missing $i$.
For each $j\in S$ the chance of including a neighbor of $j$ is at
most $4m^2 a/(t-4m^2)<1/2$. Keep the $j$ with no such neighbor,
using a choice achieving at least the expected number. Recenter at
the centroid of these $a$ independent vertices. On $W\cup\{i\}$
the resulting Gram matrix is exactly $G+(m/a)J$ by (3) with this
new independent set. Project off the new vector of $i$. This gives
$$
             G_W\succeq \left(\frac{(1+m/a)^2}{m+m/a}
                                   -\frac ma\right)J\succeq0 .
$$

Thus $A_W$ has smallest eigenvalue at least $-m$, and $W$ contains
no $L$-clique since $i$ too would belong to its cluster.
Apply the cited theorem with $1/(10+\eta)<\gamma<1/10$.
It follows that $w=O_\eta(\rho_i m^{10+\eta})$. Indeed for an
unbounded ratio $w/(\rho_i m^{10+\eta})$ the average degree grows
faster than $m^{10+\eta}$, so the eigenvalue hypothesis holds and
the guaranteed clique exceeds $L$, as $(10+\eta)(1-4\gamma)>6$.
This proves (4), including the diagonal term $\rho_i^2$.

Let $r_+$ denote the number of positive eigenvalues of $B$. Then
$r_+\le\operatorname{rank}G\le v+1$, since $G-B$ is positive
semidefinite. Cauchy–Schwarz on the positive eigenvalues gives
$$
       (\operatorname{tr}B)^2\le r_+\operatorname{tr}(B^2)
                   \ll_\eta r_+m^{10+\eta}\operatorname{tr}B ,
$$
using (4). Thus at most $O_\eta(m^{10+\eta}v)$ vertices are
unsaturated, since each contributes at least one to the trace.
All subsequent implicit constants may depend on $\eta$.

## 4. The rank estimates

Use the notation of §3 of the fixed-ratio proof, with high threshold
$\epsilon_0 v$ for $\epsilon_0=1/(8mD)$. In (2) there the error
constant is $O(m^5)$, since there are at most $mv$ columns and
$(m-1)mv/(\epsilon_0 v)=O(m^5)$. The saturated rows therefore number
at most
$$
 \frac{(v+C m^5)(v+C m^5-l/m)}D+\epsilon_0 v l
 \le\frac{v^2}D+O(m^3 v)-\frac{7vl}{8mD}
$$
for $v\ge m^{10}$ and a suitable absolute $C$. With the bound on
unsaturated vertices and on the omitted set, this proves (1).

For the structural assertion suppose the size is at least
$J(v,m)-v/(4D)\ge v^2/D-O(v)$ and $v\ge C_\eta m^{12+\eta}$.
Write $r=\operatorname{rank}H_0$, where $H_0$ is restricted to **all**
saturated rows. In fact
$$
                        r_+\le v+1-r .
$$
Indeed take the direct sum of the positive eigenspace of $B$ and
an $r$-dimensional subspace supported on the saturated rows on
which $HH^\top$ is positive definite. Since $B$ vanishes on the
second subspace and $HH^\top\succeq0$, this gives a positive subspace
of that dimension for $G$. Apply the trace bound from §3.

Put $a=v-h$. The rank inequality already obtained gives
$r\ge h+l/m-O(m^5)$, so $a\ge -O(m^5)$, $l\le m(a+O(m^5))$.
Including the omitted and unsaturated rows, our lower bound implies
$$
 \frac{v^2}D-O(v)
 \le \frac{h^2}D+\frac{v}{8D}(a+O(m^5))
             +O_\eta\big(m^{10+\eta}(1+v-r)\big).
$$
If $a\ge0$, we have $v^2-h^2\ge av$ and $1+v-r\le a+O(m^5)$.
Taking $C_\eta$ large absorbs the term $O_\eta(m^{10+\eta}a)$
into $av/(4D)$. Thus $|a|=O_\eta(m^5)$ in all cases and
$l=O_\eta(m^6)$. Removing the rows meeting low labels costs at most
$\epsilon_0 vl=O_\eta(m^3v)$ rows. The unsaturated and omitted
sets together cost $O_\eta(m^{15+\eta})=O_\eta(m^3v)$, too.
Thus on the family using only high labels the number of missing
pairs is $O_\eta(m^5v)$. Their adjacency matrix has norm
$O_\eta(m^{5/2}\sqrt v)$ by the Frobenius bound.
Each retained high label has degree at least
$\epsilon_0 v-O_\eta(m^6)$. Since $v\ge C_\eta m^{12+\eta}$,
the Gram argument gives full column rank on the high-only family.
Here the implicit constants can be fixed independently of further
increases in $C_\eta$. Hence $h\le v$, $l\le m(v-h)$ as in the
fixed-ratio proof, and the number of unsaturated vertices is at most
$O_\eta(m^{10+\eta}(v+1-h))$.

If $h<v$, the Johnson bound on high-only rows therefore gives
total size at most
$$
 J(v,m)-(v-h)
 \left(\frac{\lfloor(v-1)/(m-1)\rfloor}{m}
                 -\epsilon_0 mv-O(m^{10+\eta})\right).
$$
This contradicts the assumed size, proving $h=v$. In the recovery
argument of §4 of the fixed-ratio proof, only $O(m^3)$ coordinates
are large. Excluding them costs $O(m^3)$ occurrences per other
label, hence at most $O(m^4v)$ further missing pairs, so the same
full-rank conclusion holds. Also $(m-\sigma s)^2/v=O(m^6/v)<1$.
This completes the structural claim.

## 5. Matching leading term

When $m\to\infty$ in the stated asymptotic range, take the largest
prime $q\le v/m$. Then $q\sim v/m$ by the prime number theorem,
and $q>m$. On $m$ disjoint groups of size $q$, take the $q^2$ blocks
$$
       \{(i,\alpha i+\beta\bmod q):0\le i<m\},
              \qquad \alpha,\beta\in\mathbb F_q.
$$
Any two distinct blocks share at most one label. Both distances
occur among their incidence vectors. Since $q^2\sim v^2/D$, this
gives the lower bound whenever $m$ tends to infinity. Each fixed $m$
is handled by the exact packing formula. The two together give uniform
asymptotics by passing to subsequences. The upper estimates stated
at the start follow from (1) by choosing $\eta$ small enough in
terms of $\epsilon$.
