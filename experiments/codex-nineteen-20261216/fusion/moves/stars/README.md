# Let entire smaller packings donate a star

Give the spanning tree of order 19 a center with $q$ neighbors, each carrying a positive number of leaves. These are the [87 shapes](../../../radial/README.md) of height two with no direct leaves at the center. For **60** of them we give sufficient conditions involving only the largest $q-2$ even trees. **Every smaller odd request, including the tree of order 17, is arbitrary.** All the remaining even requests are also arbitrary.

This gives a different kind of information from a table indexed by the 19-tree and the 17-tree. We place no condition on the second of those trees, but only specific sets of even trees have this guarantee. The counts can overlap other constructions.

| Leaves at the hubs | Order 18 | Order 16 | Order 14 | Order 12 | Product of restricted choices |
|---|---:|---:|---:|---:|---:|
| 2, 2, 2, 2, 2, 2 | 1,881 | 482 | 63 | 62 | 3,541,343,652 |
| 3, 3, 3, 2, 2 | 926 | 128 | 16 | any | 1,896,448 |
| 3, 3, 3, 3, 1 | 926 | 61 | 62 | any | 3,502,132 |
| 5, 5, 5 | 230 | any | any | any | 230 |

Each entry is a number of distinct unlabelled trees admitted by a specified placement test. All combinations within one row work. For example the last row allows any requests through order 17. The [full table](products.txt) uses hexadecimal digits for loads above nine. Its counts run from order 18 downward in steps of two.

## The star exchange

Start from a decomposition of $K_N$ into the smaller requests, and add a vertex $x$ with a star on all $N$ old labels. Group the old trees into blocks. A block can be a single tree or a graph already packed with several trees. In a block choose an old label $v$ and replace it with $x$ in every tree of the block. This takes away the spokes at the neighbors of $v$ in the block and gives the star at $v$ on those neighbors to the new tree.

Do this in several blocks, once in each. It suffices that the **sets of neighbors taken in the blocks be pairwise disjoint**. Indeed, the only new edges in the blocks are the spokes, so these exchanges give edge-disjoint copies of all the old trees. A root of one selected star is allowed to be a neighbor in another. We use two patterns.

* **New center.** Take $q$ vertex-disjoint stars with the required leaf counts, covering the old labels. The spokes left at $x$ lead to the $q$ roots.
* **New hub.** Reserve a load $a$ for $x$. Take a star at an old center $y$ with $q-1$ neighbors. At each of these neighbors take another star with one of the remaining loads. Require all the leaves of these latter stars to be distinct and outside the first star. Now $x$ keeps its edge to $y$ and its edges to the $a$ unused labels.

In either case the new tree has exactly the required shape. The statement about the exchange holds for all orders. The next test gives finite examples where we can find the required stars without knowing how the two large blocks are internally packed.

## The two unrestricted blocks

Write $H_n$ for the graph with labels $0,\ldots,n-1$ in which two distinct labels are adjacent if their sum is less than $n$. Use $N=18$. Our first block is the complement of $H_{18}$ on those labels. It is a copy of $H_{17}$ plus an isolate, so it accepts all the smaller odd requests by the [lower result](../../../../../certificates/erdos-743-parity/README.md).

From $H_{18}$ peel $q-2$ single even trees, each time leaving a copy of the next smaller half graph and two isolated labels. Our last block is the final half graph of order $18-2(q-2)$. It accepts all the remaining even requests by the same lower result. The resulting $q$ blocks each supply one star.

For six hubs carrying two leaves each, use $x$ as one of the hubs. Take the star at label 2 from the odd block. Its two neighbors are 16 and 17. Take one two-leaf star from each of the four single even trees. The five roots must now be exactly the five neighbors of an available center in the final copy of $H_{10}$. This is what the next test checks.

## Which single trees work

The [instructions](families.txt) specify what must survive a peel. For each order $n$ used in a row, try every [composition placement](../../../../codex-tree-lab-20261216/packing/chain.md) in $H_n$. Take a subset of $1,\ldots,n-3$ as cuts, adjoining 0 and $n-2$. Replace each cut $s$ by $s+\mathbf 1_{2s>n-2}$. Define $f$ by mapping each of these labels except the last to the next one and fixing all other labels. The old label $i$ maps to the new coordinate $f(i)-1$ when $f(i)<n-1$, disappearing otherwise.

The checker tests that this identifies a copy of $H_{n-2}$ inside $H_n$. It subtracts the actual copy and checks that what remains is a tree. In this tree try every root of the specified degree. Credit the tree if the corresponding star passes the test below. There is no need for these placements to find all possible trees.

## Keeping track of the used labels

The two sets of labels carried between consecutive blocks are $P$ and $U$. They are disjoint. Both start empty.

* When $x$ is the center, $P$ stays empty. A new star must avoid $U$ and then all of its vertices enter $U$.
* When $x$ is a hub, before the star at $y$ is taken, $P$ contains the roots already chosen for the other hubs. An ordinary star must avoid $P\cup U$. Its root enters $P$ and its leaves enter $U$.
* To take the star at $y$, choose $y$ outside both sets. Its neighbors must contain $P$ and avoid $U$. Add $y$ and the old $P$ to $U$. The other neighbors of $y$ become the new $P$, the hubs for which we still need stars.
* After this, an ordinary star must be rooted in $P$ with leaves outside both sets. Remove its root from $P$ and add all its vertices to $U$.

After a single-tree block map both sets to the next smaller host. Every member of $P$ must survive. A disappearing member of $U$ can be forgotten since it cannot occur in later blocks. Require the image of $P$ to equal the next specified set. The image of $U$ need only be a subset of the next specified set, since forbidding extra labels is safe.

For a fixed row these rules give a separate test at each single-tree order. Each successful transition leaves the required coordinates for the next one, regardless of the witness chosen. This justifies the product of the counts. At the end no hub may remain pending and, in the new-hub case, the star at $y$ must have been taken.

## Reading and checking a row

The first three fields are hexadecimal strings. The first lists the required loads. The next digit is zero for a new center or gives the reserved load at a new hub. The third field gives one role per block in order. A positive digit asks for an ordinary star with that many leaves. Zero asks for the star at $y$, of degree $q-1$. Two decimal integers then specify the root labels in the first and last blocks, in their own coordinates. The remaining decimal integers are pairs of bit masks $P,U$, one pair after each single tree, with bit $i$ denoting label $i$ in the next host.

For the six equal arms the role string is 222220. After the four single trees the required $P$ masks are 12, 14, 30 and 31. Thus in $H_{10}$ the pending labels are precisely 0 through 4. The last forbidden mask 960 reserves labels 6 through 9, leaving label 5 as the old center.

The [checker](check.py) uses Python's standard library. Run from this directory.

    python3 -IB check.py 222222 33322 33331
    python3 -IB check.py

The second run regenerates [all 60 products](products.txt). The checker distinguishes shapes by repeatedly removing leaves to find the center or central edge, taking the smallest sorted rooted parenthesis word at the remaining vertex or vertices. Equal rooted words give isomorphic trees by recursively pairing equal branches. It also assembles one example per product on 19 labels, subtracts all the moved blocks from the complete graph and checks the resulting shape. Internal packings of the two unrestricted blocks use the earlier certificate. The self-tests reject reused vertices, lost hubs and a forbidden position dropped without justification.

To find the instructions, we explored the possible roles in block order and retained promising intermediate sets, favoring transitions reached by many compositions. This search can miss entire families. Only the fixed instructions and the independent count of admitted shapes at each step are needed for the stated lower bounds.
