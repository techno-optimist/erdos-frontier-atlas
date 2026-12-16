# Center roots at every order

**Theorem.** The paths $P_1,\ldots,P_n$ have a [rooted packing](rooted.md)
with each root anywhere in the center of its path. That is, the two
distances from a root to its endpoints differ by at most one. In fact,
at even order $n=2h+2\ge6$ the construction below gives another
conclusion. Prescribe arbitrary roots through $P_{h+2}$. We can choose
roots on the remaining paths, including a center on the spanning path,
so that the whole list packs. One explicit family has $2\cdot h!$
distinct rooted lists up to reversal.

The [odd case](path-offsets.md) allows every choice of roots. The
[small even orders](even.md) also allow all choices. Here we give two
criteria for even orders by adding a vertex to an odd host. The first
proves the theorem. The second uses a polynomial with an extra set of
restrictions when $n-1$ is prime.

## 1. Add two edges per cycle

Take $h\ge2$, put $p=2h+1$, and partition $K_p$ into $h$ Hamilton
cycles. Introduce a new vertex $x$. Set aside $P_1,P_2$ and pair
the remaining **edge lengths**
$$
                 l,\quad R=p+2-l,\qquad 2\le l\le h+1.
$$
For each pair use a separate cycle. Write its vertices in cyclic order
as $V(0),\dots,V(p-1)$, with indices modulo $p$. The choice of
cycle, orientation and origin may vary from pair to pair.

For $l=2$ use
$$
              (x,V(0),V(1)),\qquad
              (x,V(1),V(2),\dots,V(p)).
$$
This is the special pair. For each ordinary pair $l\ge3$ use
$$
 (u,x,V(0),V(1),\dots,V(l-2)),\qquad
 (V(0),V(-1),\dots,V(-R)).
$$
The arcs partition the cycle edges. In an ordinary pair $R<p$, and
$u$ must lie outside $V(0),\ldots,V(l-2)$.

Measure prescribed root positions $a,b$ in edges from the respective
starts shown, reversing the input paths as desired. Require $a\ge1$,
$b\ge1$ in the special pair and $a\ge2$ in every ordinary pair. Thus
the roots are at $V(\alpha),V(\beta)$ where
$$
 (\alpha,\beta)=
 \begin{cases}
 (a-1,b)&l=2,\\
 (a-2,-b)&l\ge3 .
 \end{cases}
$$

It suffices to obtain distinct root labels and, separately, to make
the $h+1$ labels $V(0)$ and the special $V(1)$ distinct. Call these
last labels anchors. They may coincide with root labels. The
$u$'s can now be chosen greedily in decreasing order of $l$. There
are $h$ nonanchors, at most $l-2$ are forbidden by the arc since
$V(0)$ is an anchor, and $h+1-l$ were already used. At least one
choice remains. Use the last unused edge out of $x$ as $P_2$, rooted
at $x$. The singleton takes the unused old root label.

## 2. A common separation

Write $\|d\|=\min(d\bmod p,(-d)\bmod p)$. Suppose the root separations
$\|\beta-\alpha\|$ have a common positive value. Require
$\alpha+\beta\ne0\bmod p$ on every ordinary row, and
$\alpha+\beta\ne1\bmod p$ on the special row.

Use [Walecki cycles](walecki.md) with position zero at $\infty$ and
the other positions occupied by the Hamilton paths on $2h$ labels
$$
        i,\ i-1,\ i+1,\ i-2,\ i+2,\ \dots,\ i-h
        \pmod {2h},\qquad 0\le i<h.
$$
A class consists of the two representatives of a residue modulo $h$.
In each cycle, opposite positions $s,-s$ about zero, with $s\ne0$,
use both representatives of one class. That class increases by $i$
from its value in cycle zero. Reversing the cycle exchanges the two
representatives of every class.

Put $V(0)$ at position $t=-(\alpha+\beta)/2$ modulo $p$, where 2 is
invertible since $p$ is odd. The roots are at the two positions
$\pm(\beta-\alpha)/2$. These are the same unordered positions in
all cycles. Hence the roots automatically occupy every finite label
once, regardless of how we assign the cycles to the requests.

On each ordinary row $t\ne0$. Its anchor class has the form $i+c$,
where $c$ is determined by $t$. These $h-1$ classes can all be made
distinct. Add one dummy displacement to the $c$'s making their sum zero
modulo $h$. By [Marshall Hall's permutation theorem](https://doi.org/10.1090/S0002-9939-1952-0050579-7)
there is an assignment to starting indices $i$ with all $i+c$
distinct. Use the dummy's cycle for the special request. Its two
anchors at $t,t+1$ cannot occupy both representatives of one class,
since $2t+1\ne0$ there. Thus we may reverse each ordinary cycle
independently to avoid both special anchors. This proves the criterion.

**Centers.** Set $a=1,b=h$ for the special pair. Elsewhere set
$a=\lceil l/2\rceil$, $b=\lceil R/2\rceil$. As $l+R$ is odd,
$a+b=h+2$. Thus the common separation is $h$. Also $b\ge a$,
so the ordinary anchor condition holds, and $h\ne1$. This proves
the center assertion.

**Many more rooted lists.** In the special pair choose $e=0$ or $1$
and put $a=1+e,b=h+e$. In every other pair independently take any
$a=2,\ldots,l$. Write $D$ for the odd member of $\{h,h+1\}$ and put
$b=D-a+2$. We have $1\le b\le h+1<R$. All separations have norm $h$,
and $a-2\ne b$ by oddness of $D$. Each short path can take any root
since for $l\ge3$ some endpoint is at distance at least two. No two
different choices of $a$ yield isomorphic rooted pairs. If both
positions were reflected we would have $a+a'=l$, $b+b'=R$,
contradicting the oddness of $l+R$ since both sums $a+b,a'+b'$
are $D+2$. The count is $2\prod_{l=3}^{h+1}(l-1)=2\cdot h!$.

## 3. Distinct separations at prime $p$

Instead suppose the $h$ root separations are precisely $1,\dots,h$,
with $p$ prime. Keep $\alpha+\beta\ne0\bmod p$ in every ordinary pair.
No further condition on the special anchors is needed.

Work in $\mathbb F_p$. On each row use the step
$s=(\beta-\alpha)^{-1}$. These steps represent the nonzero residues
up to sign, so their cycles partition $K_p$. Place the two roots at
$z,z+1$. The anchor $V(0)$ is $z+c$ with $c=-\alpha s$. On an
ordinary row we can instead negate $s$ and exchange the root labels,
giving $V(0)=z+1-c$. The two choices are distinct by hypothesis.
The special anchors are $z+c,z+c+s$.

Index the rows by $1,\dots,h$ with the special row first. Let $z_i$
range over $0,2,\dots,2h-2$. Distinct $z_i$ give disjoint pairs of
roots. Write $A_i=z_i+y_i$ with $y_1=c_1$ fixed and
$y_i\in\{c_i,1-c_i\}$ for $i>1$. Write $A'_1=A_1+s_1$ and
$\Delta(w)=\prod_{i<j}(w_j-w_i)$. We need one nonzero value of
$$
              \Delta(z)\,\Delta(A)\prod_{i=2}^h(A_i-A'_1).
$$

Its total degree is $h(h-1)+h-1$. In the highest-degree part the
last two factors together are
$$
          \det\left((z_i+y_i-z_1)^j\right)_{2\le i,j\le h}.
$$
Taking the coefficient of $\prod_{i=2}^h y_i$ replaces each entry
by $j(z_i-z_1)^{j-1}$, since each variable occurs in just one row.
The determinant becomes $h!\Delta(z)$. The coefficient of
$\prod z_i^{h-1}$ in $\Delta(z)^2$ is $(-1)^{\binom h2}h!$, since
the two permutations of the exponents have to be complementary.
Thus the coefficient at the grid's top multidegree is
$(-1)^{\binom h2}(h!)^2\ne0$ modulo $p$. The same
[grid interpolation](walecki.md) proves existence.

For example, keep $a=1+e,b=h+e$ for the special pair. For every
ordinary pair take $a=2+q,b=l-2-q$ with $0\le q\le l-2$,
$2q\ne l-2$. Its separation is now $l-2$.

## Checks

Run `python3 -IB anchors.py`. The [constructor](anchors.py)
checks the paths, all edges and prescribed roots independently of
the two criteria. It tests all center lists for $2\le h\le50$,
all 11,824 common-separation examples in the displayed factorial family
through $h=7$, and 908 distinct-separation examples at $h=2,3,5,6$.
For the last four values it also checks the coefficient by finite-field
interpolation. Another 156 fixed-seed lists test both methods.
The common-separation algorithm uses the [Hall insertion](path-offsets.md).
For distinct separations the script uses finite search for the slots
and signs.
