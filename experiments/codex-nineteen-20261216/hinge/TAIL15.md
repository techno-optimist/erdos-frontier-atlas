# Three opening trees end the online game at 15

In the descending odd-order online game the opponent requests a tree
of each order, from the largest down to 3. Place each copy before
seeing the next request. Vertices may be reused, edges may not. The
host is a finite simple graph with exactly as many edges as the trees
use in total, with any number of isolated vertices allowed.

**The largest possible first order is 13.** There are
[44 winning types at order 13](TAIL13.md). At order 15, on any
56-edge graph, the opponent can win even if the opening tree is
restricted to this three-element menu.

| Opening | Description |
| --- | --- |
| S | A vertex with 14 leaves |
| U | A vertex with seven arms, each a path of two edges |
| D | Two hubs at distance two, each also bearing six leaves |

The later requests are unrestricted. Each pair of these three
openings **can** be handled with all later requests still free,
using a different host for each pair. This proves the displayed menu
is inclusion-minimal. It does not compare against every other menu.

For any higher odd order the opponent can begin with stars down
through order 17. If those have all been placed, 56 edges remain,
and the same three choices at order 15 apply. In particular a
single residual graph for orders 15,13,...,3 cannot accommodate
all future requests online. The argument permits different graphs
for different known lists, and leaves the offline packing problem open.

[Try all six placements](three/index.html) in the offline explorer. A [second enumeration](AUDIT.md) checks the input tables.

[Pairing the star with any other tree](PAIRS15.md) shows the three choices are the minimum for a defeating menu containing the star. A [separate construction](DOUBLE15.md) pairs D with any tree of maximum degree at most three. [Requiring the star and all 23 subdivided openings](SUBDIVIDED15.md) gives a census of 34 possible hosts.

## The input from order 13

We use the [order-13 classification](TAIL13.md). Each winning
42-edge graph has six centers forming a clique. Their degrees are
12,11,10,9,8,7 in order. The other vertices, called lows, are
independent. A low has mask $m$ on the six centers with weights
1,2,4,8,16,32 in that order. Omit masks zero unless noted.
The [key list](keys13.txt) gives the following facts.

* There are nine or ten live lows, exactly one with mask 63.
* Of the six masks 63, 62, 60, 56, 48, 32, only 63 occurs.
* A short calculation with pairs of keys appears below.

[tail15.py](tail15.py) checks these table facts and the three
examples at the end. The deductions in between are by hand.

## S and U force a clique on eight high vertices

Suppose some graph can answer S, U and D, each time leaving a
winning order-13 graph. Its maximum degree is at most $7+12=19$
by the answer to U. Let A be the center of the copy of S. In the
remainder after S, A has degree at most five. Thus it lies outside
the six centers of that remainder, which we call B through G in
decreasing degree order. Together A through G cover every edge of
the original graph.

The seven outer edges of U are disjoint. A cover of size at most
seven must hit each, leaving no room for the central vertex of U.
Hence exactly the seven middle vertices of the arms form the cover.
It follows that A through G are exactly those middle vertices
in the answer to U. In particular A loses two edges in that answer,
so its original degree is at most $2+12=14$. The answer to S
therefore uses every edge at A. No assumption about an opening path
is needed here.

In order A through G, the numbers of edges to later centers and
lows combined are now 14,12,10,8,6,4,2. The copy of U removes
two low edges from each row and no center edges. Consequently
the remainder peels with centers A through F and G is now a low.
These really are the successive centers, since each row of size
$2r$ at its turn has all later degrees strictly below $2r$.

B through G form a clique after S, and A through F form one after
U. If AG were missing, G would have mask 62 after U, impossible.
So A through G form a clique. The center of U is a low L adjacent
to all seven. There is only one such vertex, since after S there is
just one low adjacent to B through G. Thus

```text
high vertex    A   B   C   D   E   F   G   L
degree        14  13  12  11  10   9   8   7
```

These eight form a clique. Call every other vertex ordinary.
The ordinary vertices are independent, have degree at most six
and have neighbors only among A through G.

## Where can the two hubs of D go?

Write $J$ for the six centers after D. Each originally had degree
at least seven, so $J$ is a subset of the eight high vertices.
The two high vertices outside $J$ were adjacent, and their edge
must be used by D because lows of the remainder are independent.
Each edge of D has exactly one hub as an end. Write $z$ for that
outside hub. Both hubs have degree seven in D and are high, so the
other hub lies in $J$. It must have original degree at least
$7+7=14$. Hence it is A, which becomes the last center after D.

The nonhub high vertex outside $J$ must be L. Indeed, any of B
through G has a neighbor outside the eight-vertex clique, since
its degree is at least eight. The edge to such a neighbor would
join two vertices outside $J$ and therefore be used by D. Neither
end could be a hub, a contradiction.

It remains to locate $z$ among B through G. Each of the five
other centers in $J$ keeps its edge to A and so cannot be the
middle vertex between the two hubs. It loses at most one edge,
necessarily to $z$ if it loses one. Their distinct original degrees
cannot reverse order under such losses and cannot tie in the
remainder. To obtain degrees 12 through 8, all those **before**
$z$ must lose one, and all those **after** $z$ must lose none.
The surviving neighbors of $z$ are A and the centers after $z$.

| $z$ | B | C | D | E | F | G |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Its mask on $J$ | 63 | 62 | 60 | 56 | 48 | 32 |

Only 63 occurs. Thus the two hubs are A and B, and the centers
of the remainder in order are C,D,E,F,G,A. If L were a leaf
of D, it would lose only its edge to B and would also have mask
63. Hence L is the middle vertex. It becomes a low of mask 31.

## One possible pair of keys, then a contradiction

After D, A keeps the five edges to C through G and the edge to B.
It keeps exactly one more edge, to an ordinary vertex $w$. Let $Q$
be the multiset of low masks after S on B through G. To recover the
low masks after D from $Q$, do the following.

1. Remove the unique 63 for L. Allow an extra zero in case $w$ is a
   private neighbor of A.
2. The B bit disappears from every ordinary mask since B and all
   ordinary vertices are now outside $J$. Shift each mask down one
   bit, retaining C through G. Add 32 to the result for $w$ alone.
3. Drop zeros and add 31 and 63 for L and B.

Trying the 44 choices of $Q$ and each possible $w$ leaves exactly
one combination with output in the key list, up to identical lows.

```text
after S     1  2  5  7  15  26  31  33  63
w           the vertex of mask 31
after D     1  2  3  7  13  16  31  47  63
```

A has eight neighbors outside the seven original centers. Two
are L and $w$. Its other six are leaves on A in D. None can be a
neighbor of B since the B edge to an ordinary vertex must be used
by D too. Among the old lows, only masks 2 and 26 are available.
So there are $p\ge4$ private neighbors of A, and when $p=4$
both 2 and 26 must be adjacent to A.

Return to U. Start with $9+p$ lows, lose L and gain G. Other
lows can vanish only if they were leaves, at most one per arm.
At most one private neighbor of A vanishes. Among the old lows
only masks 1 and 2 could vanish, and 2 cannot vanish if it is
adjacent to A. Thus for $p=4$ at least $9+4-2=11$ live lows
remain. For $p\ge5$ at least $9+5-3=11$ remain. Both contradict
the maximum of ten. This proves the obstruction.

## Each pair really is possible

Here a list of masks specifies an independent set beside a clique
on the named centers in order. A mask also names the corresponding
vertex. The checker subtracts both indicated openings from each host,
reconstructs the two remaining graphs and checks both keys.

**S and U.** Use A through G and masks
$127,3,7,10,15,30,33,63,85,1$ with weights through 64.
Place S at A. For U take center 127, middle vertices A through G,
and outer vertices $1,3,15,10,63,33,85$ respectively.

**S and D.** Start with B through G and the displayed masks after
S. Add A adjacent to B through G, masks 63,2,26,31 and four new
leaves. Place S at A. For D take A and B as hubs, with 63 between
them. A takes 2,26 and the four new leaves. B takes 1,5,7,15,31,33.

**U and D.** Start with A through F and masks
$1,1,3,6,15,19,28,47,63$. Call the two first vertices $1a,1b$ and
the last L. Add two fresh vertices $x,t$ and the edges of U given
by these seven arms.

```text
x-t-A   x-B-1a   x-F-1b   x-D-3   x-L-15   x-C-19   x-E-47
```

For D use $x,t,A$ as the path between hubs. The leaves at $x$
are B,F,D,L,C,E. The leaves at A are $1a,1b,3,15,19,47$.
This trades a six-edge matching against six spokes.

## Replay

Run the [order-13 classification](TAIL13.md) first, then run
`python3 -IB tail15.py`. No enumeration of order-15 trees or
candidate hosts is required.
