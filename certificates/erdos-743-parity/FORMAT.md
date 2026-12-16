# An independent replay in Python

Run the checker from this directory with Python 3.9 or newer. It needs only the standard library. Give it a final order explicitly and supply the uncompressed proof as bytes on standard input.

```sh
python3 -IB controls.py
python3 -IB stream.py 16 < proof.txt
```

The checker reports `ACCEPT` and exits with status zero only after checking both halves. An error identifies the offending line or a root that fails the continuation test. The shape numbers are local to this checker. A failed certificate says nothing about whether another packing exists.

## What the stream asserts

For each `k` let `H_k` have labels `0,...,k-1` and an edge between distinct labels exactly when their sum is less than `k`. The two base cases store no labels. A complete proof of order `K` packs any choice of trees of orders `K, K-2, ...` into `H_K`, and similarly for `K-1, K-3, ...` into `H_(K-1)`. Ending at order one costs no edges.

These half graphs give a packing in `K_K`. Keep the labels of the first half. Map label `i` of the second half to `K-1-i`. Its edges now have endpoint sum at least `K`, exactly complementing the first half. The omitted label zero in the second half has no incident edges in that complement. Reinsert a one-vertex tree anywhere.

The stream consists of blocks, each beginning with `G k a0 a1 ...`. Each `a_i` is a decimal mask with bit `j` set precisely for neighbors `j`. Block IDs count from zero in file order. Levels start at zero, advance by one, and finish at the supplied `K`. Levels zero and one each have one empty block. Every higher block must be a simple graph on `k` through 25 nonisolated vertices with exactly `floor(k²/4)` edges. The last blocks of levels `K-1` and `K` must match the two half graphs exactly. This implementation accepts final orders 2 through 18.

Each subsequent record in a block has the form `child_id injection`. The child must be an earlier block two levels below. Character `j` of the injection gives the image of child vertex `j`, using digits then uppercase letters starting at `A` for ten. An empty injection is written `-`. Each child edge must map into the parent. All records are checked, including unreachable ones.

## Why a transition is valid

The difference in edge counts between successive levels is `k-1`. Delete the image of the child edges and traverse one nontrivial connected component of the remainder. It must have exactly `k` vertices. Such a component already needs all `k-1` edges, so it is a tree and every other vertex is isolated. Thus every accepted transition removes a genuine tree. Along a path the injections compose, embedding each later tree inside the preceding unused edges. Distinct removed trees can share vertices but cannot share edges.

## Why the alphabet is complete

The checker builds its own inventory of unlabelled trees. A rooted tree is a multiset of rooted trees hanging from a new root. Generating all nondecreasing tuples of branch IDs with total weight one less than the desired size gives exactly one representative for every rooted type. Branch weights are their vertex counts. We need these rooted types only up to `floor(K/2)`.

For a free tree of order `k`, root it temporarily anywhere and find the first subtree in reverse traversal containing at least half the vertices. Every child branch is smaller than half. If the subtree is larger than half, the complementary branch is also smaller than half. This vertex is the unique centroid. If the subtree has exactly half the vertices, its edge to its parent divides the tree into two equal rooted halves. These are the two centroids. To see uniqueness in either case, move away from the indicated vertex or central edge. The branch back toward it then contains more than half the vertices.

Consequently the possible shapes are precisely the multisets of rooted branches totalling `k-1`, each strictly smaller than half, together with unordered pairs of rooted halves when `k` is even. Distinct keys cannot represent isomorphic free trees because every isomorphism preserves the centroid or central edge. The same decomposition identifies the tree on each arc. No tree order, tree file, precomputed count or shape annotation from the producer enters this calculation.

## Why the whole word matters

Each graph is a state of a nondeterministic finite automaton. For a fixed prefix of requested shapes, keep the set of **all** blocks reachable after that prefix. Initially this set contains just the appropriate half graph. For each possible next shape take the union of matching destinations over the current set. This is exactly the set reachable after the longer prefix. Reject any empty set, including at a base level. Accept a nonempty set at level zero or one. At every higher level every possible shape must lead to acceptance. Equal sets at the same level share the same suffix problem, which the checker memoizes. The checker stores a bit for each first letter whose destinations from a given block accept all remaining suffixes. It computes those bits when the block closes, since the destinations are all earlier, closed blocks. For any set of blocks, take the bitwise OR of the masks. Each covered letter is safe because one member already handles every suffix starting with that letter. For such a member and letter the list of destinations can be discarded. Each missing letter requires the full union calculation above, and all its destinations have been retained. At levels zero and one the alphabet and mask are empty and every nonempty set succeeds. Induction up the levels proves this implementation equivalent to checking the entire language. The `unions` count records cache misses for sets of two or more blocks.

This argument allows the placement of an earlier tree to depend on later choices. Checking each order in isolation would lose the dependence. Requiring a single earlier placement to work for every suffix would impose an extra restriction.

The controls exercise both distinctions on six vertices. Two copies of the same four-vertex host each admit just one of the two tree shapes through their listed transitions. Each six-vertex shape can choose either copy. Removing selected transitions leaves every shape reachable somewhere but breaks particular two-shape requests. Further controls alter dimensions, syntax, masks, endpoints, injections and roots, and insert a disconnected remainder with the correct number of edges. They run the checker under `-O` so that disabled assertions cannot hide a missing check.
