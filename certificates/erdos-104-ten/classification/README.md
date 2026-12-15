# The two incidence patterns at 25 circles

**Claim.** Suppose ten distinct points admit 25 distinct unit circles, each containing at least three of the points. Each of these circles contains exactly three. Up to relabeling, the family of triples is one of two patterns. Both occur.

| Zero-based census index | Sorted point degrees | Certificate |
|---:|---|---|
| 252420 | 5, 6, 7, 7, 7, 8, 8, 9, 9, 9 | [First pattern](../examples/witness25.json) |
| 252421 | 6, 6, 7, 7, 7, 7, 8, 9, 9, 9 | [Second pattern](../examples/witness25-second.json) |

The classification concerns incidences. One pattern can have several noncongruent geometric realizations, as [the lower-bound note](../examples/LOWER.md) shows.

## Replaying the computation

From this directory use Python 3.9 or later and a C++17 compiler with 128-bit integer and bit-count support, such as GCC or Clang.

    python3 -IB classify.py

This builds temporary programs, generates the incidence census, filters every record, checks the outstanding cases and verifies both witnesses. It streams the census through memory. The first pass can take several minutes.

    python3 -IB classify.py --quick

Two damaged maps are tested in every mode. An invalid permutation and a single sign error must each fail for the expected reason. The full command prints `"patterns_at_25":2`. Shortcuts report `null` in this field. An optional check with `python3 -IB supplemental.py` independently verifies the 1,548 orders, integer certificates and nine transfers with the [second implementation](../review/README.md).

The quick check assumes that [cases.json](cases.json) lists all survivors of the incidence census and initial filter. It repeats the remaining proofs and both witness checks. Alternatively `--packed PATH` reads a previously generated census of 15-byte little-endian masks compressed with gzip. Each bit with index C(k,3)+C(j,2)+i represents the triple i<j<k. The checker compares the decoded stream against the same digest as the full run. Only the default command repeats census generation.

The optional command `python3 -IB supplemental.py` uses [the alternate review code](../review/README.md) to compare an independent prefix enumeration with the sweep for record 387843. It checks its arc sums by inclusion and exclusion, rechecks the nine transfer ranks with rational elimination and tests the extra pair-collision branches by prefix enumeration. This shares the linear reductions and survivor list with the primary verification.

## 1. Enumerating all candidates

Keep three points on each of the 25 circles. The [incidence argument](../CENSUS.md) and [rhombus rule](../ORDER.md) apply unchanged. If a template has k points and t triples, deleting a point of minimum degree leaves at least t−⌊3t/k⌋ triples. Starting with 25 at k=10 gives thresholds 3, 5, 8, 12, 18, 25 at k=5,…,10. Run the same census program with `10 25 8 --ties`.

At the last two levels the generation step uses an invariant choice among minimum-degree points. For a candidate point, the score is the sum over its incident triples of (ab)²+a+b where a,b are the final degrees of the other points. Choose a point minimizing the pair of this score and its number of distinct neighbors, among minimum-degree points. Keep all ties. This selection is invariant under relabeling. Every realizable template has a selected deletion, whose parent remains realizable and meets the preceding threshold. The check therefore preserves coverage.

| Points | Threshold | Surviving classes at or above threshold |
|---:|---:|---:|
| 5 | 3 | 7 |
| 6 | 5 | 48 |
| 7 | 8 | 934 |
| 8 | 12 | 69,433 |
| 9 | 18 | 1,229,173 |
| 10 | 25 | 429,954 |

The last line comprises 428,688 classes of size 25, 1,264 of size 26 and two of size 27. Records are ordered by size and by canonical mask within size. The uncompressed JSONL SHA-256 is `b9935c02577061f9535405e8108566dbdc4438f6a144c7a49598e703a6dcd74a`.

## 2. Short linear dependencies

[screen.cpp](screen.cpp) reuses the exact initial reduction in the census program. At each step all symbol rows have the same nonzero coordinate sum. The program checks this directly. Every difference therefore has sum zero, so omitting the last coordinate is injective on differences and preserves every linear relation among them.

Retain a list of the formal unit differences up to sign, removing duplicates. A zero unit difference or unequal proportional magnitudes give a contradiction. Seek relations on three or four distinct labels by taking signed minors of a matrix of two or three independent columns. For the three-term case, a nonzero two-by-two minor fixes two independent rows. If adding every other column gives determinant zero on the three rows, the three cofactor coefficients from the two chosen columns give a relation on all columns. For the four-term case, start with a nonzero three-by-three minor and check the candidate relation on every column.

In a relation Σ cᵢuᵢ=0 with each uᵢ unit, the largest |cᵢ| cannot exceed the sum of the others. At equality every smaller signed term points opposite to the largest one, so impose one such pair equation. For four equal magnitudes, branch on all three pair cancellations by the [four-term rule](../ORDER.md). Each imposition simply eliminates a coordinate, and all required branches are retained unless contradicted. A branch is left open if it exceeds the implementation limits.

The census bounds the absolute values of stored symbol coefficients by 8,191. Each difference coordinate has magnitude at most 16,382. The four-term determinant expansions have magnitude at most 24·16,382⁴ < 2⁶³. The lower-order products are smaller. Signed integer arithmetic thus suffices. Hashes below are computed modulo 2⁶⁴, with explicit verification of all equations they suggest.

## 3. Sign sweep

At a branch left by the preceding reductions, find six-term zero sums by matching signed triples. Test each candidate equation by full integer addition. If a six-term zero sum includes an antipodal pair, its remaining four terms must cancel in pairs. For each of the 15 matchings, a pair sum can be proved nonzero because it is a nonzero multiple of a known nonzero difference. When that test alone does not rule out a matching, impose its three equations and rerun the short-dependency test. Use a six-term row only if every matching has been ruled out. Retaining at most 128 rows weakens the test and preserves all realizations.

The [six-sign argument](../ORDER.md) now applies. A retained row has two, three or four positives at any initial cut. This is equivalent to saying no five of its terms lie on one side. Check each such set of five once all its labels have been assigned. An assignment and its global complement share exactly the same possible single-label flips. Select a pivot minimizing the number of allowed first crossings and enumerate all corresponding starting cuts up to global negation.

As the line turns, a row's positive count must continue through 2,3,4 or 4,3,2. A repeated label crosses twice together. For each row scoring three, record the sign required at its next crossing if it has already had a crossing. This must be the same pre-crossing sign as at its preceding crossing. The program stores these requirements in two bit masks. At every step it checks the count bounds as well. If no path flips all the labels once, the branch is impossible. Any work limit leaves the template open for further checking. The replay rejects an unfinished case.

The short-dependency and sweep tests eliminate 426,077 and 3,864 records respectively. Thirteen records remain. Twelve have 25 triples. Record 429937 is the same 26-triple case as record 1249 in the smaller census.

## 4. Transferring the exceptional 26-triple proof

The checker independently reconstructs all remaining unit-vector systems from their triples with [exact.py](../exact.py). For the 26-triple case it repeats the sweep and the full [upper-bound proof](../PROOF.md). That contradiction uses just the system's real linear relations, unit lengths and its verified nonzero pair sums.

Nine of the 25-triple records admit the same contradiction. Let W be the 20-row unit-vector matrix of the exceptional case. For each target template, V is its matrix and V′ is V permuted and signed by a proposed map in `TRANSFERS`. The checker verifies the map is a signed permutation and

    rank [W V′] = rank W.

Thus the column space of V′ lies in that of W. Any assignment to the target would yield an assignment satisfying the required linear relations of W. The checker also verifies every needed nonzero pair sum. Starting with provably nonzero differences, close the set by adding all pairs from any sextuple for which every matching has been ruled out. If a required inequality is still missing, assume equality, impose it by elimination and check that every resulting branch fails the basic sign sweep.

Six records transfer immediately. Four further assumptions of possible pair cancellation are excluded across the remaining three records.

| Target record | Additional pair sums proved nonzero, using its one-based labels |
|---:|---|
| 298157 | 5 and 8 |
| 316763 | 8 and 10, 1 and 10 |
| 349576 | 1 and 4 |

The conclusion uses a contradiction on the unit-vector labels. It does not require constructing a new circle on the original points.

## 5. Record 387843

This template gives 19 labels and 36 noncancelling six-term relations with distinct absolute labels. The basic sweep emits 1,548 orders. The six proposed signed permutations in `MAPS` are checked by the same rank test, and each preserves the blocked pairs. Applying them and reversing orientation gives 129 representatives. The program verifies coverage by comparing the union of their explicit images with the enumerated orders.

Each line in [proof387843.txt](proof387843.txt) specifies a zero-based order index and 180 integers, five per relation. They combine only the six-term product identities from [the Ptolemy proof](../PROOF.md). Both midpoint multipliers are zero. Every block coefficient must be nonnegative, and some positive coefficient must have both outer gaps strictly positive. The integer checker establishes this for all 129 representatives, including the weak-order interpretation from that proof.

## 6. Realizations and completeness of the incidence list

The checker verifies the two rational existence certificates, checks the point relabelings to records 252420 and 252421, and distinguishes the patterns by their degree lists.

There cannot be a fourth point on a listed circle. Suppose a fourth point belonged to it. Replacing any one of the three retained points by that point would again give a realizable 25-triple template. For each template define a relabeling invariant by replacing each triple by its sorted list of point degrees and then sorting the 25 resulting lists. For every one of the 2·25·7 choices of pattern, circle and outsider, at least one of the three possible replacements gives an invariant matching neither realized pattern. The checker tries all 350 choices.

One immediate consequence is **a(11) ≤ 33**. If 34 circles were realized, keep three incidences per circle. A minimum-degree point has degree at most nine and must have degree at least nine since a(10)=25. Delete that point. Each remaining point loses at most two triples, so all ten remaining degrees are at least seven. Both possible 25-triple patterns have smaller minimum degree, a contradiction.
