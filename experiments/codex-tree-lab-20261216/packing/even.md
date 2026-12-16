# Arbitrary roots on paths through even order 20

**Computer-assisted result.** For each even $n=2m$ from 2 to 20,
every prescribed choice of one root in each of $P_1,\ldots,P_n$ has
a [rooted packing](rooted.md) in $K_n$. In fact the same $m$
Hamilton paths work for every choice, by changing their cuts and the
directions of the fragments. Together with the [odd-order proof](path-offsets.md)
this covers every order through 20.

For families with no upper limit on $n$, see the
[displacement construction](rooted-even.md) for either parity and the
[attachment construction](anchors.md) for centers.

This is a finite result, with [source](even.cpp) and no auxiliary data.
For a single list the [Python constructor](walecki.py) can be used
independently.

## 1. Pair the lengths

Let $H_i$ be the [Walecki Hamilton path](walecki.md)
$$
                 i,\ i-1,\ i+1,\ i-2,\ i+2,\ \dots,\ i-m
                 \pmod {2m}.
$$
For $0\le i<m$ they partition the edges. Increasing $i$ by $m$
just reverses the path, since offsets $z_t=(-1)^t\lceil t/2\rceil$
satisfy $z_{n-1-t}=z_t+m$ modulo $n$.

For $0\le l<m$ pair the **edge lengths** $l$ and $r=n-1-l$.
Choose an unused row $H_i$ in either direction and cut after $l$
edges. Root the two fragments at their prescribed positions measured
from their own outer endpoints. A distance $a$ from one end of
the first path allows either offset $a$ or $l-a$ from its outer
endpoint. The other path has the analogous two choices. Reject
a collision at the cut, and reject any already used root label.
Pair zero only places the spanning path. The singleton may be put at
the sole label left over, independently of the cut.

This gives a direct search. Its only state beyond the list of requests
is the set of unused rows and the set of unused root labels. The code
represents each free row by both possible starts, $i,i+m$. For two
chosen offsets $u,v$ relative to the start, it tests simultaneously all
starts $i$ where $i+u,i+v$ are both free, using cyclic bit shifts. It
then tries each such start, removing both directions of the row.

It suffices to check roots up to reversal. Each pair has
$$
 R_l=(\lfloor l/2\rfloor+1)(\lfloor r/2\rfloor+1)
$$
possible requests, numbered by the nearer-end distances $a,b$ as
$a(\lfloor r/2\rfloor+1)+b$. A **profile** contains one such digit
for each length pair. Their number is $(m!)^2$ since each positive
integer through $m$ occurs twice among the numbers of root choices
on individual paths. Direct search suffices through order 12.

## 2. Prove many profiles at once

Divide the indices $0,\ldots,m-1$ into two ordered lists $A,B$.
Choose a set of $|A|$ rows and $2|A|$ root labels. The other side
gets the complementary rows and labels. For each side compute its
**support**, the set of profiles on that side achievable using
exactly these resources. Every left profile in the first support
works with every right profile in the second. A successful placement
on each side uses disjoint edge sets and disjoint sets of root labels.

Here is the support computation. Number profiles using mixed radices
$R_l$, with the first index in the list varying fastest. For each
prefix of $d$ indices, and each choice of $d$ available rows and $2d$
available labels on that side, keep a bit set of the realizable
prefixes. The empty choice has just bit zero. To compute a nonempty
one, remove a row and two labels in all possible ways. Test both
directions of that row. For nonzero $l$, one label has to be on
each fragment, allowing either to be at the cut. Read their two
nearer-end distances. At $l=0$ either label can be the root of the
spanning path, leaving the other for the singleton. For each allowed
digit $z$, translate the smaller bit set by $z$ times the number
of possible shorter prefixes and take the union. This recurrence
is exact by deleting or restoring the last row. The program also
checks that these inverse digit tests agree with the direct solver's
local choices for every length pair, row and pair of labels.

The replay uses 128 such rectangles for the initial split. Each
profile on either side gets a 128-bit signature of its memberships.
Any shared bit proves the two profiles can be combined. The scan
can discard a whole block at once. Sort the left signatures by the
first 64 bits. At the highest bit that varies in a left block, split
both blocks by that bit. Discard the product of the two one-blocks
and count it as covered. Recurse on the left one-block with the
right zero-block, and on the left zero-block with the entire right
block. These products partition the remainder. At a small block
or constant left first word, test the signatures directly.

Another 64 rectangles use a different split. Exchange equally long
prefixes of the two lists whose radices agree position by position.
For product $D$ of these radices, exchange the two profile numbers'
remainders modulo $D$ to obtain their indices for the new split.
All pairs still unresolved go to the direct solver of §1.

For speed a fixed pseudorandom sequence proposes row and label sets,
selecting the rectangles with largest support products. This choice
has no bearing on validity. Every counted hit needs both support bits.
The direct search must succeed on every remaining profile and all
counts must sum to $(m!)^2$.

## 3. Replay

Use Clang or GCC with C++17. The full replay is single-threaded.
The order-20 run requires roughly 240 MB of memory. To check one
even order only, supply it as an argument.

```sh
c++ -std=c++17 -O3 even.cpp -o even
./even
./even 16
python3 -IB walecki.py roots 0 0 1 2 1 3 3 4
```

The Python command prints a witness with one zero-based root position
per path in increasing order. It checks the labels on every path, all
edges of the complete graph, and all the root images. Its finite tests
include 617 profiles through order eight at even orders up to reversal,
and 240 fixed-seed lists at even orders 10 through 20.

These are the replay counts for the larger orders.

| $n$ | First 64 | Next 64 | Exchanged split | Direct |
|---:|---:|---:|---:|---:|
| 14 | 25,346,835 | 53,331 | 1,081 | 353 |
| 16 | 1,624,451,381 | 1,143,361 | 90,524 | 17,134 |
| 18 | 130,812,127,292 | 748,465,355 | 111,121,172 | 10,180,581 |
| 20 | 13,164,791,624,704 | 3,130,225,966 | 241,978,442 | 25,610,888 |
