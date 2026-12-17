# Searching for upper placements of spiders

A spider has at most one vertex of degree greater than two. We orient its
legs away from that vertex. For a path we use either endpoint. Two trees
of orders 19 and 17 are called red and blue. We pad blue with two isolated
vertices and seek permutations that put both trees edge-disjointly into
the graph on labels 0 through 18 with edges of sum less than 19.

The placements sought here leave a 56-edge residual graph $G$ with
a distinguished set $C$ of seven vertices and independent complement $D$.
The search allows missing edges inside $C$. If the remaining requests
are all stars, their [seven centres must be distinct](cycles.md).
The search tries the extra restriction of taking all remaining edges
at each centre in order of decreasing star size. The final evidence
for every choice of smaller odd trees consists of explicit upper maps
and the independently checked languages of the residual graphs.

## Four anchors, even with a missing edge

The [four-anchor observation](../fusion/cut/README.md) still applies
when an edge inside $C$ belongs to an upper tree. All edges of the host
induced by $D$ must belong to the two upper trees. These can have at
most eight edges among any five vertices. Any five host labels below 11
have at least nine edges, so exactly four labels in $D$ are below 11.
Write them $i<j<c<d$. All other labels of $D$ are $L=\{11,\ldots,18\}$.
If $c<8$, then $i,j,c,d,11$ span at least nine edges. Thus $c\ge8$.
Up to the symmetry swapping 9 and 10, the anchors end with 8 and 9
or with 9 and 10. In both cases the original host induces a clique on
$C$. The vertices $i$ and $j$ have respectively $8-i$ and $8-j$
neighbours in $L$. No other anchor meets $L$.

For each tree, choose seven vertices to play the role of $C$. Colour
the remaining twelve vertices by the four individually named anchor
roles and eight common low roles. The red and blue restrictions to
the four anchors must partition the six edges of a clique, or its
five edges when 9 and 10 are both anchors. Also all remaining
edges among the twelve vertices must join $i$ or $j$ to a low vertex.
The two counts of those edges, summed over the trees, recover $i,j$.
To avoid equivalent choices on equal legs, encode each leg by the
sequence of colours along it and sort the sequences. Retain the centre
colour and record the two padding colours separately.

## Solving for the centre labels

Number the centres by $k=0,\ldots,6$ in order of decreasing star size.
Require each centre to have $14-2k$ edges remaining when its turn comes,
and take all its remaining edges at that step. Each earlier centre
has taken one incident edge unless that edge belonged to an upper tree.
For a proposed red and blue vertex at index $k$, let $r,b$ be their
degrees **after omitting neighbours at earlier centre indices** in their
respective upper trees. The required original host degree is then
$14-k+r+b$. Its label is determined by

$$
x=4+k-r-b,
$$

with the twin labels 9 and 10 interchangeable at degree 9. Discard
labels already used or reserved for anchors. Test the edges to assigned
centres and anchors for collisions. When filling the centre positions
in reverse order, earlier neighbours are exactly the neighbours in the
unassigned pool. An additional quick rejection tests whether the total
number of incident edges to low vertices in the two trees exceeds
$\max(0,8-x)$.

Finally assign the low slots in increasing degree, from label 18 down
to 11. At each slot the two assigned vertices must have disjoint
neighbour sets among the centres and must account for exactly the
required edges to the first two anchors. All unused edges give $G$.
As a safeguard the search verifies the three permutations and the
edge partition for every placement that enters the candidate list.

## What the restriction excludes

An exact test for a fixed set of centres clarifies the extra assumption.
Assign a distinct star size $s(x)$ from $2,4,\ldots,14$ to each centre.
Write $r(x)=s(x)-|N_G(x)\cap D|$. Every edge to $D$ has to belong to the
star at its unique centre endpoint. We can allocate the remaining edges
if and only if every $S\subseteq C$ satisfies

$$
\sum_{x\in S}r(x)\ \ge\ |E(G[S])|.
$$

Necessity follows by counting edges whose two endpoints lie in $S$.
For sufficiency, the single-vertex inequalities give nonnegative
$r(x)$. Match each internal edge to one of $r(x)$ available places at
either endpoint $x$. The inequality for the endpoints of any collection
of edges gives Hall’s condition. The number of places equals the number
of edges by summing all seven star sizes. This gives exactly the required
allocation.

The faster label formula assumes that each internal edge goes to the
earlier centre. There are [fixed upper placements](cycles.md) where every
allocation contains a directed cycle, so changing the order of the centres
alone would miss them all.

## Why reverse the search

Many short-legged examples worked by filling the centre indices in
ascending order. Several examples with three long legs and a blue spider
with legs 3, 3, 3, 3, 3, 1 yielded no candidate before the bound. Filling
the centres in descending order and testing the low slots' capacity as
soon as each centre was assigned yielded thousands of choices for each
of these same examples. Either search may omit placements through
bounds on the number of steps, missing edges and retained candidates.
This method supplies witnesses only. A failed search cannot exclude a
packing.

## Reproduce an upper search

From the folder containing [spider_anchor.cpp](spider_anchor.cpp), point
the compiler at the parity catalogue. For an example with legs 10, 4, 4
against the blue spider above, run

```sh
c++ -std=c++17 -O3 -I../../../certificates/erdos-743-parity spider_anchor.cpp -o anchor
echo '317210 8166' | ./anchor 4000000 10000 40 1 -857 1
```

The arguments give a search node budget, the target number of distinct
labelled residual graphs, the number of candidates to retain, the
maximum number of missing centre edges, a seed and a CPU time fraction.
A negative seed fills the centre positions backwards. A positive seed
fills them forwards. In both cases a coprime stride traverses compatible
pairs of anchor colourings, with a separate cap on work per pair of
colourings. Seed zero iterates in order without the local caps. The
search considers graphs with between 15 and 17 non-isolated vertices.

The example retained 40 of 5,558 distinct residual graphs. Each output
row gives the two tree IDs and a heuristic score, then the adjacency
masks of the residual graph, then three permutations in the order
residual, red, blue. Each permutation sends host labels to labels in
the corresponding graph, padding with isolated vertices at the end.
The lower score favours larger individual degrees outside the centres
and neighbourhoods close to initial segments of the ordered centres.
These scores play no role in checking a packing.
