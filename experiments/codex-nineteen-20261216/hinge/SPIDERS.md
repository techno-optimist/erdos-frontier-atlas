# A supplement for 125 pairs of spiders

A spider is a tree with at most one vertex of degree greater than two.
Its legs can have any positive lengths. Count a path once. With this
convention, spiders on $n$ vertices correspond to the partitions of
$n-1$ into at least three parts and one additional path. There are 376
at order 19 and 223 at order 17, giving 83,848 pairs.

This [supplement](spiders.xz.txt) treats **125 pairs** with arbitrary
smaller odd trees. Its 68 distinct order-19 shapes and 23 order-17
shapes are identified by zero-based IDs in the parity catalogue. The
first two numbers in each `M` row give one pair. For example, tree
8,166 at order 17 occurs in 44 pairs. It has five legs of length three
and one of length one.

## The six equal legs

Tree 60,295 at order 19 has six legs of length three. Two difficult
partners at order 17 were tree 25, with two legs of length three and
ten of length one, and tree 30, with one leg of length five and eleven
of length one.

For both partners, a first search that extended known order-13 graphs
found no suitable upper placement within its limits. A new
[four-anchor search](spider-search.md) permitted an edge between two
of the distinguished vertices to go to an upper tree. One run kept
37 placements for each pair. Pooling their known continuations still
left 675 and 1,473 order-15 trees unaccounted for.

The next run allowed up to two missing edges and pooled three
searches, keeping at most 85 placements from each. The two pairs gave
242 and 210 distinct labelled residual graphs. Only 40 and 96
order-15 trees remained to check. For each one, the search tried the
outstanding order-13 requests directly, accepting a joint placement
if it left a known universal order-11 graph. This contributed 167 and
368 further order-13 records for those two pairs before merging.

Here are the nine partners of 60,295 in this supplement.

| Order-17 ID | Upper placements retained |
|---:|---:|
| 22 | 30 |
| 23 | 32 |
| 25 | 179 |
| 26 | 30 |
| 30 | 164 |
| 1,136 | 23 |
| 39,629 | 24 |
| 48,316 | 32 |
| 48,334 | 28 |

## Sharing the smaller requests

The choice of upper placement for a pair may depend on the smaller requests.
For each order-15 tree the reader takes the union of the available
order-13 continuations and checks that all lower requests can be met.
The search can try a restricted family of order-15 graphs because a
positive claim only needs one successful placement for each request.
The [forced cycles](cycles.md) explain one way that restricted searches
can miss available placements.

Across the 125 pairs, 45 selected search results came from the
order-13 extension method, 18 from direct searches on the upper trees
and 62 from the anchor method. Where two runs solved the same pair,
the smaller compressed record was preferred. Pruning reduced 5,013
upper placements to 4,599. They use 3,535 partial destinations.

* 429 have 15 vertices of positive degree, 1,447 have 16 and 1,659 have 17.
* Among the seven distinguished vertices, 220 have every edge,
  2,048 lack one edge and 1,267 lack two.

## Replay

Use the [replay command](README.md#replay) with `spiders.xz.txt` as
the final argument. The supplement repeats the universal hinge proof.
It adds 38 records of order 11, 4,499 of order 13 and 3,536 of order
15, followed by the root marker.

The printable file has 466,231 bytes and SHA-256
`65413a8d0fd5e01d214d68a182838e7fcbf73ec4c7d10babe9c7d6417e3de315`.
The pruned continuation stream has 3,458,700 bytes and SHA-256
`2985d7380c6070525ab053994a49896c8a5dbd66282f81aaa5666b61d823456c`.

The independent reader accepted all 125 pairs after checking 44,365
graph blocks and 11,071,881 child injections. A separate lookup of every
referenced tree confirmed that both members of each pair are spiders.
