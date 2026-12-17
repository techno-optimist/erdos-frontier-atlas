# One double, every subcubic partner

Let D be the tree on 15 vertices with two hubs at distance two, each
also bearing six pendant leaves. Given **any one** 15-vertex tree T
of maximum degree at most three, there is a 56-edge simple graph
on which either D or T can be requested first, with all later odd
orders 13 down to 3 free in the descending online game.

The graph may depend on T. The remainder after D, up to isolates,
can be the **same graph R** for all 1,132 choices. Its six centers
form a clique and the low masks are 1,1,3,4,11,14,16,31,39,63.
This extends [the path example](PAIRS15.md).

## How the witnesses were found

Try to identify vertices of R and of a second winning graph Q
so that the same host can be written as the edge-disjoint union
of R and D or of Q and T. Begin by guessing the two hub positions
in both graphs, allowing isolated vertices in R. At a hub the
degree in Q minus the degree in R lies between four and seven
because D has degree seven and T has degree at most three.
In particular both hubs must occur in Q. They cannot both be
lows of Q. If they were, their neighborhoods in Q would lie
inside six centers. At least four incident edges from D at each
hub survive in Q, and the two hubs have only one common neighbor
in D. This would require at least seven centers.

Away from the two hubs every edge of Q has to be in R. Place
the other vertices of Q in decreasing degree order, requiring
all such edges. A nonhub of R, after removing the two hubs,
can have up to three more incident edges than its mate in Q.
Once the identification is fixed, the edges of Q absent from R
are forced edges of D. Complete the two seven-edge neighborhoods
with intersection of size one and test whether deleting Q leaves
a subcubic tree. The search stops when all required shapes occur.
The proof uses only the witnesses, so no completeness of this
search is needed.

## Replay

Run `node double15.js` after the [positive order-13 replay](TAIL13.md).
The [checker](double15.js) embeds its data. Each line starts with
a string of base-36 digits, one digit each for the zero-based index
of Q in [the key list](keys13.txt), the two hubs, and the images of
the vertices of Q in the order used by `decode13`. The remaining
words are pairs of base-36 integers giving the two neighborhoods
in D as bit masks. R keeps its original vertex labels from
`decode13`, starting at zero. Larger labels are fresh.

The checker adds each D to R, verifies that Q is present, subtracts
it, and checks that the complement is a tree of the required size
and maximum degree. It compares the set of resulting unrooted
shapes with the full order-15 catalogue filtered by degree.
