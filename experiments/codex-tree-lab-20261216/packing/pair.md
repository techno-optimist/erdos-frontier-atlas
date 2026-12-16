# What can two fixed half-complete graphs cover?

This is a computational experiment on [Erdős problem 743](https://www.erdosproblems.com/743). It isolates a restrictive step of a potential packing argument. The two remaining hosts have exactly their original shapes and are free to overlap in vertices.

For $n\ge6$, take an unlabelled tree $R$ on $n$ vertices and another $B$ on $n-1$. We ask whether there is an edge partition

$$
 K_n=R\sqcup B\sqcup H_{n-2}\sqcup H_{n-3}.
$$

Here $H_k$ joins distinct labels $i,j$ in $0,\ldots,k-1$ when $i+j<k$. A yes answer leaves the two parity classes of lower trees in separate hosts. This is useful when those hosts are known to accept arbitrary sequences of the respective parity. [Fishburn (1983)](https://doi.org/10.1002/jgt.3190070309) introduced half-complete hosts for the tree packing problem. [Uyar](https://aliuyar.dev/math/gyarfas-lehel-tree-packing/) discusses order fourteen and a different partial test at order fifteen involving the trees of orders 15 and 13.

This particular count looks at orders 15 and 14. Both hosts are fixed throughout. A failed pair only rules out this form of the decomposition. Larger families of hosts can admit many more pairs.

## Results

| $n$ | Alignments tried | Valid splits | Covered pairs | Missing pairs |
|---:|---:|---:|---:|---:|
| 6 | 12 | 351 | 18 | 0 |
| 7 | 35 | 2,237 | 66 | 0 |
| 8 | 110 | 15,449 | 252 | 1 |
| 9 | 348 | 106,161 | 1,074 | 7 |
| 10 | 1,122 | 747,145 | 4,949 | 33 |
| 11 | 3,603 | 5,208,961 | 24,779 | 131 |
| 12 | 11,604 | 36,471,425 | 129,018 | 467 |
| 15 | 379,587 | 12,170,551,553 | 24,264,104 | 189,715 |

The final line covers 99.2242% of the $7{,}741\cdot3{,}159=24{,}453{,}819$ pairs. The FNV-1a checksum of the packed binary matrix is `6e5b423be7b6ed09`. Alignments and successful red/blue colorings include multiplicity. Only the last two columns count distinct pairs of shapes.

## The enumeration

Fix $H_{n-2}$ on the first $n-2$ labels by relabeling the whole clique. Place $H_{n-3}$ vertex by vertex in its complement $F$, maintaining the following conditions.

- The map is injective. Every edge to a previously placed vertex must be available.
- The residual degree after both hosts are deleted must be positive. At most one vertex may have degree 1, since the red tree spans every label and the blue tree misses just one.
- Consecutive equal-degree vertices of either threshold graph are twins. Order the images of twin source labels increasingly, and use twin target labels in increasing order. To see why these rules are jointly safe, take a lexicographically least image tuple under both groups of twin permutations. A violation of either rule would allow a single swap decreasing the tuple.

The unoccupied labels in $F$ all have degree at least two, since each has room for the edges to the two labels outside $H_{n-2}$ or is itself one of those outside labels. Check the residual graph $J$ has exactly $2n-3$ undirected edges. This also follows from $|E(H_k)|=\lfloor k^2/4\rfloor$.

Color every edge of $J$ red or blue, assigning edges in an order that tends to finish the low-degree vertices early. Both colors must remain forests, which is tested by maintaining connected components separately. A vertex at its last incident edge must have a red edge, and at most one vertex may finish without a blue edge. Reject color counts above $n-1$ red or $n-2$ blue. At the end require a blue-missing vertex and $n-1$ red edges. These conditions are necessary, and each color is automatically connected on its own support by its edge count and acyclicity.

Generate the unlabelled tree catalogue by attaching a new leaf in every possible place, retaining the first representative of each shape. This covers every tree because some leaf can be removed. The rooted representation is a pair of parentheses enclosing the sorted list of child representations. It determines the rooted tree by induction. Use its lexicographic minimum over roots as the unrooted key. After generating the catalogue, a faster recursive 64-bit hash identifies completed trees. Insert the hashes of **all roots** of every catalogue tree into an index and abort on any collision between distinct shapes of the same order. This makes the lookup unambiguous for trees, independently of any collision probability.

## Independent checks

The [strict removal criterion](chain.md) predicts the entire first row and column, using zero-based catalogue IDs in which 0 is a star.

- If $R$ is a star, the rest of the edges are in $K_{n-1}$. The complement of a fixed $H_{n-2}$ there is $H_{n-1}$. Thus $B$ must be strictly removable, and this also suffices.
- If $B$ is a star, its center has exactly one remaining edge, which must belong to $R$. Deleting this leaf of $R$ leaves the same strict removal question on $n-1$ labels. Conversely, any strict removal after a single leaf deletion works. Restore the leaf on the new label, and use all other incident edges for $B$.

At $n=15$ these predict 1,199 ones in the star row and 5,106 in the star column. In particular $(3385,0)$ fails because none of the eight leaf deletions of tree 3385 is strictly removable. Yet the elementary order reduction for $B$ a star still works. The restriction to fixed residual hosts causes the failure.

If $R$ and $B$ are both strictly removable, then splitting $K_n$ first into $H_n$ and $H_{n-1}$ works. The checker tests this entire rectangle as well. Requiring just $R$ to be strictly removable adds 10,122 pairs under the hypothesis that $H_{n-1}$ accepts arbitrary trees of its parity. The [degree criterion](merge.md) accounts for 4,398 further pairs under the hypothesis of the ordinary order-$(n-1)$ conjecture. The union size is 24,278,624. These extra counts refer to the stated sufficient conditions and are separate from the fixed-host matrix.

## Replay

Use Python 3.9 or later, together with GCC or Clang supporting C++17.

```sh
c++ -O3 -std=c++17 pair.cpp -o pair
python3 -IB pair_check.py ./pair
./pair 8 --example 1 1
./pair 8 --example 0 8
./pair 15 --bits pair15.bin > result15.json
python3 -IB pair_summary.py result15.json pair15.bin
```

[The small checker](pair_check.py) exhausts all placements without the twin rules and all red subsets of the required size for $6\le n\le8$. It compares the full set of accepted pairs to the C++ output, checks a positive witness, rejects two damaged witnesses and checks a missing pair. [The summary checker](pair_summary.py) verifies the dimensions, checksum, population, star row and column, and strict rectangle. Its catalogue keys use tree centers.

The order-15 run is longer. Pass `--checkpoint 10000` to write progress to standard error and refresh the optional matrix after each 10,000 alignments. Only the final JSON record indicates completion. With the `--bits` argument the matrix contains one bit per pair $(i,j)$ in row order, bit number $3159i+j$ at order fifteen, least significant bit first within each byte. There is no row padding. The final file is 3,056,728 bytes. The checksum helps compare runs. Independent mathematical review and replay are still needed.
