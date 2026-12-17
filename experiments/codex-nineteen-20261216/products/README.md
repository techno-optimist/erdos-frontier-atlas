# Two independent counts of the products

**15,461,643,080 pairs with a proof** out of 15,461,833,695 (99.99877%). For each such pair every choice of the smaller trees is allowed. A complete row means that one nineteen-tree works with every seventeen-tree. A complete column is the converse. These are counts of shapes, without labeling weights. They include the earlier twelve high-degree columns.

| Replay | Seeds | Products sent | Outer injections | Inner injections | Pairs covered |
|---|---:|---:|---:|---:|---:|
| [Short](small.txt) | 4 | 4 | 54,565 | 77,881 | 2,458,109,929 |
| [First 120](middle.txt) | 278,269 | 274,639 | 66,411,067 | 237,792,732 | 15,391,228,566 |
| Same seeds with 250 destinations | 278,269 | 272,100 | 55,516,377 | 233,320,759 | 15,428,992,464 |
| [Targeted](focused.xz.txt) with 250 | 515,165 | 508,996 | 62,262,373 | 244,670,023 | 15,454,049,791 |
| [Joint](direct.xz.txt) with 250 | 702,342 | 696,173 | 63,987,051 | 248,183,964 | 15,459,522,293 |
| Same joint seeds with 505 | 702,342 | 629,588 | 48,451,114 | 230,071,235 | 15,461,119,177 |
| [Wider](joint505.xz.txt) with 505 | 755,472 | 682,442 | 48,631,985 | 230,332,618 | 15,461,468,480 |
| [Extended](second505.xz.txt) with 505 | 816,526 | 743,298 | 48,740,885 | 230,479,173 | 15,461,643,080 |

The final row has **291,064 complete rows** and **37,231 complete columns**, leaving **190,615 pairs** without a witness here. Both readers agree. The two preceding rows are checkpoints within that replay. With more destinations, the same seeds can generate fewer products because early successes can make later products redundant.

Both readers counted **40,768 complete rows**, **178 complete columns** and **70,605,129 pairs still without a witness here** with the original 120 destinations. A seed may give no useful product with the particular destinations being checked. These are lower bounds for packing, with no impossibility claim for any remaining pair. The gap count measures only this replay.

## A smaller rectangle with no gaps

The [two trees with few leaves](limited/README.md) have a shorter replay of their own. With at most five leaves each, the orders 19 and 17 give 3,712 rows and 1,782 columns. Only 10,299 instructions suffice for all 6,614,784 pairs. The version with at most four leaves on each side needs 1,259. These checks accept no columns in advance. Separate replays cover [all 121,566,908 subcubic pairs](limited/subcubic.md) and [all 83,848 pairs of spiders](limited/spiders.md).

## A second search with 250 destinations

The [additional seed list](focused.xz.txt) contributes 236,896 words. With the first list, both readers report **7,783,904 unresolved pairs**, 73,687 complete rows and 4,849 complete columns. The checks of the enlarged lower proof and of the seed trees are complete. At the end of the first 278,269 seeds with this bank there were 45,544 complete rows, 766 complete columns and 32,841,231 gaps.

The extra words are Base64 of XZ. Decoding gives 4,737,920 bytes of text with SHA-256 `e252a588d3b6388bf4ca1909cf809290e85a7d293ed4deddc7061d707ff2bb21`. The [driver](check.py) reads the text and joins it after the original words in memory. The combined file has 326,314 nineteen-first words and 188,851 seventeen-first words. The first command checks these trees, the input digests and the format of the destinations. The second checks the lower proof for these destinations and replays the larger product calculation with both readers.

~~~sh
python3 -IB check.py --focused --words
python3 -IB check.py --focused --threads 4
~~~

The [search notebook](search.md) explains the choice of seeds, including some less successful experiments.

## Searching for both trees together

The [joint search](direct.cpp) and a deeper round of sampling add another [187,177 words](direct.xz.txt). The full input now has **702,342 seeds**, of which 418,649 start with order 19 and 283,693 with order 17. The search left **2,311,402 pairs** across 113,977 rows and 28,074 columns. The replay verified both checkpoints and the combined total. All the seed trees and the lower proof for the 250 destinations passed. The latest file expands to 3,743,540 bytes with SHA-256 `0e3f2d72ed953e9c57fdfda228d74c344a6cb250482034f1358973a29486dd1c`.

~~~sh
python3 -IB check.py --direct --words
python3 -IB check.py --direct --threads 4
~~~

The large run checks the earlier prefixes along the way. A witness can be credited to an earlier prefix only when its actual placements were already available at that point. The [search notebook](search.md) gives a short experiment for any two tree indices.

## 505 destinations

The [wider seed file](joint505.xz.txt) adds 53,130 placements. There are now 755,472 seed words, with 445,326 nineteen-first and 310,146 seventeen-first. The new file expands to 1,062,600 bytes with SHA-256 `e3b6fc6e5f4b580050c7800e3c1873dc5f80a27af50e28da2a97898bd773836b`. The destination list, its lower proof and all the seed trees passed their separate checks.

The [second search](second505.xz.txt) adds another 61,054 placements, bringing the total to 816,526 words. Of these, 491,855 remove the 19-tree first and 324,671 remove the 17-tree first. The new file expands to 1,221,080 bytes with SHA-256 `158f5de3ba35b107b54f6130011534b60531e3b4bbeafac2e146381a06fa3a60`.

Both readers found 714,518 gaps after the original 702,342 seeds, 365,215 at 755,472 and 190,615 at 816,526. There were 245,692 complete rows and 27,959 complete columns at the first checkpoint, 276,593 and 32,411 at the second. The first comparison streamed the two batches consecutively, comparing the final count in the driver. The published driver also passes that expected count to the independent program. In the full replay with `--extended --gaps` both readers also agreed on **each of the 190,615 pairs** after translating between the catalogues. The [digest of that list](after.md#digests) is the starting point of the [further searches](after.md). See [the combined count](union.md) for their overlap with other proofs.

~~~sh
python3 -IB check.py --wide --words
python3 -IB check.py --wide --threads 4
python3 -IB check.py --extended --words
python3 -IB check.py --extended --threads 4
~~~

The `N19v2` stream uses the same two markers here. They request counts at 702,342 and 755,472 seeds, including the latter even when it is the last seed in the file. The readers also check the final totals after the end marker.

## Pick two trees

Open [the offline page](pairs.html) locally. The last three seeds in the short test each offer eight outside and eight inside choices. The triangle has a square for every edge. Move around with the arrow keys or point to an edge to see which tree uses it. Download the edge list for any of the 192 combinations. Smaller trees are stars in the drawings. The lower certificates establish the broader choice of arbitrary smaller trees.

[The example generator](examples.cpp) selects actual images, favoring trees with different diameters and degree patterns. To compare its output with the embedded data and run the [independence test](pairs_check.js), use these commands in this folder.

~~~sh
c++ -std=c++17 -O3 examples.cpp -o /tmp/atlas-examples19
/tmp/atlas-examples19 small.txt ../destinations/bank120.txt | cmp - <(grep '^const EXAMPLES=' pairs.html)
node pairs_check.js
~~~

The comparison uses process substitution in Bash or Zsh. The JavaScript test checks every exported edge list. It verifies tree shapes by minimizing rooted words over all possible roots. Changing one selector must preserve the other shape. It also checks vertex spacing and rejects a wrong edge owner and damaged images on both sides.

Optionally run `python3 -IB pairs_browser.py` with Playwright and Chromium installed. The [browser test](pairs_browser.py) exercises downloads, selection and keyboard navigation at five widths offline. Use `CHROMIUM_PATH` to point it to an existing browser.

## What one seed means

Start with $H_{19}$ on the labels 0 through 18, where distinct labels are adjacent exactly when their sum is below 19. A nineteen-character word is a compressed way of naming a middle graph $G$. Its characters give parents in the alphabet `0123456789ABCDEFGHI`. A root points to itself. A dash means the vertex is absent from this tree. Delete the tree edges and discard isolated vertices. The result is $G$.

* No dashes means a nineteen-tree was removed, leaving 72 edges. Any injection of $G$ in $H_{19}$ leaving a nineteen-tree supplies a row. Any injection of a verified 56-edge destination in $G$ leaving a seventeen-tree supplies a column.
* Two dashes means a seventeen-tree was removed, leaving 74 edges. Put the seventeen-trees on the outside and the nineteen-trees on the inside.

For example, `0HGFEDCBA8765432100` gives $H_{17}$ after isolated labels are removed. In this one case the earlier proof already gives every column.

For a fixed middle graph we can compose any outer placement with any inner one. Thus the product of the two lists works for **every** smaller request. A pair is credited once even if it occurs in many products. The seed only helps us find the graph. A positive record must show an actual edge partition. The [encoder](encode.cpp) converts temporary search graphs into words and is unnecessary for replay.

## Replay

Use Python 3.9 or later, a POSIX system and a C++17 GCC or Clang compiler with 32-bit `int` and 8-bit bytes. Both readers keep one bit per pair. Allow at least 5 GB of available memory, even for the short test. The large binary witness stream flows through a pipe. Avoid saving it to disk.

~~~sh
python3 -IB check.py --small
python3 -IB check.py --threads 3
~~~

The [driver](check.py) verifies the [lower destinations](../destinations/BANK.md), checks the tree numberings, runs controls and pipes the positive witnesses between readers. It checks the destination list against its digest before and after use. Pass `--products-only` to assume the verified list when testing changes to the readers. Both runs require the stated pair counts. The first full replay took about 29 minutes with three producer threads and one separate reader on the test machine. The seed file has SHA-256 `c4dfe29e20c5cbd7c16b3fc6e1c33b0d17d11eb0baf4c47c415c37f195e2875a`.

Two separate earlier results are prerequisites. Run the [parity replay through 18](../../../certificates/erdos-743-parity/README.md) for $H_{17}$ and for the complementary even orders, and the [three checks for the twelve columns](../../codex-tree-lab-20261216/packing/branches19.md#replay). No other shortcut is used here. In particular, the [flexible division into two hosts](../escape/README.md) and the [new trades](../double.md) are outside these counts.

## What each reader checks

[The producer](replay.cpp) generates unlabelled trees by extending smaller trees by one leaf. It identifies shapes by sorting rooted words at the tree center. It searches the middle graphs using the earlier embedding routine. The [inner search](images.hpp) groups destinations by prefixes of their independent-vertex neighborhoods. The first seven vertices form a clique with degrees 14 through 8. After placing them, intersect their remaining neighbor sets to place each next vertex. Each offered injection is checked by fresh subtraction before the product can contribute to the printed count. The [matrix](grid.hpp) can change orientation by transposing blocks in place. This is a speed optimization.

[The independent reader](independent.cpp) reads the destination list and actual injections. It maps whole neighbor sets, verifies containment and subtracts them. The numbers of edges are fixed, so requiring connectedness on the correct number of incident vertices suffices to recognize a tree. It uses [a separate ranking](rank.hpp) by the unique centroid of an odd tree. The branches there have order at most half the order rounded down. Recursively enumerate rooted types through size nine as multisets of smaller types. Count forests of mass $m$ from types $i$ onward by skipping type $i$ or taking a copy of it and reducing $m$ by its size. This gives a rank for every branch and for the multiset at the centroid. The twelve high-degree columns are recovered as forests of mass 16 with at least thirteen branches. The independent matrix always has the nineteen-trees on the rows.

[The numbering test](ranks.cpp) compares the two catalogues on all 317,955 nineteen-trees and 48,629 seventeen-trees, then reverses each labeling and checks the rank again. It compares all twelve high-degree ranks. The producer also tests overlap, a rectangular transposition with padding, a strict seed and five damaged seeds.

## Stream format

All labels are zero-based. The header is the ASCII text `N19v1` followed by a newline. Each product begins with a single tag.

* `X` removes a nineteen-tree first and `Y` a seventeen-tree first. The next byte gives the middle order. One three-byte little-endian adjacency mask follows per middle vertex.
* `H` uses the fixed $H_{17}$ shortcut without transmitting adjacency masks.
* An `A` is followed by the image of every middle vertex in the outer host, one byte per vertex.
* A `B` is followed by a two-byte little-endian destination number and one image byte per destination vertex.

Each product has one or more `A` records, then one or more `B` records unless the tag was `H`, then a period. The stream ends with an exclamation mark and immediate end of file. No tree number is supplied to the reader.

With the 250 destinations the driver requests `N19v2`, the same format with two extra separators `|` between products or before the final exclamation mark. These ask the second reader to count its own matrix after 278,269 and 515,165 seeds. No placements or counts are carried by the separators. The driver compares both prefix totals with fixed expectations and also compares the final numbers of full rows, full columns, covered pairs, products and injections from the two runs.


## Comparing the remaining pairs

For the 505-destination runs, add `--gaps` to check the identities of the unresolved pairs as well as the totals. The first program reads the missing bits in its current orientation. The independent verifier uses its own numbering throughout the proof, then reads the complement of its matrix. [The translator](ranks.cpp) constructs a bijection only after that work, using two labelings of every tree.

The [driver](check.py) rejects wrong lengths, duplicate or out-of-range entries and any difference between the translated lists. It prints the SHA-256 digest of the common sorted list. Each line consists of the order-19 catalogue number, a space, the order-17 number and an LF, using zero-based decimal numbers in ASCII. The lists stay in memory. Their entries describe this particular computation, so even a matching gap can have a proof by other means.

Run `python3 -IB test_reports.py` for [small controls](test_reports.py) covering both orientations, partial machine words and four deliberately incorrect reports.

## Combining proofs

[Where the proof stops](frontier/index.html) shows a pair from each unresolved group. The [counting note](union.md) describes the exact input and how to remove overlap with the other proofs.

## Individual placements

[One list](singles.txt) supplies 452 pairs by catalogue number, with both trees explicitly placed. Run `python3 -IB singles.py` here to recover the trees independently of the parent words, compare shapes, subtract both edge sets and check the remainder in the verified destination list. Add `--subcubic` to replay [15 further pairs](../hinge/SUBCUBIC.md) by adaptive placements. The combined run checks 467 distinct pairs. These may overlap the product counts. The [restricted readers](limited/README.md) also accept a degree-three filter (`subcubic`) and can report uncovered pairs in the original two numberings.

## Reopening individual pairs

[Three further searches](after.md) use a sparse representation of the remaining question list. The second one uses the [changed even host](../escape3/finish.md), so an upper placement can move edges between the two halves. The stages can be checked in minutes from an exact incoming list. Generating that list from scratch requires the long replay. Add `--progress` to `check.py` for counters during a long run.
