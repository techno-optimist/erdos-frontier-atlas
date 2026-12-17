# A fifth low row for the odd packing

**45 pairs with every other order free.** The [list](fifth.txt) contains 39 spanning shapes and five 17-trees. In 36 pairs the 17-tree is number 23735, a center joined to four vertices with three leaves each. The list is disjoint from the [earlier 183 pairs](window17.md).

Take any packing through order 17 in the odd half $H_{17}$. Use the same idea as the earlier test, with one more row. At the spare label 17 and labels 16 down to 12, the masks of the neighbors in columns 0 through 4 are now 0, 1, 3, 7, 15 and 31. Write $a$ for the part of these masks owned by the 17-tree.

The last five rows give five independent vertices of the requested 17-tree. Their full neighborhoods lie in at most five columns. As before, record the multiset of column masks padded with empty columns. Test every choice of nonempty submasks in those five rows whose column multiset occurs this way. In particular, the pattern of the actual packing is tested.

Here we group **all** the smaller odd trees together. Permute the six row labels in this group, keeping the 17-tree fixed. Every permutation that avoids $a$ preserves edge disjointness. Sort the resulting six combined masks. Each resulting signature describes a usable graph up to relabeling. We require that for every tested pattern some such graph can be placed in the complement of one of the [three even hosts](rows3.md), leaving exactly the requested spanning tree. This suffices regardless of which packing the smaller odd requests supply.

## Replay

Verify the three host prerequisites first. With C++17 and Python 3.9 or later, run from the repository root in Bash or Zsh.

~~~sh
set -o pipefail
s=experiments/codex-nineteen-20261216/escape3
c++ -O3 -std=c++17 -Icertificates/erdos-743-parity "$s/fifth.cpp" -o /tmp/low_five
/tmp/low_five --emit < "$s/fifth.txt" | python3 -IB "$s/check_fifth.py" "$s/fifth.txt"
~~~

The [generator](fifth.cpp) tests the conditions itself. Its optional `--search` mode prints just the pairs it can handle from a supplied list. In `--emit` mode it sends the trees and successful injections to a [second reader](check_fifth.py). The reader reconstructs the upper graphs, checks the actual edge differences and recognizes the spanning shapes by trying every root. It assigns the neighbors of selected low vertices directly to columns and checks the permutations again. It uses the generator's catalogue labels.

The list is plain text with zero-based [catalogue](../../../certificates/erdos-743-parity/trees.hpp) indices. Its SHA-256 is `da334d13f61b55ef3bd3de055429185f6b52850d6900f33b0efa4351005160e8`.

The replay checked 583 injections and 1,877 row patterns across the five distinct 17-trees. A test changing an image to repeat a vertex failed the second check. In discovery, increasing the width again to six and retaining the two groups gave the same 45 successes on the tested residual list. This comparison gives no exclusion at other widths.
