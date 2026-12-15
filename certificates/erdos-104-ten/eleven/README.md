# Eleven points carry at most 32 rich unit circles

**Claim.** Eleven distinct planar points carry at most 32 distinct unit circles through at least three points each. This computer-assisted upper bound uses the [ten-point upper bound](../PROOF.md) and the exhaustive [twelve-case shortlist at 25 triples](../classification/README.md). We use all twelve parents, so the final reduction of that shortlist to two realizable classes is unnecessary here.

## The minimum degree

If there are at least 33 circles, retain any 33 of them and choose three points on each. Each pair of points occurs at most twice. Removing a minimum-degree point leaves at most 25 triples. The minimum degree is therefore at least eight. The 33 triples have degree sum 99, giving precisely two possibilities.

* A point of degree eight can be deleted, leaving a 25-triple parent.
* Every point has degree nine.

In the first case a new point joins eight distinct old pairs. Each pair previously appeared at most once, each old point gains at most two incidences, and every final degree is at least eight. Trying every such subset of pairs in the twelve parents gives **261 extensions in 86 classes**. The exact [rational rhombus test](../check.py) rejects all of them.

Two related checks use the same rules. With 34 triples and minimum degree nine, all ten extensions in four classes fail. With 32 triples and minimum degree seven, all 1,289 extensions in 564 classes fail. A possible 32-triple example would thus require minimum degree at least eight. This step leaves that question open.

## Reducing the degree-nine case

Write c(i,j) for pair multiplicity. On the eleven points the deficits 2−c(i,j) sum to two at every vertex since 20−2·9=2. They form disjoint cycles, allowing a doubled edge for a missing pair.

Delete a point x and its nine triples to obtain a ten-point structure H with 24 triples. We show how to choose x and then a point y of degree seven in H so that H minus y has one of three degree lists. All multiplicities in the conditions on y are measured in H.

**A. Every pair is present in the original structure.** Exactly eleven pairs occur once. Each becomes missing under precisely one point deletion, namely deletion of the third point in its unique triple. By averaging, choose x so H has at most one missing pair. Two vertices of H have degree eight and eight have degree seven.

Choose y of degree seven with no missing partner and multiplicity two to both degree-eight vertices. Each degree-eight vertex in H has total deficit 18−16=2, so these last two tests rule out at most four degree-seven vertices altogether. A missing pair rules out at most two more. Thus at least four choices exist with no missing pair in H, and at least two with one. Deleting y leaves degrees five or six on nine vertices with sum 51.

**B or C. Some original pair x,x′ is missing.** Choose one of its endpoints for deletion. The surviving endpoint has degree nine and all other vertices have degree seven in H. We may choose the endpoint so some degree-seven vertex y has at most one missing partner in H.

Indeed, if no such y existed, every degree-seven vertex would have at least two missing partners. Its deficit is four, so it would have exactly two, with every other pair at multiplicity two. The degree-nine vertex has all pairs at multiplicity two. If both endpoint deletions failed, both resulting ten-point structures would therefore have all multiplicities even. Take any triple xab. The pair ab has multiplicity at most one after deleting x, hence zero. Its only original triple is xab, so deleting x′ instead leaves multiplicity one, a contradiction.

Deleting y lowers the degree-nine vertex to seven. Among the other survivors at most one further degree is seven, corresponding to the possible missing partner of y. All others are five or six. The degree sum is again 51.

| Case | Nine-point degrees | Ten-point degrees |
|---|---|---|
| A | 5³ 6⁶ | 7⁸ 8² |
| B | 5⁴ 6⁴ 7 | 7⁹ 9 |
| C | 5⁵ 6² 7² | 7⁹ 9 |

Superscripts denote multiplicities. These three cases avoid a general search through 24-triple parents.

## Generating every required extension

All three nine-point lists have 17 triples and minimum degree five. A further minimum-degree deletion leaves eight points and exactly twelve triples. Generate these 46,042 eight-point classes by the [ten-point census method](../CENSUS.md), using thresholds 3, 5, 8, 12. Restore a point of minimum degree five, retain the listed nine-point profiles, and use the [invariant tie rule](../classification/README.md) at nine points.

Restore y with degree seven. In A try every choice of two degree-six vertices to become the two degree-eight vertices. In B and C try every choice of one degree-seven vertex to become the degree-nine vertex. The degree change at each old vertex uniquely prescribes its degree in the graph of pairs joined to y. Each such degree lies between zero and two.

Among eligible choices of y in H, [regular.cpp](regular.cpp) retains all minimizers of an invariant score. The score at i sums c(i,j) times a weight of j. That weight depends only on the degree of j, its missing-partner count and the number of multiplicity-two partners of degree above seven. The unsigned arithmetic is modulo 2³² and all ties are retained. Hence every required H has at least one selected deletion. The code processes eight-point roots in batches of 200, so repetitions can remain across batches.

Finally restore x, making every degree nine. In A the missing pair of H, if present, must be joined to x. For both restorations the search tries every compatible graph on the old vertices. It chooses an unfinished vertex and enumerates every one- or two-element subset of its still available neighbors of the prescribed size. Each neighbor must have positive remaining degree. Saturated old pairs are unavailable. Removing the finished vertex and decreasing the chosen neighbors' remaining degrees gives the same problem on fewer vertices. A branch can stop if too few neighbors remain.

## Result of the regular search

Counts include repetitions. The ten-point test column counts extensions retained after the choice of y and before the linear filter. All eleven-point extensions pass through the same linear filter.

| Case | Nine-point inputs | Ten-point extensions | Ten-point tests | Ten-point passes | Eleven-point tests | Eleven-point passes |
|---|---:|---:|---:|---:|---:|---:|
| A | 609,621 | 382,870,140 | 133,111,115 | 3,195,369 | 118,274,758 | 64 |
| B | 1,313,370 | 21,576,401 | 6,080,747 | 186,828 | 12,790,726 | 0 |
| C | 550,422 | 14,678,856 | 9,893,051 | 75,476 | 2,347,891 | 6 |
| Total | 2,473,413 | 419,125,397 | 149,084,913 | 3,457,673 | 133,413,375 | 70 |

The [70 surviving records](regular33.jsonl) form five classes. The exact four-term check below leaves no branch for any of the 70. This excludes the remaining degree-nine case and proves the upper bound. The [run summary](summary.json) contains the branch counts and the SHA-256 digest of the survivor file.

## Verification

From this directory, with Python 3.9 or newer and a C++17 compiler as in [the classification](../classification/README.md), run

    python3 -IB prove.py

This first runs the full ten-point classification including every record at 25 or more, so it checks both hypotheses used here. It then regenerates the eleven-point search. The final line reports `"upper_11":32`. For a shorter diagnostic, `prove.py --quick` assumes both the ten-point shortlist and the eleven-point survivor list and reports `null` for the upper bound.

To run only the part conditional on the ten-point result and shortlist, use

    python3 -IB verify11.py

This checks the twelve parents, builds and runs the full regular search, compares its counts and survivor bytes, and checks every surviving record using [exact.py](../exact.py). The faster command below assumes that the stored regular list is complete. It repeats the extension and exclusion checks. Both modes test that the checker rejects a short survivor file, an incorrect degree and a sampled traversal.

    python3 -IB verify11.py --quick

The search copies the [census filter](../census.cpp) into a temporary namespace with room for eleven points, 36 triples, 47 symbols and 55 pairs. Its coefficient checks are unchanged. The 33-triple test needs 44 symbols, so the 64-bit adjacency masks suffice. The 120-bit canonical code is used only through nine points here. The implementation uses 64-bit signed counters for the large stages. Each branch retains up to 1,000 survivors. The replay fails if any branch exceeds this limit.

The exact four-term test uses the fact that four unit vectors summing to zero cancel in pairs. If the first two have nonzero sum, that sum fixes their unordered pair as the intersection of two unit circles, and the negatives of the other two form the same pair. If their sum is zero, cancellation is immediate. The checker tries all admissible pairings, repeats the linear deductions and requires that no branch remain. It performs this check on **every raw record**.

To report distinct classes separately, the verifier orders deficit cycles by size, tries all permutations of equal-sized cycles and all orientations and starting points of each cycle, and takes the least complete 165-bit code using Python integers. This exhausts the relabelings onto the fixed deficit graph. Every reported identification is checked by an explicit permutation.
