# Letting several old requests share the spokes

The [single-surrogate criterion](README.md) is exact for its stated
move. Here we use several orders together. Two consequences at
order 19 are a family with an arbitrary request of order 18 and
a construction for the spanning tree with six branches of two
leaves each.

These are proposed sufficient conditions. They use a decomposition
theorem on `n−1` labels for the surrogate requests. At order 19
we use the [order-18 certificate](../../../certificates/erdos-743-parity/README.md).

## The basic exchange

Write `h=n−1` and choose a vertex of the spanning tree `R` with
degree `h−d`. Delete it, marking each former neighbor as the
root of its component. There are `k` components containing edges
and `d` nonroots, just as in the single-surrogate proof. Use a
nonstar `R`.

Choose a sequence of old orders

```
2 ≤ j = j₀ < j₁ < ... < jₘ = K ≤ h,    m ≥ 1.
```

Write `eᵢ = jᵢ − jᵢ₋₁`. The following local conditions set up
the exchange.

* In `Tⱼ` choose a vertex of degree `g = d − (K−j) ≥ 1`.
  After deleting it, let `b` count the rooted branches with edges.
  Require `K ≥ d+k`.
* In each request of order `jᵢ`, for `i ≥ 1`, choose a vertex
  of degree `eᵢ` adjacent to `eᵢ−1` leaves and one nonleaf.
  Deleting the vertex and those leaves leaves a tree `Pᵢ` of
  order `jᵢ₋₁`. Mark the surviving neighbor `pᵢ`. When
  `eᵢ=1`, just delete a leaf.

The surrogates at the selected orders are the `Pᵢ` at their own
orders and a tree `S` of order `K` formed as follows.

Attach the `b` nontrivial branches of `Tⱼ` at distinct nonroots
of the spanning forest, identifying each branch root with that
nonroot. There is room since `b ≤ g ≤ d`. These branches have
`j−1−g = K−1−d ≥ k−1` nonroots altogether. Join the `k`
components by the sorted-prefix construction in the
[single-surrogate proof](README.md), leaving one spanning-forest
root free. Each join identifies another spanning-forest root
with a distinct nonroot of the old forest. The result is a tree
with `d + (K−1−d) = K−1` edges.

Let `X` be the `d` spanning-forest nonroots. The set `F`
of **available labels** consists of `X` minus the `b` old
branch roots. It has size `d−b`. These labels are unused by
the nontrivial branches of `Tⱼ`. After a lower-order packing
and any chosen isomorphisms into its copies, we use the same
symbols for the sets of old labels.

For each `i` let `Mᵢ` be the orbit of `pᵢ` under automorphisms
of `Pᵢ`, and `Lᵢ` the old labels outside `Pᵢ`. We need the
following choices, all distinct across all requests.

1. One label from `Mᵢ ∩ F` for the spoke to the surviving neighbor.
2. Another `eᵢ−1` labels from `Lᵢ ∩ F` for the leaves deleted
   with that vertex.

**If the choices exist, the exchange works.** Add the new label
`x` for every deleted vertex. At each `Pᵢ`, use an isomorphism
bringing the marked vertex to the chosen orbit representative,
and restore its `eᵢ` spokes. For `Tⱼ`, give spokes to its
`b` branch roots and use the remaining
`d−b−(K−j) = g−b` available labels for its direct leaves.
This assigns exactly the spokes to `X`. All other spokes go
to `R`, restoring its branch roots and filling its direct leaves.
Only the unchanged copies of the surrogate forests supplied old
edges, so the restored requests are edge-disjoint. A label used
inside one old request may also occur in others, as usual.

## A test independent of the lower placement

For the marked neighbor of request `i` the unrestricted choice
set has size `aᵢ = |Mᵢ|`. Each of its `eᵢ−1` leaf slots has
the same unrestricted set of size `lᵢ = h−jᵢ₋₁`, disjoint from
the marked-neighbor set. Define

```
C = h−|F| = h−d+b
Dᵢ(q) = max( [aᵢ ≤ q], (eᵢ−1)[lᵢ ≤ q], eᵢ[aᵢ + lᵢ ≤ q] ).
```

A sufficient numerical test is

```
sum of Dᵢ(q) ≤ max(0,q−C)    for 0 ≤ q ≤ h.
```

Indeed, take any subcollection of slots. Let `q` be the largest
size of the unrestricted union **within one request** represented
in the subcollection. Request `i` contributes at most `Dᵢ(q)`
slots, by considering just the neighbor, just leaves, or both.
The full unrestricted union has size at least `q`, so after
intersection with `F` it has size at least `max(0,q−C)`.
Hall's marriage theorem gives the desired distinct choices. This
test uses only sizes. The actual matching can succeed more often.

### Three old orders and a six-branch spanning tree

For `n=19`, take `R` with six neighbors at its center and two
leaves at each neighbor. Thus `d=12, k=6`. Use orders 16, 17,
18 and the following choices.

* The order-16 tree has a vertex of degree 10. Delete it. There
  are five nonroots, so there are at most five branches with
  edges and `|F| ≥ 7`.
* Form a tree of order 16 from a center with three neighbors and
  four leaves at each neighbor. Extend one of those leaves by
  one edge to obtain the requested order-17 tree. Deleting that
  added leaf gives an orbit of 12 possible parents.
* Form a tree of order 17 from a center with two neighbors and
  seven leaves at each neighbor. Extend one such leaf similarly
  to obtain the order-18 request. Its orbit has size 14.

Here the two parent orbits meet `F` in at least one and three
labels respectively, so distinct choices always exist. The
construction works with arbitrary other requests. None of the
three specified orders supplies the spanning tree directly by
the single-surrogate test. At the spanning center that test
requires degree 12 at order 18. At a branch it requires degree
15 and at a leaf it requires degree 17. The three old trees
have maximum degrees 10, 5 and 8.

## Turning the construction around

Take `n=19` and let the two old orders be 17 and 18. We now
design pairs of requests `(R,T₁₇)` that work for **every**
`T₁₈`, with all requests of orders 2 through 16 also arbitrary.
The order-18 surrogate will have a symmetry that lets us decide
where to leave a spoke free *after* seeing the lower packing.

Take any tree `S` of order 18. Color some of its edges blue and
the rest red. Choose a root `r` incident only with red edges and
orient the tree away from it. Say a label is available if it is
different from `r` and incident only with red edges. Suppose
every vertex can be moved to an available label by an automorphism
of the **uncolored** `S`.

Use the following rule on `S` and the spokes at the new label
`x`.

* Give the red edges to `R` and the blue edges to `T₁₇`.
* Give `xr` to `R`. For each other old label give its spoke
  to the color **opposite** its incoming edge.
* At one available label `p`, reserve the blue spoke `xp`
  for the order-18 request instead.

Before reserving `xp`, each color is a tree on all its own
vertices. Indeed every participating old vertex has exactly one
parent in that color, either through an old edge or from `x`. Following
parents leads to `x`. In particular each color is acyclic and
connected. More precisely, the red tree uses all 18 old labels.
The blue tree uses all **except** `r`, which has no blue edge
or blue spoke. Removing the reserved blue leaf leaves exactly
17 vertices in blue, counting `x`. All available labels are
blue leaves, so the resulting two requested shapes are independent
of which one we reserve.

To pack, remove any leaf of `T₁₈`, use the remainder as the
order-17 surrogate, and use `S` at order 18. In the resulting
decomposition, the removed leaf's parent is some label of `S`.
Choose the isomorphism from the colored model to the copy of
`S` so that this label corresponds to an available `p`.
Restore the deleted leaf at `x` using the reserved spoke.
All other spokes and all edges of `S` are accounted for
by the rule above.

## A count from two copies of a nine-vertex tree

Take two copies of the same rooted tree of order nine. Join
their roots by a red edge to make `S`. Select a nonempty set
of edges in the original nine-vertex tree and a vertex `r`
outside their endpoints. For each connected component of the
selected edges, put its blue edges in **one** of the two
copies and color their mates red. All unselected edges in both
copies are red. Use the first copy of `r` as the root in
the rule above.

The involution exchanging the copies proves availability. At
most one vertex of any matched pair is incident with blue,
because selected edges meeting at a vertex belong to the same
component. Both copies of `r` have only red edges. Thus every
vertex is available or has an available mate.

For instance, take the original rooted tree to be a star centered
at its root. Select one edge, put it in the first copy and choose
another leaf there as `r`. Red has the two adjacent original
centers with six and eight remaining direct leaves respectively, plus a path
of length three from the first center through `r` and `x`
to the endpoint of the selected edge. Blue is a star at `x`
with one of its edges extended by one. An arbitrary order-18
request can use the reserved spoke, even if its chosen parent
was packed at one of the two centers of `S`.

Run `python3 -B twins.py` for the [enumeration](twins.py).
It requires only the standard library. The full run here took
about a minute and used under 80 MB. The output counts unlabelled
shapes.

| Filter | Pairs (R, T₁₇) | Distinct R | Distinct T₁₇ |
|---|---:|---:|---:|
| All outputs of this construction | 334,716 | 167,824 | 285 |
| T₁₇ fails the single-surrogate test for R | 276,246 | 147,565 | 285 |
| Previous row and the nonleaves of R induce a branching tree | 237,969 | 128,191 | 285 |

The second row tests only the two displayed requests. Other old
orders may supply a single surrogate. For an explicit separation,
take every other request of maximum degree at most seven. In
the red tree an old vertex has degree at most ten, since its
degree in `S` was at most nine. The new vertex has degree at most
eight, since at most seven edges were selected. So every possible
complementary degree is at least eight. Under that restriction
the second row gives lists with no single surrogate at any order.

### What the enumeration verifies

The script generates rooted trees as sorted multisets of rooted
children, giving 286 types of order nine. It tries all edge
subsets, all allowed free roots in the first copy, and the
choice of half for every blue component. This yields 812,766
markings before symmetry filtering. Within each rooted type,
an encoding records the marked vertex and the color of each
edge, including which copy receives blue. Sorting the encodings
of siblings removes only isomorphic decorations. This leaves
439,437 constructions to check.

For each one the code identifies roots of the monochromatic
components by the changes of color along paths from `r`. It
checks that the available labels and their reflections cover
the old labels. It builds both trees, checks their orders,
connectivity and the partition of all edges of `S` and all
spokes including the reserved one. Finally it encodes each
unrooted output by rooting at its center, taking the smaller
encoding in the two-center case. These full encodings are paired
without hashing them down to smaller fingerprints.

As an independent arithmetic check, run
`python3 -B twins_check.py` separately. This [second program](twins_check.py)
generates decorated trees directly as multisets with three edge
types, orients their edges to assign the spokes, reserves the
spoke at the reflected root and deduplicates by tree centroids.
It checks all three rows above and the histograms by number
of blue edges. Peak memory in the local replay was about 163 MB.
Neither enumeration attempts to check the lower-order theorem.

The counts are for this particular construction. We have not
classified all possible two-surrogate exchanges or proved the
full order-19 statement.
