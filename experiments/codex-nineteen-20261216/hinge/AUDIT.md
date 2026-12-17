# A second enumeration of online hosts

The [second search](audit.js) regenerated the same **78**, **488** and
**44** winning keys at orders [9](TAIL9.md), [11](TAIL11.md) and
[13](TAIL13.md). It tests rejected hosts as well as the winners.
Each host is a finite simple graph with exactly the required number
of edges, up to isomorphism and unused isolated vertices.

| Largest order | Extensions by a star | Also a common low | Candidates searched | Winning keys |
|---|---:|---:|---:|---:|
| 9 | 3,028 | 1,644 | 1,644 | 78 |
| 11 | 100,452 | 51,087 | 51,087 | 488 |
| 13 | 3,764,419 | 1,887,688 | 116,252 | 44 |

## Replay

Run from this directory with Python 3.9 or later and a recent Node.js.
No packages or compiled binaries are needed.

~~~sh
python3 -IB tail7.py
node audit.js
python3 -IB tail15.py
~~~

The middle command reads the fifteen verified keys in [tail7.py](tail7.py)
and the twenty early test trees in [tail13.c](tail13.c) as data.
It compares each complete result with the published key list, then
uses its own regenerated keys at the next stage.

## Where the second search differs

Start with the [forced star decomposition](TAIL7.md). Add a star
centre to a smaller winner, choosing neighbours by subsets of the
existing vertices and filling out the star with private leaves.
Within each class of identical low vertices, choose a final segment
of the labels. This considers every multiplicity once.

A subdivided star requires a common neighbour of all centres on the
low side. At order 11 this is the only further restriction before
complete search. At order 13, placing the subdivided star preserves
the edges among the first five centres and leaves them as the five
centres of the smaller game. All 488 smaller winners have a clique
there, giving the last reduction in the table.

Group the possible smaller winners by their centre edges. Within
each group build a trie of the low neighbourhood masks, sorted by
decreasing size and then increasing mask. Try every compatible
injection of the centres. A low vertex can go to any unused common
neighbour of the required centres. For identical masks in the smaller
graph use increasing images, since permuting these masks removes
exactly the same edges. No symmetry reduction is applied to the
vertices of the host during these embeddings.

Each terminal node gives a possible remaining graph. Test the edges
outside it for the requested tree. Continue also to any children of
that terminal node. This shares partial embeddings across different
smaller winners, while preserving every possible complement.

At order 13 the early tests use the same necessary degree counts as
the C search. Every candidate passing all twenty tests then receives
a full search without that degree filter. There were 546 such
candidates. The program checks all twenty intermediate counts.

The tree comparison uses the largest rooted word over the vertices
of maximum degree. Each word is a one bit, then the child words in
descending numerical order, then a zero bit. Rooting is canonical
under isomorphism since the eligible roots are invariant as a set.
The balanced words distinguish rooted trees by their child multisets.
The search regenerates the tree catalogues by adding one leaf in every
possible position.

This audit shares the star and subdivision arguments and the
order-7 base case with the original proof. It checks the input table
for the [order-15 obstruction](TAIL15.md). The deductions from that
table to the three opening trees remain a separate argument.
