# When can one old tree supply the missing spokes?

Start with a decomposition of a complete graph on `n−1` labels.
Add the new label `x` and all its spokes. Keep all but one old
tree unchanged. Can the spokes and the edges of one carefully
chosen tree of order `j` be repartitioned into a prescribed
spanning tree `R` of order `n` and a prescribed old tree `T`
of order `j`?

The [earlier star merger](../../codex-tree-lab-20261216/packing/merge.md) gives the exact criterion in terms of leaf neighbors. Here we give another proof and count the lists that pass it. The [three-test census](joint.md) also measures how much two additional constructions contribute after accounting for overlap.

The test allows us to choose the
shape of the old tree to be replaced, called the **surrogate**.
If a lower-order packing theorem is available, we can ask for this
surrogate in place of `T` and then perform the construction in
any resulting packing. At order 19 we use the
[order-18 certificate](../../../certificates/erdos-743-parity/README.md).

At order 19 the [census](census.md) finds a partner for every
spanning shape at each of orders 17 and 18. Across complete lists
the chance of finding a donor is small. [How small?](asymptotic.md)
gives an asymptotic argument for uniformly sampled unlabelled trees.

[Letting several requests share the spokes](multi.md) gives a
sufficient condition for a related move. Two separate checks count
a construction on two copies of a nine-vertex tree.

## Try the boundary

Open [The missing spokes](index.html) as an offline file. The two
requests have 18 spokes together. The middle drawing shows the
edges left after cutting them. Begin with the order-18 donor, then
choose **Try one short**. All the required degrees still match.
The old edges now meet too many vertices. Select a label to trace
the edges across the drawings. The export includes the source of
every edge in the two requests.

The [JavaScript check](check.js) tests all 114 settings. It verifies
56 successful splits and 58 shortfalls at the displayed centers.
It checks the tree shapes and exports, rejects a changed decision
or missing edge, and tests the drawings for crossings, adjacent
labels and edges too close to other vertices. Run `node check.js`.
The optional [browser test](browser.py) uses Playwright and Chromium
at five widths offline. Run `python3 -B browser.py`, setting
`CHROMIUM_PATH` for a custom executable.

## Criterion

Let `2 ≤ j ≤ n−1`. If `R` is a star, take the spokes for `R`
and use `T` itself as the surrogate. Otherwise the following
conditions are equivalent.

1. There is a tree `S` of order `j` on the old labels such
   that its edges together with the star at `x` split into
   edge-disjoint copies of `R` and `T`.
2. There are vertices `u` of `R` and `v` of `T` with

   ```
   d = n−1 − deg_R(u) = deg_T(v),
   j ≥ d + k,
   ```

   where `k` is the number of neighbors of `u` that are not
   leaves of `R`.

Equivalently, if `ℓ` counts the leaf neighbors of `u`, the
order test is `j ≥ n−1−ℓ`. For each candidate `u`, only the
presence of a degree `d` in a sufficiently large old request
matters. The criterion concerns this particular use of one
surrogate. Failure leaves other packing methods open.

## Why the conditions are necessary

The spanning tree uses `x`. If the old request did not use
`x`, all `n−1` spokes would belong to `R`, making it a star.
Thus `x` represents a vertex in each request. Call these vertices
`u,v`. Their degrees must add to `n−1`.

Delete `u` from `R` and root each component at its former
neighbor of `u`. There are `k` components containing edges,
with `d` nonroot vertices in total. Every one of these
`d+k` vertices is incident to an old edge of `R`, hence lies
in the surrogate. The copy of `R` is injective, so the surrogate
must have at least `d+k` vertices.

## How to build the surrogate

Assume the degree and order tests. Since `R` is not a star,
`d ≥ 1` and `k ≥ 1`. Keep the `k` nontrivial rooted branches
of `R−u` and set its isolated vertices aside. Delete `v`
from `T`, getting `d` rooted branches, including singletons.
There are `j−1−d ≥ k−1` nonroots in this second forest.

1. **Attach the old branches.** Pair their `d` roots bijectively
   with the `d` nonroots of the first forest. Identify each
   pair. Attaching a tree at one vertex preserves the tree in
   that component. We have `k` trees, each with exactly one
   first-forest root. Call the second-forest nonroots spare
   vertices.
2. **Join the components.** Order these `k` trees by decreasing
   numbers of spare vertices. Keep the first tree's root free.
   In order, identify the next tree's first-forest root with an
   unused spare vertex of a tree already joined.

   This is always possible. The first `i` trees contain at
   least `i` spare vertices for every `1 ≤ i < k`. Either
   each contributes at least one or all later counts are zero,
   in which case the prefix contains the whole supply of at
   least `k−1`. Only `i−1` have been used when tree `i+1`
   is due.
3. **Check the resulting tree.** Every join merges two trees
   at a single vertex. No two vertices from the same original
   forest have been identified. The result `S` contains the
   `j−1` vertices of `T−v` and just one further vertex, the
   free root. Thus `S` is a tree of order `j`.

Now embed the surrogate on the old labels. Transfer its two
forests along this embedding. Use `x` for both deleted vertices
and restore the spokes to all the roots. These roots are distinct
even across forests, because every identification was between a
root and a nonroot. The first-forest vertices are exactly its
`k` roots and the `d` second-forest roots. Consequently the
`n−1−d−k` unused old labels in the copy of `R` are exactly
the labels whose spokes remain unassigned. Use them for the
isolated vertices set aside in step 1. This restores every edge
once and proves sufficiency.

## Example at the boundary

Take `R` with six neighbors at its center and two leaves at
each neighbor. It has order 19. At this center `d=12` and
`k=6`, so a degree-12 vertex in a request of order 18 suffices.
The old forest has five spare vertices for the five joins.
For instance, if the old center has eleven direct leaves and one
branch with five nonroots, all the spares can start on a single
component. Put that component first and attach the other five
to its five spare vertices.

Even a degree-12 vertex in a request of order 17 falls short
for this choice of center. All 18 vertices remaining after
deleting the spanning center are incident to old edges.
