# Three nonleaves in the spanning tree

**Finite result for review.** Take any one tree of each order from 1 to 19. If the spanning tree has at most three nonleaf vertices, the list packs into $K_{19}$. There are **73** possible spanning shapes here. The [strict removal test](../../codex-tree-lab-20261216/packing/chain.md) handles 54 of them. For the other 19 we trade edges with the smaller trees, using both parities.

When there are three nonleaves they form a path. Give its ends $a,b$ leaves, with $1\le a\le b$, and give the middle $m-1$ leaves. Thus

$$
a+b+m=17,\qquad m\ge1.
$$

There are 64 triples, eight double stars and one star. A tree of diameter four may have many more than three nonleaves. The argument here allows just two branches off the middle, apart from its direct leaves.

| $m$ | Values of $a$ beyond strict removal | Method |
|---:|---|---|
| 1 | 2 through 8 | Count the neighbors of leaves |
| 2 | 3 through 7 | Count internal edges |
| 3 | 4, 5, 6, 7 | The last value needs an extra choice of leaves |
| 4 | 5, 6 | The last value needs that same choice |
| 5 | 6 | Use rows in both parity hosts |

## The starting packing

On labels 1 through 18, pack the even orders on edges with sum at least 19 and the odd orders on edges with sum below 19. The [order-18 certificate](../../../certificates/erdos-743-parity/README.md) gives this for arbitrary requests. Indeed the map $i\mapsto18-i$ on the even side gives $H_{18}$, and subtracting one on labels 1 through 17 gives $H_{17}$. Here $H_k$ uses distinct labels from 0 through $k-1$ with sum below $k$. Order 1 has no edges and we omit it.

**The 54 strict cases.** For a star take the list $(17)$, for a double star take its two leaf counts, and for a triple with $a\le m$ take $(a,b,m)$. Here is the placement from the [composition construction](../../codex-tree-lab-20261216/packing/chain.md#why-every-composition-works). For every partial sum $s$, including 0 and 17, write

$$
i(s)=s+\mathbf 1_{2s>17}.
$$

Map each listed label except the last to the next by $f$, fixing all other labels of $0,\ldots,18$. The preimages of 1 through 17 are unique. Put the odd packing on those preimages and leave the even packing unchanged. This is legal since $f(i)\ge i$.

The remaining edges join $i,j$ with $i+j<19\le f(i)+f(j)$. Write $J_i=\deg_{H_{19}}(i)-1$. The old odd edges at $i$ now have degree $J_{f(i)}$, as the preimages of 18 are isolated. Since $J_{i(s)}=17-s$, the moved labels have degrees one greater than the corresponding parts in the remaining graph. All other labels have degree one, and no two of them are adjacent there. For two parts the two moved labels are joined. For three parts the last moved label $i(a+b)$ is joined to both 0 and $i(a)$ because $2a+b\le17$, while $0,i(a)$ are not joined. This gives precisely the requested tree. The [two-ended test](../../codex-tree-lab-20261216/packing/chain.md#two-consequences) gives $a\le m$ as the exact strict criterion for the triple. Only the sufficient direction is needed here.

## Make the middle vertex first

Return to the original packing on 1 through 18. Call its trees **donors** and color each edge by its owner. A label occurs in a donor if it has positive degree there. Let $p(v)$ count these occurrences. At each label the positive degrees form an integer partition of 17, and

$$
\sum_v p(v)=2+3+\cdots+18=170.
$$

Add label 0 and its full star. The following exchange works for any starting packing of $K_{18}$.

1. At a label $u$ choose a set of donors whose degrees at $u$ sum to $m$. We call this a bundle. In those donors replace $u$ by 0. This is injective since 0 was absent. The donors take $m$ spokes, and their former edges at $u$ go to our tree. Their other endpoints are distinct. Choose one as $v$ and call the remaining $m-1$ endpoints $s$. We now have the path $0,u,v$ and all the intended leaves at $u$.
2. Make one group per donor. For each $s$ join the donor colors of $0s,vs$, taking equivalence classes. A group's weight counts its edges from $v$ to the remaining simple leaves at 0.
3. Select groups of total weight $a$. Transpose 0 and $v$ in every donor of those groups. For each $s$ the two donor edges exchange colors or stay put. The edge $0v$ is fixed as an unordered pair. Both $0u,vu$ stay in our tree. For each simple leaf $t$ at 0, a selected donor owning $vt$ takes $0t$ and gives $vt$ to our tree. Thus the endpoints $v,0$ of our path get $a,b$ leaves respectively.

We say $u$ **supplies** the edge $uv$ when a bundle at $u$ includes it. We call $v$ the **receiver**. The direction matters and we may try either direction.

**How to count the weights.** Start with the original degrees at $v$, one per donor, allowing zeros. Let $c$ own $uv$. Subtract 1 from the weight of $c$ for the edge that becomes $0v$. For each $s$, subtract 1 from the group owning $vs$ and join that group to the group of the original owner of $us$. The edge $vs$ is unchanged by step 1, while $us$ has become $0s$. Keep even the zero groups until all joins are made.

Each subtraction and its join together lose at most one positive group. If the subtraction empties a group, the union costs nothing further. Each such step also reduces the number of weights equal to 1 by at most one. The final total and positive length $L$ therefore satisfy

$$
S=17-m,\qquad L\ge p(v)-m.
$$

If $\deg_c(v)\ge2$, the first subtraction costs no positive group, giving $L\ge p(v)-m+1$.

**Example.** Let every donor be a path. In each parity host take the edges of $H_k$ whose sums are $k-2$ or $k-1$ as the path of order $k$, continuing in the remaining $H_{k-2}$. For $(a,b,m)=(7,7,3)$ take $u=1,v=2$ and the donors of orders 3 and 18. Their edges at 1 go to 2, 3 and 18. The join at 3 links orders 3 and 5. The join at 18 stays within order 18. Select orders 3, 5, 7, 9 and 11, which have combined remaining weight $0+1+2+2+2=7$. This produces two groups of seven leaves, with leaves 3 and 18 at the middle.

## A middle vertex with no leaves

Suppose $m=1$. A leaf $u$ next to $v$ in any donor of order at least 3 supplies the required edge. We show that some such choice works for each $2\le a\le8$.

For a degree list $P$ at $v$, let $F$ consist of the distinct values $d\ge2$ in $P$ such that decrementing one copy of $d$ leaves no subset sum $a$. Put

$$
z(v)=\#\{i:P_i\in F\}
      -\sum_{i:P_i\notin F}\max(0,P_i-2).
$$

In $z$ we count multiplicities. The following table comes from the 297 integer partitions of 17. For each part at least two, decrease it by one and compute the subset sums by starting with $\{0\}$ and adjoining the translate by each new part. Record a failing part in $F$ and then take the maximum shown, over nonempty $F$. The [checker](check.py) implements this in `check_one`.

| $a$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lists with nonempty $F$ | 63 | 77 | 62 | 88 | 64 | 83 | 105 |
| Maximum of $p(v)+z(v)+\#(F\setminus\{2,3,4,10\})$ | 9 | 9 | 9 | 9 | 9 | 9 | 9 |

Assume failure and let $V$ be the set of labels adjacent to leaves in donors of order at least 3. Put $t=\#V$. Every such adjacency at $v$ requires the corresponding degree to be in $F$. In particular the table applies on $V$.

In any nonstar donor let $A$ be the vertices adjacent to leaves. Each of these has a nonleaf neighbor, so the leaf count is at most $\sum_{v\in A}(\deg(v)-1)$. It is also $2+\sum_v\max(0,\deg(v)-2)$. Thus

$$
\#A-\sum_{v\notin A}\max(0,\deg(v)-2)\ge2.
$$

This donor contributes at least that much to $\sum_V z$. Each member of $A$ contributes 1. For the others, including only labels in $V$ and counting any further occurrences in $F$ can only improve the bound. A star of order at least 3 contributes at least 1. The order-two donor contributes zero.

Each star degree occurs in at most one star since their orders differ. Thus the number of stars among orders 3 to 18 is at most $4+\sum_V\#(F\setminus\{2,3,4,10\})$. Combining with the maximum in the table gives

$$
\sum_V p+32\le9t+4.
$$

On the other hand $\sum_V p$ equals $\binom t2$ plus the total number of components of the forests induced on the occurring labels of $V$ in each donor. At least 16 donors meet $V$. Thus $\binom t2+44\le9t$, forcing $8\le t\le11$.

At least seven labels lie outside $V$. Edges between them occur in at least two donors of order at least 3, since a single forest and the order-two edge cannot cover their clique. Each such donor contributes at least two components on $V$. Indeed, in a nontrivial component outside $V$, each terminal vertex must have another neighbor in $V$, since it cannot be a donor leaf next to a label outside $V$. The two attachments lie in distinct components on $V$ by acyclicity. This adds at least two units to the previous lower bound, giving the impossible $\binom t2+46\le9t$.

## Supply and reception for larger bundles

Take $2\le m\le5$ and put $W=\{v:p(v)\ge9\}$, $w=\#W$. We have

$$
\sum_W p\ge170-8(18-w)=26+8w,\qquad w\ge3
$$

since $p(v)\le17$.

**Supply.** At a label in $W$ we can include any chosen occurrence of degree $d\le m$ in a bundle of total $m$ except when $d=1$, $m$ is even and the list is $(1,2^8)$. Throughout the tables an exponent denotes repetition.

Indeed the remaining list has length $L\ge8$ and sum $17-d\le16$. If the entries are sorted and the first gap occurs at entry $i$, that entry exceeds the preceding sum by at least two. The full sum is at least $L+i(L+1-i)$ by the [interval argument](../double.md#a-short-subset-sum-test). Hence a gap needs sum 16 and length eight. If the first entry exceeds 1, all entries are 2. Otherwise the only possible gap is at the last entry, after reaching at least 7. We only need $m-d\le4$.

**Reception.** The next table lists all positive partitions of $17-m$ of length at least $p_0-m$ missing the sum $a$. The checker enumerates these partitions directly. We apply the table to receivers with $p(v)\ge p_0$.

| $m$ | $a$ | $p_0$ | Failing lists |
|---:|---|---:|---|
| 2 | 3 through 6 | 9 | none |
| 2 | 7 | 9 | $(1^6,9)$ |
| 3 | 4 | 9 | none |
| 3 | 5 | 9 | $(2^7)$, $(2^5,4)$ |
| 3 | 6 | 9 | $(1^5,9)$ |
| 4 | 5 | 9 | $(1^4,9)$, $(1,3^4)$ |
| 3 | 7 | 10 | $(1^6,8)$, $(2^7)$ |
| 4 | 6 | 10 | $(1^5,8)$ |
| 5 | 6 | 11 | $(1^5,7)$ |

Except for the row $(m,a)=(3,5)$, every failure has the minimum allowed length. Consequently failure requires both $p(v)=p_0$ and $\deg_c(v)=1$. It also requires at least two original leaf occurrences at $v$. This is automatic when $p_0\ge10$ as the degrees sum to 17. At $p_0=9$ the only original list with one leaf is $(1,2^8)$. After removal of that 1, every further step has to lose a group to attain minimum length. Starting with parts at least 2, each such step must merge two positive groups and leaves all parts at least 2. But the failing lists at threshold 9 outside $(3,5)$ all contain a 1.

### Too many internal edges

First consider the rows of threshold 9, leaving $(3,5)$ aside. Suppose every exchange fails. On an edge $uv$ inside $W$, if $u$ can supply it, $v$ has degree 1 there with another leaf occurrence elsewhere. The supply observation therefore lets $v$ supply the edge back. Failure in reverse requires $u$ to be a leaf there too. Only the order-two donor can have both endpoints leaves.

No label with list $(1,2^8)$ can now occur in $W$. It has at least two neighbors in $W$, and on at least one such edge it has degree two and can supply it. This would force that edge into the order-two donor. The supply observation now forces both endpoint degrees above $m$ on every edge within $W$ except possibly the order-two edge.

This is impossible even with both degrees just required to be at least three. The contributing edges in each donor form a forest, so the $\binom w2-1$ or more edges require at least $\binom w2$ vertex occurrences of degree at least three, counting an extra vertex in at least one nonempty forest. Their excess above degree one gives

$$
2\binom w2\le17w-\sum_Wp\le9w-26.
$$

But $w^2-10w+26=(w-5)^2+1>0$.

### The exception with five leaves at one end

For $(m,a)=(3,5)$ neither failing list has a singleton. An original list with $p\ge9$ and a degree at least 4 has at least three singletons, by summing the other degrees. A first subtraction from a degree at least two does not decrease their number. The two subsequent operations can remove at most two. Thus for such a list failure still requires $\deg_c=1$.

At $p\ge10$, failure is possible only with $(1^3,2^7)$ and $\deg_c=1$. Indeed length requires $p=10$ and that first subtraction to empty its group. There must be at least three original singletons and we can remove at most three, forcing the stated list.

If every label with $p\ge10$ had this exceptional profile, at least eight such labels would be needed to reach 170 incidences. Pick one and take an edge to another such label where the first has degree two. There are only three leaf occurrences to avoid. The other can supply it, so the first succeeds.

Otherwise there is a label with $p\ge10$ that always succeeds as receiver. On every edge from it to another label in $W$, that other label must have degree at least four or could supply it. Our label must have degree at least four there as well, since otherwise it could supply the edge in reverse to a receiver of degree at least four. Thus every label in $W$ has a degree at least four somewhere. The two-way argument and the same forest contradiction apply.

## Two nearly balanced cases

Take $(m,a)=(3,7)$ or $(4,6)$. Put $B=\{v:p(v)\ge10\}$, $h=\#B$ and $t=\#\{v:p(v)\le8\}$. Counting all 170 incidences gives

$$
\sum_Bp\ge9h+8+t.
$$

Assume failure. By the threshold-10 rows and the two-way argument, all edges inside $B$ have degrees above $m$ at both ends except possibly the order-two edge. If that edge lies inside $B$, both its endpoints have $p=10$.

**Claim.** Every label satisfies $p\le10+t$.

Fix $z$ with $p(z)\ge11$. It always succeeds as receiver. On each edge to another member of $W$ that neighbor must have degree at least $m+1$, or could supply it. Consider a donor of order at most eight containing $z$ but no neighbor of $z$ outside $W$. If $z$ had two neighbors, both would have degree at least four. In a tree their two branches at $z$ then have at least four vertices each, too many. So $z$ is a leaf in this donor, whose color we call $c$. Its neighbor $v$ has degree between $m+1$ and 7.

Use $z$ as middle, with $v$ receiving. There are at least five leaf occurrences at $z$, since its positive degrees sum to 17. Use $c$ and choose the other $m-1$ edges from distinct further leaf occurrences at $z$. We specify one color to avoid below.

At $v$ the first subtraction leaves at least nine positive weights of sum 16. Their total excess over 1 is at most seven. Color $c$ has positive excess and weight at most six. If any other color $d$ has positive excess, avoid donor $d$ when choosing the supplementary leaves. This is possible since at most three further leaves are needed.

Each additional join points from the original color of $vs$ to the original color of $zs$. Its head is the chosen supplementary donor. These heads are distinct and avoid $c$ and any reserved $d$. Two vertices of indegree zero cannot be in the same weak component of this directed graph. A connected component on $k$ vertices needs at least $k-1$ arrows, while two such vertices would allow at most $k-2$. Hence the groups of $c$ and $d$ remain separate.

After paying one unit and joining two groups the new positive excess is at most the sum of their previous positive excesses, including when a group was empty. A subtraction within one group also cannot increase excess. Thus no final group reaches weight eight. If $c$ was the sole source of excess this follows from its initial weight. Otherwise the positive excesses of $c$ and $d$ belong to different components, leaving at most six units of initial excess in any one component.

Here are all missing-sum lists at the lower threshold 9.

| $m$ | $a$ | Failing lists |
|---:|---:|---|
| 3 | 7 | $(1^6,8)$, $(1^5,9)$, $(1^4,2,8)$, $(2^7)$, $(2^5,4)$ |
| 4 | 6 | $(1^5,8)$, $(1^4,9)$, $(1^3,2,8)$ |

The two all-even lists are impossible as well. For $m=3$ we started with $\deg_c(v)\ge4$, giving at least three singletons, and after the first subtraction only two operations could remove them. This proves success, a contradiction. Every donor of order at most eight containing $z$ must therefore use an edge to a label outside $W$. These neighbors are distinct, giving at most $t$ such donors. Only ten larger orders remain, proving the claim.

**Finish the count.** We have $h\ge1$ by the total of 170. For $h=1$ the claim already contradicts $\sum_Bp\ge9h+8+t$. Otherwise let $\epsilon$ indicate whether the order-two edge is inside $B$. Set

$$
q=\binom h2-\epsilon.
$$

These $q$ other edges require at least $\lceil q/(h-1)\rceil$ nonempty donor forests and thus at least $q+\lceil q/(h-1)\rceil$ vertex occurrences with excess at least three over degree one. Comparing this with $17h-\sum_Bp$ gives the first inequality below. The claim, using the two fixed counts of 10 when $\epsilon=1$, gives the second.

$$
t\le8h-8-3\left(q+\left\lceil q/(h-1)\right\rceil\right),
\qquad (h-1-2\epsilon)t\ge8-h.
$$

For $h=2,3,4$ the upper bounds are $2,1,0$ if $\epsilon=0$ and $8,7,3$ if $\epsilon=1$. None satisfies the second inequality. For $5\le h\le18$ the upper bounds are negative.

## The last case uses both parity hosts

Here $(a,b,m)=(6,6,5)$. Return to the original parity packing. Consider either choice in this table. A row at $i$ consists of the edges of the chosen parity incident to $i$.

| Donors | Label $j$ | Rows $i$ | Row degrees in order |
|---|---:|---|---|
| Even | 12 | 7 through 11 | 7, 8, 9, 9, 10 |
| Odd | 6 | 7 through 12 | 10, 9, 8, 8, 7, 6 |

In that parity $j$ has degree eleven. Replace $j$ by 0 in every donor of this parity and trade the eleven spokes. The spanning tree is now a double star with degrees 12 at $j$ and 7 at 0. In every indicated row the old edge $ij$ is present and all other neighbors of $i$ in this parity also were neighbors of $j$. These facts follow from the sum rule for the two hosts.

Mark the owner of $ij$. It now owns $i0$. Take either five degree units at $i$ including the marked color or six avoiding it, always taking whole colors of this parity. Replace $i$ by $j$ in those donors. They all avoid $j$ after the first replacement, and the required spokes at $j$ are available. In the first case the central edge $j0$ becomes $i0$, giving middle $i$ of degree six. In the second $j$ remains the middle with degree six. Both endpoints have degree seven.

Suppose neither trade works. For each row degree $D$ and each possible marked degree $d$, partition $D-d$. Reject the list if its subset sums include 6 or $5-d$. The maximum remaining lengths **including** the marked color are

| $D$ | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|
| Maximum | 3 | 3 | 3 | 4 | 5 |

Adding the two parity bounds gives $p(7),\ldots,p(11)$ at most $8,7,7,7,8$ respectively. We have $p(1),p(18)\le9$ from the parity hosts. Also $p\le14$ everywhere, using the odd test at label 12 and bounding each untested parity by both its degree and its donor count, nine even or eight odd. This yields

$$
\sum_v\min(p(v),10)\le165.
$$

Assume also that the middle-vertex exchange fails on the original packing. Put $U=\{v:p(v)\ge11\}$. By the threshold-11 row of the reception table and the two-way argument, each edge inside $U$ except the order-two edge has both degrees at least six. That exceptional edge can occur here only between two labels of $p=11$.

Four labels in $U$ would require at least seven occurrences of degree six or greater, since five or more edges require at least two forests. That costs at least 35 units of excess, more than the four labels' budget of $4(17-11)=24$. Three labels require the order-two exception or else five occurrences cost at least 25 against a budget of 18. With that exception the three counts are at most $11,11,12$, since a degree of at least six consumes at least five excess units. With two labels both counts are at most 12. With one the bound is 14. Thus

$$
\sum_v\max(0,p(v)-10)\le4.
$$

The two inequalities give at most 169 donor occurrences, contradicting 170. This completes the last case.

## Replay and limits

From the repository root run these commands with Python 3.9 or later. The lower certificate also requires a C++17 compiler.

~~~sh
python3 -IB certificates/erdos-743-parity/verify.py --through-18
python3 -IB experiments/codex-nineteen-20261216/three/check.py
~~~

The first command supplies the starting parity packing theorem. The [local check](check.py) verifies every short partition table, the supply exceptions, the numerical bounds and 7,932 choices of a receiver list and initial part across the main reception table. The latter check allows every subsequent arithmetic subtraction and join, including combinations that cannot come from real donors.

For examples it constructs three starting packings using stars, paths and a mixture. It verifies 162 strict placements, 57 middle-vertex trades and 56 parity-row trades, checking all 171 edges, tree connectivity, donor shapes and the requested spanning profile. Add `--show` to see the labels and donor orders used. Negative controls change the target, remove an edge, repeat an edge and substitute different donor shapes.

The examples illustrate the construction. The arguments about arbitrary donor packings, the graph of joins and the incidence counts are mathematical proofs for review. The script does not formally verify those arguments. These trades can cross the parity division, so this result alone does not certify additional removals inside $H_{19}$.
