# Packing branches by exchanging edges between rounds

A research note on [Erdős problem 743](https://www.erdosproblems.com/743). The bounds below apply at **every size**, and the algorithm places the current request before seeing later ones. They concern restricted tree sequences.

For example, in $K_n$ request one tree of every order $N=n,n-1,\ldots,2$. Write $N=2t+1+\delta$, where $\delta=0$ for odd orders and $1$ for even orders. At every order, independently, choose either an ordinary star or a spider with

* $m$ arms of length four,
* $t-2m$ arms of length two,
* $\delta$ arms of length one.

**These requests always pack if $0\le m\le\lfloor(t+1)/4\rfloor$.** Without the ordinary stars, $m$ can be as large as $\lfloor(t+1)/\phi^2\rfloor$, where $\phi=(1+\sqrt5)/2$. These are two different schedules.

Three or more length-four arms already go beyond [strict removal](../chain.md). Deleting the original leaves twice leaves three branches at the center, whereas the nonleaf vertices of a strictly removable tree's core must induce a path. Below, we also allow **arbitrary branching** under a sparsity condition, and attachment of a second tree.

[Fishburn](https://doi.org/10.1002/jgt.3190070309) gives the half-complete graph approach. The idea of exchanging edges between rounds has a close precedent in [Gubanyi, Lemma 2.1](https://doi.org/10.5614/ejgta.2026.14.1.11) for spiders with arms of lengths one and two. Here exchanges operate on the [array of subdivided stars](HUBS.md), and we keep track of which future edges are still free. No claim of priority is made.

## General statement

Use $H_n$ on labels $0,\ldots,n-1$, with an edge for each pair of distinct labels summing to less than $n$. In $K_n$ the other edges form $H_{n-1}$ on the reversed labels $n-1,n-2,\ldots,1$. Thus it suffices to work separately on the two parities of orders. A choice of schedule can be made separately on each half.

Fix one half and take its requests in descending order, decreasing by two. Most of the theorem is already visible with $a=t$ in the following construction.

1. At order $N=2t+1+\delta$, take a rooted tree $F$ with $a$ edges, $0\le a\le t$. Subdivide every edge exactly once. Write $m$ for the number of vertices of **$F$** at distance at least two from the root.
2. Attach a rooted tree $B$ on $M=N-2a$ vertices by identifying the two roots. Require a placement of $B$ in $H_M$ leaving a copy of $H_{M-2}$ on labels avoiding the root. This is [strict removal](../chain.md) with the root chosen as either spare label. Allow a single vertex when $M=1$. With $a=t$, the attachment contributes just one direct leaf at even orders and nothing at odd orders.

The construction may be supplied as a witness for the current tree. Every schedule below packs any sequence meeting its conditions. In the first three schedules an **ordinary star of the entire order** can replace any request, even if the algorithm did not anticipate it.

| Schedule | Allowed $F$ | Bound on $m$ | Allowed $a$ |
|---|---|---|---|
| Branching | Any height at most $D(t)$ | $t/(240D(t))$ | $\lfloor t/2\rfloor\le a\le t$ |
| Height two | Height at most two, any multiplicities | $t/20$ | $\lfloor t/2\rfloor\le a\le t$ |
| Alternating | Arms of lengths one and two | $\max(0,\lfloor(t+1)/4\rfloor-\lceil(t-u(t))/2\rceil)$ | $u(t)\le a\le t$ |
| Golden ratio | Arms of lengths one and two, no ordinary-star replacement | $\lfloor(u(t)+1)/\phi^2\rfloor$ | $u(t)\le a\le t$ |

Fix the integer functions in advance. $D(t)\ge2$ must be nondecreasing. The cap $u(t)$ is any integer between $0$ and $t$ with $t-u(t)$ nondecreasing. For the first two rows take $u(t)=\lfloor t/2\rfloor$. For the spider examples at the start take $u(t)=t$. A choice such as $u(t)=\lfloor3t/4\rfloor$ gives both linearly many long arms and room for a large attachment.

For fixed height, the branching schedule allows linearly many vertices at depth at least two. With $D(t)=\max(2,1+\lfloor\sqrt{t/240}\rfloor)$ it allows **any shape** with $m\le\lfloor\sqrt{t/240}\rfloor-1$, since the height is at most $m+1$. No effort is made to optimize the constants in these two branching bounds.

## The triangular array

Let $n=2q+1-\delta$ be the initial order in the half and put $Q=q-\delta$. Define

$$
 c_i=i-1\quad(1\le i\le q+1),\qquad
 h_j=c_{q+1-j},\qquad
 y_s=n-s\quad(1\le s\le Q).
$$

Labels may be reassigned later. For $i\ge1$, $j\ge0$ and $i+j\le q$, place $c_i h_j$ in cell $(i,j)$. Add $c_i y_{i+j}$ when $i+j\le Q$, calling this second edge the leaf slot. Each row lists the edges from $i-1$ to all higher neighbors $i,\ldots,n-i$ exactly once. The last cell of an even-order row has no leaf slot.

After $r$ row deletions and $j$ column deletions, the surviving cells have row indices above $r$ and column indices at least $j$. The current $t$ is $Q-r-j$. For an ordinary star take all edges in the first surviving row. There are $2t+\delta$ such edges at the common center, even after the within-row exchanges described next.

### Exchanging edges

First think of $a=t$. Assign the nonroot vertices of $F$ bijectively to rows $r+1,\ldots,r+t$. The root goes to $h_j$. The vertex of row $i$ goes to the other endpoint of that row's current leaf slot, usually $y_{i+j}$. Its incident edge toward its parent is subdivided by $c_i$. For a child of the root we already have the two required edges.

For a deeper vertex in row $i$ with parent in row $b>i$, exchange the following two edges within row $i$.

| Current cell $(i,j)$ | Future leaf slot $(i,k)$ with $k=j+b-i$ |
|---|---|
| $c_i h_j$ | $c_i y_{j+b}$ |

The latter cell exists since $i+k=j+b\le Q$. After the exchange the child joins its parent through $c_i$. The vacated future leaf slot carries the old hub instead. Three conditions suffice for this to work.

1. The parent's own current leaf slot still holds the original $c_b y_{j+b}$.
2. The future slot being taken has never been exchanged.
3. Within this column the positive gaps $b-i$ are distinct.

Indeed the last condition prevents the same hub from appearing twice as a leaf in any future column. Each hub so carried lies outside the remaining centers, all future hubs and all remaining $y$ labels. The other leaf endpoints in a column are distinct $y$ labels. A later star can simply consume a row containing pending exchanges. Every exchange permutes edges within one row and all hub slots in later columns stay in place.

### Why a second tree fits

Every schedule uses parent rows $b\le r+u(t)$. A pending exchange made at an earlier stage $t'>t$ has diagonal index

$$
 s=i+k\le Q-(t'-u(t'))\le Q-(t-u(t))=r+j+u(t).
$$

Since $k\ge j$, its row index is at most $r+u(t)$. Thus no pending change touches the last rows or a $y$ label with index above $r+j+a$. This observation lets us use only the first $a$ surviving rows for $F$.

In current degree order the following list of labels induces an untouched $H_M$.

$$
 c_{r+a+1},\ldots,c_{q-j},\quad h_j,\quad
 y_Q,y_{Q-1},\ldots,y_{r+j+a+1}.
$$

All first $a$ surviving centers see this entire list. Place $B$ on it according to its witness. Give the root label the role $h_j$ for the current exchanges. If $M\ge3$, give the other spare label the role $y_{r+j+a+1}$. Assign the supplied copy of $H_{M-2}$ in degree order to the remaining positions of the list. These are exactly the positions for the next column after deleting $h_j$ and that one $y$ label. For $M=2$, give the other label to $c_{q-j}$ and use the single edge. For $M=1$ only the root remains.

This rearrangement changes no pending edge. On the first $a$ rows it merely permutes an intact set of endpoints. After taking the desired edges for $F$ and $B$, the remaining edges are again exactly the smaller array with the recorded exchanges. Subsequent ordinary-star deletions also preserve the description. This proves the construction whenever the three exchange conditions can be maintained.

## Scheduling spiders

For an arm of length two in $F$, call the two nonroot rows $b$ (parent) and $i$ (tip). Use unused rows for one-edge arms.

**Alternating schedule.** Measure positions backward from $Q-j$, writing $p=Q-j-b$. For every $p\equiv j\pmod2$ with $p\ge t-u(t)$, set

$$
 g=2\lfloor p/2\rfloor+1,\qquad b=Q-j-p,\qquad i=b-g.
$$

Keep only $p+g<t$. Tips and parents have opposite position parities, the tips are distinct and the gaps $g$ are distinct. In column $k=j+g$ the target slot is at position $Q-k-i=p$, of parity opposite to $k$. It cannot be a parent there. A slot in that column and position can have been targeted only by column $k-g$ since $g$ is fixed by $p$. These facts are unaffected by intervening row deletions. Without the lower cutoff on $p$ there are $\lfloor(t+2-(j\bmod2))/4\rfloor$ pairs. The cutoff loses at most $\lceil(t-u(t))/2\rceil$ pairs.

**Golden-ratio schedule.** Here $r=0$ throughout. Use fixed disjoint pairs of rows, with distinct positive differences, whenever both rows are at most $u(t)$. No parent row can receive an exchange. For any tip row $i$ its unique gap determines the source column of any exchange into a specified slot in row $i$. Thus all three conditions hold. Use the Wythoff pairs

$$
 i_s=\lfloor\phi s\rfloor,\qquad b_s=\lfloor\phi^2s\rfloor,\qquad s\ge1.
$$

The gap is $s$. The counts of the two lists up to an integer $v$ are $\lfloor(v+1)/\phi\rfloor$ and $\lfloor(v+1)/\phi^2\rfloor$. Their sum is $v$ by irrationality and $1/\phi+1/\phi^2=1$. Taking differences proves disjointness. Counting $b_s\le u(t)$ gives the claimed capacity.

### Two limits of these methods

The golden-ratio density is best possible for a **fixed infinite set of disjoint pairs with distinct positive gaps**. Write $A(v)$ for the number with $b\le v$. Index the pairs by increasing $b$. For $0<d<\liminf A(v)/v$ we have $b_s\le s/d+O(1)$. The $s$th smallest positive integer outside the $b$ list is at least $s/(1-d)-O(1)$. All tips lie outside that list. Distinct gaps therefore give

$$
 \frac{l(l+1)}2\le\sum_{s=1}^l(b_s-i_s)
 \le\frac{l^2}2\left(\frac1d-\frac1{1-d}\right)+O(l).
$$

Letting $l$ grow gives $d\le(3-\sqrt5)/2=1/\phi^2$.

Even with pairs chosen afresh, the three exchange conditions cannot handle $\lfloor t/2\rfloor$ long arms at each stage of a four-column array. Use $a=t$ throughout and index leaf slots by stage and backward position. Each switch of gap $g$ requires two distinct free slots $(t,p)$ and $(t-g,p)$, the parent and its exchange target. A tip's current leaf may already have been exchanged.

* Stage 2 forces $(2,0),(1,0)$.
* Stage 3 must use the last free lower slot $(2,1)$ and hence also $(3,1)$.
* Stage 4 needs two lower slots. Only $(3,0),(3,2)$ remain, both requiring gap one.

The first two choices do work for three columns. This obstruction is to the specified exchanges alone.

## Scheduling arbitrary branches

Define $L_s$ as the number of earlier exchanges made on diagonal $s=i+k$. Counting even the slots already consumed is harmless. Once a parent row $b$ is fixed, at most $L_{j+b}$ tip or child indices are forbidden by earlier use of the target slot. Each gap already used in the current column forbids at most one more index.

### Height two

Write $B_0=t/20$ and suppose $1\le m\le B_0$. Choose distinct parent rows and tip rows in the following ranges.

$$
 3t/8<b-r\le t/2,\qquad 0<i-r\le 3t/10 .
$$

A current parent cannot have been an earlier target. Such an exchange from stage $t'>t$ would imply both $b-r\le3t'/10$ by the tip range and $j+b\le Q-t'/2$ by the earlier parent range. Hence $b-r\le\min(3t'/10,t-t'/2)\le3t/8$.

A diagonal $j+b>Q-5t/8$ can only have received exchanges at $t<t'<5t/4$. The sum of all loads on these diagonals is at most

$$
 \sum_{t<t'<5t/4} \frac{t'}{20}
 \le \frac9{32}tB_0.
$$

Indeed the greatest integer below $5t/4$ is at most $(5t-1)/4$, and summing the arithmetic progression gives the inequality. Discard parent rows with load greater than $4B_0$. At most $9t/128$ are discarded from more than $t/8-1$ rows. Since $7/128>1/20$, at least $\lfloor B_0\rfloor$ remain. Assign any of these distinct rows to the depth-one vertices with children.

For each tip in turn avoid previously chosen tips, previously used gaps, and previously targeted slots. Together these exclude at most $2(m-1)+\lfloor4B_0\rfloor$ choices out of $\lfloor6B_0\rfloor$. This leaves a legal tip. All other rows can be assigned to children of the root without descendants. If $m=0$ the same last step suffices by itself.

### Arbitrary height

Let $D=D(t)$ and $B_0=t/(240D)$, assuming $1\le m\le B_0$. Call all vertices at depths at least two active, together with their nonroot ancestors. There are at most $m$ active vertices at each depth. In particular each active depth-one vertex has a different child.

Use rows $r<i\le r+\lfloor t/2\rfloor$ for active vertices. Require $i-j$ modulo three to equal the depth modulo two, thus alternating residues 0 and 1. When a child and parent have opposite residues, their target satisfies

$$
 i-k=2(i-j)-(b-j)\equiv2\pmod3 .
$$

An active parent can never be the target of a previous exchange.

For the eligible rows $b$ we have $j+b>Q-t$. All earlier exchanges on those diagonals have $t<t'<2t$ by the bound $s\le Q-t'/2$. Since $D(t')\ge D$, the total load is at most

$$
 \sum_{t<t'<2t}\frac{t'}{240D}
 =\frac{3(t-1)B_0}{2}<\frac{3tB_0}{2}.
$$

Discard a row if $L_{j+b}>18B_0$, losing fewer than $t/12$ rows. Split the original range into $\lfloor t/6\rfloor$ consecutive disjoint triples and a possible remainder. Discard triples containing a lost row. At least $\lfloor t/12\rfloor$ intact triples remain.

Allocate $\lfloor20B_0\rfloor$ triples to each depth $1,\ldots,D$, taking the largest triples for depth one and working downward. This fits since $D\lfloor20B_0\rfloor\le t/12$. Each triple offers one row of the prescribed residue. Assign active vertices in increasing depth. A child must avoid at most

$$
 (m-1)+(m-1)+\lfloor18B_0\rfloor
$$

rows, accounting for occupied rows in its block, gaps already used in this column and earlier use of target slots. This is less than the number of offered rows. For depth one only occupied rows matter. Parent rows exceed their children's rows by construction. Fill unused rows with the remaining ordinary arms.

The square-root scale for unrestricted depth has a reason in this particular algorithm. A path descending through $m$ exchanges needs strictly decreasing row indices with distinct positive differences. Thus $m(m+1)/2\le a-1$. Different constructions can handle much longer paths.

## Direct checks

Run `python3 -IBO exchange.py` with Python 3.9 or newer. The [standalone script](exchange.py) checks the given tree in its original vertex labels, tests the strict tail and its residual separately, and marks each physical edge against the inequality defining $H_n$. Repetition and incorrect totals are rejected.

* For largest orders 2 through 15 it tries every word under the two introductory spider bounds, 511 words for the golden ratio and 2,756 for alternating pairs.
* For $H_{360}$ and $H_{361}$ it replays the height-two schedule and both spider schedules with varying attachments, consuming 32,400 and 32,580 edges respectively in each run.
* For $H_{4608}$ it exercises the branching schedule with $D=3$ before finishing with stars, consuming 5,308,416 edges.
* Nine damaged or out-of-scope inputs must be rejected. A small independent enumeration checks the three- versus four-column obstruction.

These finite checks test implementations of the formulas. The all-size guarantees follow from the arguments above.
