# Ten points and at least 26 unit circles

The independently generated file `n10m26.jsonl` contains **1,264 classes with 26 triples, two with 27, and none with 28 or more**. Every realization by ten distinct points and at least 26 distinct unit circles yields one of these classes. This enumeration alone proves a(10) ≤ 27. Improving the bound requires additional exclusions. A surviving class need not be realizable.

The mathematical rules follow [fransys, PROOF.md §§1–2](https://github.com/fransys-code/unit-circles-nine-points/blob/main/PROOF.md). Section 4 reports 1,172 plus two survivors from 51,567 nine-point parents. Our run gives 1,264 plus two from 78,445 parents. The public [generator](https://github.com/fransys-code/unit-circles-nine-points/blob/main/generate.py) ends at nine points with at least 20 triples. The [project README](https://github.com/fransys-code/unit-circles-nine-points/blob/main/README.md) says the original search programs are unpublished. We have no complete list for the reported 1,174 classes, so we cannot identify which classes account for the numerical difference. Our calculation retains the full set of 1,266.

## Why the enumeration covers all realizations

1. **Choose triples.** Choose three incident points on each circle, even if it contains more. Distinct circles cannot yield the same triple. A pair of points admits at most two unit-circle centers. Each pair thus occurs at most twice, which bounds the number of triples by 30. Points must be distinct from each other and centers from each other. A point may coincide with a center.

2. **Delete a minimum-degree point.** In a structure with k points and t triples, its degree d satisfies kd ≤ 3t. Deletion leaves at least t − floor(3t/k) triples, a nondecreasing function of t, and preserves realizability. Starting at 26 on ten points gives minimum counts 3, 6, 9, 13, 19, 26 on five through ten points. The five-point seed examines all 1,024 subsets of the ten triples.

3. **Reverse the deletion.** Each new triple joins the new point to an old pair occurring at most once. These pairs form a simple graph of maximum degree two on the old points. For a parent with s triples choose d edges, where s+d reaches the threshold and kd ≤ 3(s+d). Every old point's old degree plus its graph degree must reach d. The main generator decides each vertex's later neighbors once. At any step 2 times the remaining edge count must be at least the sum of the remaining degree deficits and at most the available degree capacity. The alternate generator chooses subsets of admissible pairs directly and checks minimum degree only after choosing the subset. Both cover every required extension.

4. **Identify relabelings.** Each point starts with the same color. Refine by its current color and the sorted multiset of pairs of colors occurring with it in triples. When refinement stalls, choose a smallest ambiguous color, breaking ties by color order, and individually distinguish every possible point of that color in separate branches. Relabeling permutes the search tree and preserves its set of leaf codes. Take the least leaf code. For i < j < k, bit C(k,3) + C(j,2) + i records the triple. The complete code fits in 120 bits. Equal codes exhibit an isomorphism. No probabilistic hash decides equivalence.

## Exact rhombus test

Start a graph on all point and center symbols with the incidence edges. For distinct opposite vertices a,b and distinct opposite vertices c,d of a unit four-cycle, the two intersections of the unit circles centered at a and b are c and d. Reflection in their common midpoint gives a+b=c+d.

Apply these linear equations over the rationals. An edge cannot vanish. Two edges cannot be proportional by a factor other than ±1. Two distinct points or two distinct centers cannot coincide. Any difference equal to an edge vector up to sign is itself a unit edge. A nonzero rational multiple of an edge proves distinctness, including across types. Apply the four-cycle rule again after adding consequences. Each contradiction excludes a realization.

The C++ implementation solves initial equations along a spanning forest of centers joined by shared pairs. Each edge outside the forest contributes its original equation. To impose a relation r, eliminate coordinate p with r[p] nonzero. Each symbol row v becomes |r[p]|v − sign(r[p])v[p]r with coordinate p removed. This is ordinary substitution with the same nonzero scale on all rows. The scale cancels from every test. A new relation strictly lowers dimension. Rebuilding edges from the original incidences suffices because inferred equalities survive further substitution.

The test also passes down to restrictions. Every linear consequence in a smaller structure remains valid after adding more incidences. A distinction established by a nonzero multiple of a unit edge can disappear only if that edge becomes zero, itself a contradiction. Thus a contradiction in a restriction also rules out any extension, even when considering the filter alone.

After every elimination all coefficients have absolute value at most 8,191, or the program divides out a common factor and checks the bound again. If that fails the program stops. Initial forest coefficients are bounded by the number of centers. Each intermediate elimination entry has absolute value at most 8 × 8,191², within signed 32-bit range. Direction comparisons use exact cross products within the same bound. Hash collisions lead to full coordinate comparisons.

## Reproduction

From this directory, `python3 -IB check.py` and `python3 -IB check_parents.py` build their own temporary generators. The first regenerates the ten-point census, checks its digest, then runs the independent acceptance and isomorphism tests. The second checks the nine-point parents. For comparisons with an existing census file, use the explicit arguments below.

Use a C++17 compiler supporting 128-bit integers and Python 3.9 or newer. The implementation has no package dependencies. Each output line is one JSON array of triples with zero-based point labels. Records are ordered first by triple count, then by the integer code.

```sh
set -o pipefail
clang++ -std=c++17 -O3 -Wall -Wextra -Wpedantic census.cpp -o census
./census 9 20 9 > n9m20.jsonl 2> n9m20.log
./census 10 26 8 > n10m26.jsonl 2> n10m26.log
./census 10 26 8 --pairs 2> n10m26-pairs.log | cmp - n10m26.jsonl
python3 -B check.py 10 n10m26.jsonl
python3 -B mutations.py
```

The third numeric argument selects the last level at which to deduplicate before filtering, allowing raw and distinct candidate counts to be audited. Later levels deduplicate after filtering to conserve memory. The nine-point benchmark reproduces every candidate and survivor count in §2.2. The two ten-point runs agree byte for byte. A separate full run with Clang's undefined-behavior sanitizer (`-O2 -fsanitize=undefined -fno-sanitize-recover=undefined`) produced identical bytes and no diagnostic.

| Points | Minimum triples | Survivors by triple count, low to high | Total |
|---|---:|---|---:|
| 5 | 3 | 3, 4 | 7 |
| 6 | 6 | 20, 6, 2 | 28 |
| 7 | 9 | 310, 111, 21, 5 | 447 |
| 8 | 13 | 19,073, 3,944, 351, 22, 1 | 23,391 |
| 9 | 19 | 76,748, 1,675, 22 | 78,445 |
| 10 | 26 | 1,264, 2 | 1,266 |

| Triples on ten points | Generated with repetitions | Passing with repetitions | Distinct survivors |
|---|---:|---:|---:|
| 26 | 12,911,348 | 3,126 | 1,264 |
| 27 | 316,439 | 2 | 2 |
| 28 | 3,559 | 0 | 0 |
| 29 | 27 | 0 | 0 |
| 30 | 3 | 0 | 0 |

SHA-256 of `n10m26.jsonl` is `b05660e36dd9ec5e1b68d7bb8275ddb8cd7b502ccee9126bf985df67111844a2`.

## Audit of rejected and accepted candidates

The optional second C++ implementation in `audit.hpp` constructs the equations of all original four-cycles directly, then computes a full Gauss–Jordan reduction with integer row operations. It uses an ordered map of normalized directions. It rebuilds the entire matrix when it discovers another independent four-cycle equation. The code stops on a coefficient bound failure or a discrepancy with the original filter.

All products of row entries use factors of absolute value at most 30,000, so one elimination entry is at most 1,800,000,000 in absolute value. After each elimination the code divides out common factors as needed and checks that bound on the factors for the next step. The least common multiple of pivot denominators is limited to 10¹². One symbol coordinate is therefore at most 3 × 10¹⁶ in absolute value, leaving room for signed 64-bit differences and sums.

Use the direct pair-subset generator with audit threshold zero to disable pre-filter deduplication. This compares the two filter decisions on every generated extension, including repetitions. It still uses the same five-point seed and canonicalizer.

```sh
set -o pipefail
clang++ -std=c++17 -O3 -DCENSUS_DOUBLE_CHECK census.cpp -o census-double
./census-double 10 26 0 --pairs 2> n10m26-double.log | cmp - n10m26.jsonl
```

The two filters agreed on **all 17,798,860 decisions** across the six levels. With repetitions, 17,562,295 candidates failed and 236,565 passed. At ten points alone there were 13,231,376 decisions and 3,128 passes. All per-level raw and distinct survivor counts matched the main run, as did every byte of the final file.

## Independent checks and attribution

An additional local implementation, `check.py`, rebuilds the full system of square equations over Python fractions at each round. It accepts all 1,266 survivors. A separate permutation-invariant walk count followed by direct backtracking on tied signatures confirms pairwise nonisomorphism. All 1,266 shuffled relabelings return the same codes. The Python and main C++ implementations also agree on 600 seeded random inputs.

Both published checkers accepted **all 1,266** cases. The published C++ checker also accepted all 78,445 nine-point parents. The independent walk-count and backtracking check in `check_parents.py` found 73,159 invariant buckets and resolved 11,644 tied pairs, confirming that all 78,445 parents are pairwise nonisomorphic. The difference in reported totals remains unexplained.

These optional comparisons ran after both local implementations were written. To repeat them, place the unchanged [upstream Python checker](https://github.com/fransys-code/unit-circles-nine-points/blob/main/rhombus.py) and [upstream C++ checker](https://github.com/fransys-code/unit-circles-nine-points/blob/main/rhombus.cpp) under `scratch/fransys/` with their MIT license. The comparison scripts check Git blob IDs `3dde228f0c3ce10a12b03587a54c10bb2b240ed4` and `9619506be980241051283d6694048d1c799da6a6` respectively before running the code.

```sh
python3 -B check_parents.py
python3 -IBu compare_upstream_cpp.py
python3 -IBu compare_upstream.py
```

All 12,660 point deletions and 32,918 triple deletions passed the local filter. Every deletion within the benchmark thresholds appeared in the corresponding census. The two local filters agreed on 249 admissible one-triple replacements, accepting ten and rejecting 239. The input parser rejected all nine malformed records.

All 22 published [nine-point cases](https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/structures_9_points_21_triples.json) match the 21-triple classes in `n9m20.jsonl`. The comparison extracted only the triple lists from each record.

For optional comparisons, `--external path.json` accepts a JSON array of triple lists. The 16 undecided cases from [fransys, ten-point data](https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/undecided_10_points_26_triples.json), extracted from the structures field in source order, map to zero-based rows 791, 274, 523, 765, 958, 20, 0, 1160, 86, 521, 1078, 1189, 940, 695, 1249, 1251. The comparison data are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Neither reference cases nor upstream code are input to generation.
