# Growing branches from a complete packing

**Conditional lifting theorem, for review.** Suppose we have any edge
decomposition of $K_N$ into trees of orders 2 through $N$. We can keep
all their shapes and add certain spanning trees of order $N+1$.
The construction finds the centre and several of its neighbours at
the same time. One neighbour is the new label $x$. It keeps the leaves
left over after the others have received their prescribed loads.

* A [sharper argument at order 19](nineteen.md) gives a centre with
  three hubs carrying **10, 3 and 2 leaves**. There are no restrictions
  on the smaller requests, by the
  [order-18 certificate](../../../../certificates/erdos-743-parity/README.md).
* At arbitrary orders, one example is a centre with $r+1$ hubs, two
  leaves on each of $r$ of them and $N-1-3r$ on the last, whenever $r$
  is positive and even and $N\ge108r$. Some of the $r$ hubs can
  instead be direct leaves, moving the corresponding pairs to the last
  hub. No upper bound on $r$ is needed if $N$ can grow.

In the all-hub example the sum of the smaller loads is $2r$, exceeding
the centre degree minus one. This puts the example outside
[strict removal](../../../codex-tree-lab-20261216/packing/chain.md#two-consequences).
Lifting a given packing does not assert existence of the starting
packing at general orders.

## Parameters for the general result

Take $N\ge4$, an even $r\ge2$ and an integer $p$ with $r<p<N$.
Assume

$$
\frac{N(N+1)}2-1>N(p-1)+\frac{(N+r-p-1/2)^2}{3}. \tag{1}
$$

Give the centre $r$ old neighbours and one new neighbour $x$. Among
the $r$ old neighbours give $e$ of them positive even loads
$a_1\le\dots\le a_e$, with $1\le e\le r$. Leave the others as direct
leaves. Write $D=a_1+\dots+a_{e-1}$, allowing $D=0$. It suffices that

$$
3p\ge N+2+2(r+D),\qquad a_e\le p-r-D-1. \tag{2}
$$

The load at $x$ is $N-1-r-D-a_e$. The tree has order $N+1$.

For the example above choose $p=\lceil(N+6r-2)/3\rceil$. Then
$D\le2r-2$, so (2) holds. Also $N/3+r\le p\le N/3+2r$.
The right side of (1) is at most
$N^2/3+2Nr-N+4N^2/27$. Subtracting from the left side gives at least
$N^2/54-2Nr+3N/2-1>0$ for $N\ge108r$.

## Counting possible centres

Call each old tree a colour. Write $p(v)$ for the number of colours
containing label $v$. Its positive degrees add to $N-1$ and
$\sum_v p(v)=N(N+1)/2-1$. Put $H=\{v:p(v)\ge p\}$,
$h=|H|$, $l=N-h$, $P=\sum_{v\in H}p(v)$.

For a label $v\in H$ in one colour, write $d$ for its number of
neighbours in $H$ and $b$ for its number outside $H$ in this colour.
We count occurrences, so an absent label contributes nothing. In the
forests induced on $H$, count only components with edges. Write

* $M=\binom h2$ for their total edges and $c$ for their number,
* $T,I$ for occurrences of respective degrees $d=1,2$,
* $Z$ for the sum of $\max(d-3,0)$,
* $F,Q$ for occurrences with $(d,b)=(1,0),(2,0)$ respectively.

Thus $F$ and $Q$ use full degrees. Handshaking on the $M+c$ occurrences
with $d>0$ gives $2T=M+3c-I+Z$. For each occurrence charge its $b$
crossing edges as follows. Set aside one edge if $b>0$ and $d\le2$.
Let $\Phi$ count all the remaining crossing edges. Each of the
$P-M-c$ occurrences with $d=0$ sets aside one edge, and the others set
aside $T-F+I-Q$. Consequently

$$
\begin{aligned}
hl &= P-M-c+T-F+I-Q+\Phi,\\
P &= hl+(M-c)/2+F+Q-(I+Z)/2-\Phi\\
  &\le hl+(M-c)/2+F+Q/2-\Phi. \tag{3}
\end{aligned}
$$

At a label $y\in H$ take either two edges from one occurrence counted
by $Q$, or one edge from each of two occurrences counted by $F$.
Either way all edges of the selected colours incident to $y$ have been
taken, and both neighbours belong to $H$. Pairing off the leaf
occurrences at $y$ and using all its degree-two occurrences gives
$\lfloor F_y/2\rfloor+Q_y$ such pairs, with no colour or neighbour
used twice.

Suppose no $y$ supplies $r/2$ pairs. Then $F_y+2Q_y\le r-1$, hence
$F+Q/2\le h(r-1)$. For $h\ge2$ we have $c\ge h/2$, since each
component has at most $h-1$ edges. Adding at most $l(p-1)$ incidences
outside $H$ to (3) gives

$$
\sum_v p(v)\le N(p-1)+h(N+r-p-1/2)-3h^2/4.
$$

This still holds for $h=0,1$ directly, using $P\le h(N-1)$.
Maximising the quadratic in $h$ contradicts (1). Thus a suitable $y$
exists.

## Moving the leaves

Begin with the new star at $x$. Choose $r/2$ pairs supplied by $y$.
In each selected colour relabel $y$ as $x$. Those colours take $r$ spokes
from $x$ and give the edges from $y$ to the same $r$ neighbours to
the new tree. We now have the edge $xy$, the $r$ edges at $y$ and
$N-1-r$ simple leaves at $x$.

Process one of the $e$ designated hubs $v$ at a time. Suppose $t$
leaves have already been moved. Let $A$ be the $N-1-r-t$ remaining
simple leaves at $x$. Both $x$ and $v$ are joined to $y$ in our new
tree. The edge $xv$ belongs to an old colour. For each other label $z$
outside $A\cup\{x,v,y\}$ both $xz,vz$ belong to old colours.
Join their colours into one group for each such $z$, taking the
equivalence classes. Give a group one unit of weight per edge from $v$
to $A$ that it owns.

Transposing $x,v$ in all the colours of selected groups preserves every
old shape. Edges to $z$ exchange or stay together, $xv$ stays fixed,
and $xy,vy$ stay in the new tree. At each selected unit the colour
takes $xs$ and gives $vs$ to the new tree, for $s\in A$. The move
therefore transfers any subset sum of the weights.

The number of old colours at an unprocessed hub $v$ is unchanged by
earlier relabellings, so is at least $p$. To count the positive weights,
begin with its current degrees by colour. Remove one for $xv$. For
each of the $r-1+t$ labels $z$, remove one for $vz$ and join its group
to that of $xz$. This costs at most one positive group per label, since
if the subtraction empties the group, the join costs no more. Thus the
number $L$ of positive weights and their sum $S$ satisfy

$$
L\ge p-r-t,\qquad S=N-1-r-t.
$$

By (2) and $t\le D$, $S\le3L-3$ and the desired even load is at
most $L-1$. The [even subset-sum lemma](../../arms/growth.md#two-branches)
supplies it. Repeating completes the lift.

## Check the calculations and examples

Run the [checker](check.py) here using Python 3.9 or later.

~~~sh
python3 -IB check.py
~~~

It checks the small integer partitions and inequalities from the
[order-19 proof](nineteen.md). Starting from nested stars and then
from nested paths in the two parity hosts, it carries out the lift
for 175 and 160 good choices respectively. It also constructs examples
at order 77 with loads $2,24,47$ and at order 245 with loads
$2,2,2,78,155$ or $0,2,2,78,157$. Zero denotes a direct leaf. The code
moves old trees only by permutations, checks the new tree and edge
partition, and rejects a duplicate edge. These examples illustrate
the lifts. The proofs for arbitrary starting decompositions are by hand.
