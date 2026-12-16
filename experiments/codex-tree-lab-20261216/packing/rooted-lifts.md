# Free choices of signs in the Walecki construction

Write $n=2m+1$ and project the $2m$ finite labels onto $m$ classes
in $\mathbb Z_m$, each with two representatives, called signs.
The remaining label is $\infty$. The projected Walecki cycles have
independent sign choices on individual edges. These choices remove
a coprimality restriction in [the offset construction](path-offsets.md).

**Lifting theorem.** Let $1\le k<m/2$, with no restriction on
$\gcd(k,m)$. Use the $m$ distinct class edges
$\{x,x-k\}$, $x\in\mathbb Z_m$. Omit one, replacing it by an edge
from $\infty$ to either of its endpoints. Assign the resulting $m$
pairs bijectively to the $m$ projected cycles below. In each cycle
pick any two positions having the assigned labels after projection.
Then one can realize **any prescribed signs at the selected finite positions**
by a decomposition of $K_n$ into Hamilton cycles.

In particular we may give each twice-used class opposite signs, so
the pairs have disjoint actual labels. Their prescribed circular distances
are unchanged. This gives a matching of root labels with one spare for
the singleton. No relative offset restriction besides the stated
class-edge condition is needed.

## 1. Independent switches

Write $b_t=(-1)^{t+1}\lfloor t/2\rfloor$ modulo $m$ for $1\le t\le m$.
Cycle $i\in\mathbb Z_m$ starts at $\infty$, traverses the projected path
$$
                  P_i=(i+b_1,\ldots,i+b_m),
$$
then its reverse, and closes at $\infty$. The two occurrences of
each class have opposite signs. The relative class $x$ has positions
$\pm(2x+1)$ modulo $n$, for $0\le x<m$, as in the offset construction.

Every unordered class edge occurs as an edge of exactly two paths
$P_i$. Number the edges in each path by $t=1,\ldots,m-1$, between
positions $t,t+1$. The endpoint sum is $2i$ for even $t$ and
$2i-1$ for odd $t$. For each sum the indicated positions exhaust
the distinct pairs having that sum. Indeed for odd $m$ there are
$(m-1)/2$ such pairs, and for even $m$ there are $m/2-1$ at even sums
and $m/2$ at odd sums. Thus for even $m$ the other path is $P_{i+m/2}$.
For odd $m$ the other path is $P_{i+1/2}$ at even $t$ and $P_{i-1/2}$
at odd $t$, in both cases at position $m-t$. The last position formula
follows by substitution in $b_t$.

Independently for every unordered class edge, choose which of its two
paths gives it equal endpoint signs. Give it opposite signs on the other.
Integrate these binary choices along each path, starting with either sign.
Taking the reversed half with flipped signs then covers all four actual
edges over each class edge exactly once. The two edges at $\infty$ and
the edge between the two copies of the last class also partition the
remaining edges, since the first classes and likewise the last classes
range over all labels.

In a cycle with two requested finite positions, prescribing the relative
sign requires one binary linear equation. Its support is the edge set
of the interval of $P_i$ joining the two classes. This follows by summing
sign changes along the interval and including the fixed contribution of
using a reversed half. Choosing the initial sign then gives the two
prescribed signs. The cycle with the $\infty$ position only needs its
initial sign. Thus it suffices to prove that the $m-1$ interval edge sets
are linearly independent over $\mathbb F_2$.

## 2. No closed collection

A dependence would be a nonempty collection of those intervals using
every class edge either twice or never. When $m$ is even, a selected
interval must have the same edge set as the interval in the path
translated by $m/2$, since this is the only other path using any of its
edges. Their endpoint pairs would be identical, impossible for distinct
requested edges when $2k<m$.

Now suppose $m$ odd. Order the paths cyclically in steps of $1/2$
modulo $m$. The path assigned the $\infty$ pair is absent from the
collection. Take a maximal consecutive segment of selected paths,
of length $q<m$. It is closed on its own since shared edges occur only
between neighboring paths. The $q$ requested class edges in this
segment have even degrees at every label. This follows by adding the
intervals modulo two and taking their boundaries. Consequently these
$q$ edges form a union of entire cycles of the graph of step $k$.

Translate all class labels so the paths in the segment have indices
$i=j/2$ for $0\le j<q$. Put $g=\gcd(k,m)$ and $L=m/g\ge3$. Each
component has $L$ edges. The set of endpoint sums of the $q$ requested
edges has $q$ distinct elements, since $x\mapsto 2x-k$ is bijective.
It is periodic modulo $g$, because each component uses all $x$ in a
single residue class modulo $g$. In particular $m-q$ is a positive
multiple of $L$.

We show that **every sum in this set has a representative between
$-1$ and $q-1$**. This would leave a run of $m-q-1$ consecutive
missing sums. That is impossible. A period of length $g$ has only
$(m-q)/L$ missing sums, at least one present sum, and
$m-q-1>(m-q)/L$.

## 3. Bounding the sums

In path $j$, the selected interval contains $h_j$ edges in odd
positions, shared with the preceding path, and $h_{j+1}$ in even
positions, shared with the following one. In particular
$$
 h_0=h_q=0,\qquad |h_{j+1}-h_j|\le1.
$$
For absolute differences, use the signed integer representatives
$b_t=(-1)^{t+1}\lfloor t/2\rfloor$ before reduction.
If the interval has even length, that length must be $2k$.
Indeed its endpoint positions have the same parity and their
$b$-values differ in absolute value by half the length, which is
less than $m/2$. Thus $h_j=h_{j+1}=k$. For an odd-length interval
of edges $u,\dots,v$, the absolute difference of endpoint $b$-values
is $(u+v)/2$, so this midpoint is $k$ or $m-k$. The interval has
length at most $2k-1$ since $1\le u\le v\le m-1$. In particular
all heights are at most $k$.

When the height rises, both $u,v$ are even and the sum of endpoint
labels is $j+h_j$ modulo $m$. When it falls, both are odd and the
sum is $j-h_j$. These identities follow directly from $b_u+b_{v+1}$.
They give the required range using $h_j\le j$ and
$h_{j+1}\le q-j-1$.

It remains to handle a consecutive stretch of equal heights $k$.
Each of its paths uses edge positions $u,\ldots,u+2k-1$. Put
$$
           D(u)=\min(u-1,m-2k-u).
$$
The first interval in the stretch has $u=1$. Immediately before it
a rise to $k$ uses $2k-1$ edges, starting and ending at even positions.
The midpoint must be $m-k$, since centering at $k$ would start at 1.
Its even edges therefore reflect under $t\mapsto m-t$ to
$1,3,\ldots,2k-1$ in the next path. These force $u=1$. The last
interval has $u=m-2k$ by the same argument backwards. The subsequent
fall from $k$ uses the odd positions $1,3,\ldots,2k-1$.

Across adjacent intervals of the stretch, reflect the first interval
by $t\mapsto m-t$. Its odd positions must agree with those of the
next interval. Two length-$2k$ intervals with identical odd positions
have starting points at most one apart. Since reflection preserves $D$,
it changes by at most one at each step. At least $k$ earlier steps were
needed to rise to $k$ and at least $k$ later steps are needed to return
to zero. Hence
$$
                D(u)\le\min(j-k,q-1-j-k).
$$
Finally the endpoint sum in path $j$ is $j+u+k-1$ for odd $u$ and
$j-u-k$ for even $u$, modulo $m$. Substituting
$u=1+D$ or $u=m-2k-D$ gives either $j+k+D$ or $j-k-1-D$
modulo $m$. Both lie between $-1$ and $q-1$, as required.
This proves the lifting theorem.

## 4. A quadratic-time lift

There are $m-1$ equations and each variable occurs at most twice.
Make the equations vertices of a graph and add one extra vertex with
no equation. A variable appearing twice is an edge joining its two
equations. One appearing once joins its equation to the extra vertex.
Ignore variables that never appear. Parallel edges are harmless.

All vertices are reachable from the extra vertex. Otherwise summing
the equations in an unreachable component cancels every variable,
contradicting independence. Take a spanning tree rooted there and put
all variables outside it equal to zero. Starting at the leaves, use
the edge to the parent to satisfy each equation after its children's
edges are known. At the root there is no condition left. Integrating
the changes gives the signs.

At most $m(m-1)$ edge occurrences need to be read or written at each
stage of this construction. With direct indexing by class pairs the
whole lift takes $O(m^2)$ operations on labels and bits.

## Replay

`python3 -IB rooted_lifts.py` [checks the ranks and constructs the cycles](rooted_lifts.py).
The function `lift(m,k,positions,signs)` accepts the two positions and
their requested signs in each indexed cycle. The label at position 0
is $\infty=2m$. A class $v$ with sign $s$ gets actual label $v+ms$.
The default lift uses the spanning tree. The tests repeat it with binary
elimination and check the positions, signs and entire edge partition of
both outputs independently.

For the rank checks translate to put the omitted interval in cycle zero.
This leaves $m!$ assignments of the remaining edges including the choice
of which edge to omit. Testing every allowed $k$ and assignment gives
$6,24,240,1440,15120$ cases for $m=3,\dots,7$ respectively. The odd
noncoprime case $(m,k)=(9,3)$ contributes another $362,880$.
There are also $480$ fixed-seed full construction tests through $m=32$,
half requesting distinct labels and half arbitrary signs.
