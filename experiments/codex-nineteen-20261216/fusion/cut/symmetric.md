# Six pairs of leaves against four triples

Take the half graph $H=H_{19}$, with an edge at each pair of distinct
labels of sum less than 19. Put a red centre with six hubs carrying two
leaves each in $H$. Put a blue centre with four hubs carrying three leaves
each on disjoint edges. Call the two labels omitted by blue **blanks**.
These are trees 42,087 and 23,735 in the order used by the search.

**Claim.** Suppose the remaining graph $U$ consists of a seven-clique
$C$, an independent set $D$ of size twelve, and some edges between the
two sets. Among the vertices of $D$, at most four have degree at most
one in $U$ and at most two have degree at least six in $U$.

Call these vertices **small** and **large** respectively. We allow
arbitrary degrees in $C$. The [bank inequality](README.md) then rules
out all 505 listed destinations, since $2\cdot4+2<11$. The claim
places a restriction on the graph left after the two trees. Other graphs
can allow a successful packing.

## A small graph to colour

Inside $D$ every host edge has to be red or blue. Inside $C$ neither
colour is allowed. The two forests can cover at most eight edges on
any five labels in $D$. Since any five of 0 through 10 span at least
nine host edges and $C$ has size seven, exactly four of 0 through 10
belong to $D$. If the third of those four were below 8, the four would
form a clique, and label 11 would meet at least three of them. That
would again give nine edges in $D$ on five labels. Hence

$$
D=\{i,j,c,d\}\cup\{11,\ldots,18\},\qquad i<j<c<d,\quad c\ge8.
$$

The four **anchors** $i,j,c,d$ form either a four-clique, with $c=8$
and $d=9$ up to twins, or a diamond with $c=9,d=10$ and $cd$ missing.
Call label $19-t$ **slot** $t$ for $1\le t\le8$. It has host degree
$t$. Its neighbours in $D$ are $i$ if $t>i$ and $j$ if $t>j$, with
no others. Write

$$
u(v)=d_U(v)=d_H(v)-d_{\rm red}(v)-d_{\rm blue}(v).
$$

The two subtracted degrees are the **full** tree degrees. In particular
a red hub always costs three in this formula, even with some edges outside
$D$. A blue blank costs zero.

Label $i$ has $11-i$ neighbours in $D$. As the two maximum degrees
sum to ten, $i\ge1$. Slot 1 holds a red leaf and a blank. Its red
hub at label 0 lies in $C$, so the red centre is in $D$. This also
bounds every red degree within $D$ by five.

If the blue centre were in $C$, every blue hub would lie in $D$, and a
blue leaf in $D$ would have a blue edge there. Thus each of slots
1 through $i$, isolated in $H[D]$, would hold either a blank or a blue
hub. None of the first three slots can afford a blue hub. There are only
two blanks, so $i\le2$. Now $11-i\ge9$, yet the blue degree in $D$
is at most three and the red at most five. This contradiction puts both
centres in $D$.

Let $r,s$ be the numbers of red and blue hubs in $D$ and let $\delta$
be the number of blanks in $C$, either zero or one. Each colour in
$D$ has a single component with edges. It consists of the centre, all
its hubs in $D$, and their leaves in $D$. To count the leaves, note that
the $6-r$ red hubs in $C$ leave room there for $1+r$ red leaves, each
attached to a hub of $D$. Similarly $C$ contains $3+s-\delta$ blue
leaves. This gives

| Colour | Hubs in $D$ | Leaves attached to those hubs within $D$ |
|---|---:|---:|
| Red | $r$ | $2r-(1+r)=r-1$ |
| Blue | $s$ | $3s-(3+s-\delta)=2s-3+\delta$ |

Each colour has at least two anchor edges since the other supplies at
most three. Hence $r,s\ge2$, and each component has diameter at least
three. All vertices isolated in one colour within $D$ are leaves in the
full tree or blanks. On slots 1 through $i$, therefore, $u=t-2$ or
$t-1$. At most three of these slots are small. Since $i\le7$, only
slot 7 could be large, and it would need the spare blank.

## A four-clique on the anchors

The two colours on the four-clique are complementary spanning trees.
Each is a path, since the complement of a star contains a triangle.
Every such path in either tree contains the centre as one interior
vertex, a hub as the other, and a hub and a leaf as endpoints.

Put $A=r-2$ and $B=s-2$. Beyond the four anchors the red centre needs
$A$ more hubs and the red anchor hubs need $A$ more leaves in total.
Indeed, any additional hubs are in slots and cannot have a leaf there,
since the slots are independent. The blue counts are $B$ and
$2B+\delta$. No slot can have two links of one colour to the anchors,
since this would close a cycle.

If $A>0$, the red centre and a red hub have to occupy $i,j$, the only
anchors with access to slots. In particular $ij$ is red. Likewise
$B>0$ forces $ij$ blue. Slot 8 needs both colours because $j\le7$.
This forces $A>0$, then $B=0$, then $\delta=1$. The only blue link
goes to slot 8. Thus $j=7$. Red needs $A$ links at each of $i,j$,
and $j$ can supply only one. So $A=1$ and $i=6$.

Slots 7 and 8 each hold a red hub or leaf and a blue leaf. Their
residual degrees are 3 or 5, and 4 or 6, respectively. On the anchors
only the red centre can give a small vertex, since the other full degree
sums are at most seven and the host degrees are at least nine. For the
large vertices, the red centre costs at least seven together with blue,
against a host degree at most twelve. The red leaf lies at $c$ or $d$,
and is an interior vertex of the blue path by complementarity. Its
degree sum is five against a host degree at most ten. A red hub can
give a large vertex only when paired with the unique blue leaf on the
path. This gives at most one large anchor. Together with slots 1 through
6 these estimates prove both bounds.

## A diamond on the anchors

It helps to regroup the vertices of $D$ by their neighbours. Beyond
$i,j$ and the isolated slots, the remaining vertices consist of

* $W$, the slots $i+1,\ldots,j$ adjacent only to $i$,
* $Y$, the twins 9 and 10 together with slots $j+1,\ldots,8$, all
  adjacent to both $i,j$.

There are no edges within $W\cup Y$. Let $G$ be the colour of $ij$,
and $F$ the other colour. The tree of colour $G$ never takes both
edges at a member of $Y$, since this would form a triangle. Thus $F$
meets every member of $Y$. It must use both $i,j$ since its nontrivial
component has diameter at least three. To connect them, $F$ takes
both edges at exactly one $k\in Y$. Two such vertices would give a
cycle. Each member of $Y'=Y\setminus\{k\}$ now receives one edge of
each colour, at opposite anchors.

Let $g_i,g_j$ count the links of $G$ from the respective anchors into
$W\cup Y'$ and $f_i,f_j$ the corresponding links of $F$. The
nontrivial component of $G$ within $D$ is a
double star with both counts positive. Its centre is one of $i,j$, a
hub occupies the other, all additional hubs attach to the centre, and
all its leaves within the component attach to the anchor hub. Thus

* if $ij$ is red then $g_i=g_j=r-1$,
* if $ij$ is blue then the counts at centre and hub are $s-1$ and
  $2s-3+\delta$ respectively.

For $F$, vertex $k$ has degree two within $D$. If it is the centre,
then $i,j$ are its only two hubs there. Otherwise it is a hub, with
the centre at one anchor and a leaf at the other. In that case the
component has just one leaf attached to a hub, namely that anchor leaf.
Indeed, every other hub is joined to the centre in $W\cup Y'$ and
has no possible further neighbour, as the anchor leaf already has its
edge. The leaf counts in the table again force exactly two hubs in $D$.
So for $F$ red, $r=2$ and $f_i+f_j=1$. For $F$ blue, $s=2$ and
$f_i+f_j=1+\delta$. When $k$ is a blue hub we must have $\delta=0$.

Every link from $j$ into $Y'$ needs a link of the opposite colour from
$i$. Counting those links, and then the links to $W$, gives

$$
g_j\le f_i,\qquad f_j\le g_i,\qquad
9-j=g_j+f_j,\qquad j-i=g_i+f_i-g_j-f_j>0.
$$

If $ij$ is blue, $F$ is red, so $g_j=f_i=1$ and $f_j=0$.
This gives $s=2$, $g_i=1+\delta$. If $ij$ is red, $g_i=g_j$,
so $f_i>f_j$. Hence $f_i=1+\delta$, $f_j=0$ and $r-1\le1+\delta$.
These are all the possibilities.

| Owner of $ij$ | $r$ | $s$ | $\delta$ | $i$ | $j$ | $(g_i,g_j)$ | $(f_i,f_j)$ |
|---|---:|---:|---:|---:|---:|---|---|
| Blue | 2 | 2 | 0 or 1 | $7-\delta$ | 8 | $(1+\delta,1)$ | $(1,0)$ |
| Red | 2 | 2 | 0 or 1 | $7-\delta$ | 8 | $(1,1)$ | $(1+\delta,0)$ |
| Red | 3 | 2 | 1 | 5 | 7 | $(2,2)$ | $(2,0)$ |

### Counting the small vertices

Among $i,j$ only the red centre could give a small vertex, since the
other degree sums are at most seven there. In the first two rows the
members of $Y$ have host degree nine. At $k$ the vertex of colour $G$ is a
leaf or blank. At the other member both colours use leaves or hubs.
Thus the degree sums are at most seven. On $W$ only one colour has an
edge in $D$, so the sum is at most five against a host degree of at
least seven.

In the last row $k$ is the blue centre, the members of $Y'$ carry blue
leaves, and $W$ has only red links. The degree sum is five at $k$ and
at most four on $W\cup Y'$, against host degrees at least eight and six
respectively. In all rows, adding the at most three small isolated slots
gives the bound of four.

### Counting the large vertices

**First row.** Blue has full degree four at both anchors $i,j$. At
$i$ the red vertex is a hub or the centre since $f_i=1$, and the host
degree is at most twelve. At $j$ the host degree is ten and red costs
at least one. Neither is large. On $W\cup Y'$ one vertex is the
remaining blue hub. If $\delta=0$ this leaves only one other vertex.
If $\delta=1$, the blue centre must be $j$, so its remaining hub is
the unique member of $Y'$. Of slots 7 and 8 in $W$ only 8 can then be
large. In either case at most one vertex of $W\cup Y'$ is large. At
$k$ red costs at least three against host degree nine. Being large
there would consume a spare blank, the same requirement as for a large
isolated slot. This contributes at most one more.

**Second row.** Now $k$ has a blue centre or hub and a red leaf, so
$u(k)=4$. At $i$ the blue degree is four and the red degree at least
three, giving $u(i)\le5$. When $\delta=1$, $j$ is a blue hub, so
$u(j)\le3$. The isolated slots end at 6 and there is no spare blank.
Only slot 8 and the member of $Y'$ can be large.

When $\delta=0$, slot 8 and the member of $Y'$ carry one red hub
and one red leaf. The hub cannot yield a large vertex, since slot 8
has degree eight and the member of $Y'$ also carries a blue edge.
If $j$ is large, the only possibility is a red hub and a blue leaf at
$j$. Then $i$ is the red centre and the blue centre, so slot 8 gets
the red hub and the member of $Y'$ gets the other blue hub. Neither
can be large. Thus at most one of $j$, slot 8 and the member of $Y'$
is large, with room for one large isolated slot.

**Last row.** The blue centre is at $k$ with hubs at $i,j$. All of
$W$ has only red links, and its slots 6 and 7 cannot be large.
Neither can $k$ or the isolated slots. If the red centre is $i$, then
$(u(i),u(j))=(3,4)$ and only the two members of $Y'$ can be large.
If the red centre is $j$, the values are $(6,1)$ and both members of
$Y'$ carry red hubs and blue leaves. Their residual degrees are at most
five. This proves the bound of two and completes the claim.
