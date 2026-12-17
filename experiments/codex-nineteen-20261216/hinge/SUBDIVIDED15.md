# What survives all subdivided openings at 15?

Start with a simple 56-edge graph, ignoring isolated vertices. A
15-tree **passes** if some placement leaves one of the [44 winning
order-13 graphs](TAIL13.md). Each opening is tested separately.
All later requests must remain possible online.

There are **34** host types that pass the 15-star S and all 23
once-subdivided eight-vertex trees. Six have 16 live vertices,
22 have 17, and six have 18. Across these 34 types a total of
7,653 of the 7,741 opening trees pass somewhere. Even the best
single host passes only 4,541. The 88 common misses include the
tree D with two hubs at distance two and six leaves at each.

This census supplements the [three-opening proof](TAIL15.md).
It measures the freedom left after a special set of requests.
It does not exclude any offline packing, or a host chosen with
different restrictions on the opening tree.

## Exactly which graphs enter the census?

Let U be the once-subdivided seven-leaf star. Any graph passing
S and U has the following properties by the [degree and cover
argument](TAIL15.md).

* A through G are the seven successive star centers. They form a
  clique. All other vertices are independent. Their masks on A
  through G use bit weights 1,2,4,8,16,32,64.
* After removing the 14-star at A, the remainder on B through G
  and the lows is an order-13 winner. Thus there is a unique low
  adjacent to B through G. U requires a low adjacent to all seven
  centers, so A also meets this low.

Conversely enumerate all graphs satisfying these properties, starting
with the 44 order-13 winners. Attach A to all six old centers and the
common low. Of the other lows, choose how many from each equal mask
to join to A, choosing at most seven vertices. Make up the difference
to seven with new private leaves. The successive centers distinguish
their roles, so this gives each such type once. The conditions are
necessary for S and U together. A host so generated already passes S,
but U needs its own placement check.

| Tests applied within this candidate set | Types |
| --- | ---: |
| Before checking any subdivision | 12,181 |
| U | 341 |
| 15-path | 3,564 |
| U and 15-path | 265 |
| All 23 subdivisions | 34 |

The path-only count uses the common-low restriction from the start.

## Contracting back to eight vertices

For any tree $T$ on eight vertices, subdividing its seven edges
once forces the seven new vertices onto A through G. Indeed they
are the unique vertex cover of size at most seven by the
[forest argument](TAIL11.md). Every center therefore loses two
low edges, and the remaining graph peels with centers A through F.
Its unique common low must be G, since G retains its six center
edges and loses its only two low edges.

[The replay](subdivided15.js) takes each possible winning remainder,
assigns its common low to G, then embeds every other low at a
distinct original low containing the required mask on A through F.
Equal required masks may use increasing labels. Extra edges are
allowed. Each center has two unused low edges left. Replace their
two-edge path by an edge joining its endpoints. A repeated edge
is impossible in a tree. Otherwise check the seven resulting
edges for a connected support of size eight. The tree obtained is
exactly the $T$ whose subdivision can be played. This recovers every
possible subdivision opening.

**Twelve subdivision tests suffice and are necessary** to imply all
23 for a host already passing S. The unique minimum list uses local
eight-tree indices

```text
0 1 4 10 12 14 15 16 17 18 20 22
```

Use zero-based lexicographic order of [centered words](TAIL9.md)
on the original eight-tree, before subdivision. Among the candidates,
97 hosts fail just one subdivision. The list is precisely the set of
those singleton failures, and every other losing candidate fails at
least one listed test. The list includes U, index 22. Hence passing
S and these twelve tests forces the initial candidate restrictions,
even on arbitrary 56-edge graphs.

## Testing all opening trees on the 34 survivors

For this last calculation the order-13 centers may use any six
distinct mutually adjacent host vertices with the required degrees
available. Try them in order, then embed the suffix lows as before.
After subtracting the 42 specified edges, record the opening tree
if the other fourteen edges are connected on exactly fifteen live
vertices. This gives between 1,954 and 4,541 shapes per survivor.

After the [order-13 replay](TAIL13.md), run `node subdivided15.js`.
The optional `--data` flag emits JSON with the eight-tree catalogue,
the twelve required indices, the 34 low-mask lists on a seven-center
clique, their individual opening counts in matching order and the
88 missing fifteen-tree words. No files are written.
