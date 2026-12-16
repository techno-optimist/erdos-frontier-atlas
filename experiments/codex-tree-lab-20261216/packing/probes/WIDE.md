# A complete census on at most thirteen vertices

Take the odd orders $11,9,7,5,3$. A universal host is a simple graph whose edges can be partitioned into any five prescribed tree shapes of those orders. Ignore isolated vertices. Sharing a vertex between two trees is allowed.

**Computational result.** Of the 27,882 candidates obtained by extending universal children, exactly 15,817 are universal. This includes 12,687 graphs that fail the earlier sufficient test requiring the first placement to work for every suffix. Thus dependence on later requests is frequent even at the first move.

| Active vertices | Candidates | Single first placement per largest shape | Universal with full choice | Require dependence |
|---:|---:|---:|---:|---:|
| 11 | 131 | 53 | 90 | 37 |
| 12 | 3,417 | 926 | 2,677 | 1,751 |
| 13 | 24,334 | 2,151 | 13,050 | 10,899 |
| Total | 27,882 | 3,130 | 15,817 | 12,687 |

## Scope of the computation

The [forced deletion rule](README.md) proves that every universal host has a unique ten-edge star whose deletion leaves a universal child on at most twelve vertices. The lower program generates exactly 572 such children. Add one new center joined to any ten labels among the remaining twelve, padding with isolated labels as needed. The forced order of centers gives an exact isomorphism key, leaving precisely the candidates above. A host needs at least eleven active vertices to contain the largest tree.

[wide.cpp](wide.cpp) makes the first move depend on the complete request. For each of the 235 shapes of order eleven, maintain a table of 47 rows and 33 bits per row. A bit records an unresolved choice of the trees of orders seven and five, with the unique order-three tree implicit. The row specifies the order-nine tree.

1. First try placements leaving a twenty-edge remainder admitting the ordered star-deletion key. If the key occurs among the 572 known universal children, every bit is resolved at once. Otherwise compute every compatible suffix by enumerating the next placements. Different placements can resolve different bits, so union their contributions.
2. For each row with unresolved bits, revisit the original graph and try **every pair of disjoint placements** of the order-eleven and order-nine trees. There is no deletion-key constraint in this pass. When the second tree is a star it may be placed first.
3. A twelve-edge remainder is handled by the [same exact suffix search](ELEVEN.md) used for the eleven-test result. The masks are cached under complete relabelled adjacency triangles. Any remaining bit disproves universality. The program rechecks each reported negative by a direct search with no caches.

The fast pass can only resolve choices it actually witnesses. The unrestricted second pass is essential because the twenty-edge remainder need not be universal, or even admit the star-deletion key. The handpicked order of the first few shapes is a performance heuristic. All shapes are checked before acceptance.

## Replay

Use C++17 with the GCC or Clang integer bit builtins.

```sh
c++ -std=c++17 -O3 wide.cpp -o wide
./wide > univ11.txt 2> wide.log
```

The original run took about twenty minutes on one core. To stop after all active sizes through 11 or 12, pass that number as the sole argument. The full output contains one representative per accepted isomorphism class, ordered by active size and then by the deletion key. Each row gives thirteen decimal adjacency masks. Bit $u$ in mask $v$ records edge $uv$. The uncompressed output was 668,716 bytes with SHA-256 `4e9c54621a679c17b4947bd812fb1380ce25b19a0bb339cf1a9737b81e053dfd`.

Every log line starting with `-` gives a rejected candidate, a vertical bar, and the four tree parent words in decreasing order, with the three-vertex path implicit. See [the notation](ELEVEN.md). The log also contains progress and timing lines.

The size-eleven result agrees with the [independent edge-subset calculation](FOREST.md). All 3,130 graphs from the earlier sufficient test occur verbatim in the positive output. The [subdivided-star check](HUBS.md) independently tests a necessary condition on every accepted graph and reconstructs the candidate counts. These checks leave the larger positive counts dependent on the placement calculation. No claim is made for more than thirteen active vertices.
