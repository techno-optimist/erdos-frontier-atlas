# Ten points determine at most 25 rich unit circles

**A003829(10) = 25.** Here $a(n)$ is the maximum number of distinct radius-one circles through at least three of $n$ distinct points in the Euclidean plane. The ten-point value is also 25 if one counts only circles containing exactly three of the points. Each of the 25 circles in our examples has exactly three incidences, and the upper bound applies to the more permissive convention.

This is a local, computer-assisted finite result for review, dated 14 December 2026. It leaves [Erdős problem 104](https://www.erdosproblems.com/104) on asymptotic growth open. The proof uses integer and rational decisions with elementary real geometry. It has not had external peer review or formal verification.

## Reproduce it

From the repository root, with Python 3.9 or later and a C++17 compiler supporting 128-bit integers and count-bit intrinsics, run

```sh
python3 -IB certificates/erdos-104-ten/verify.py
```

This rebuilds the incidence census, checks every candidate and the lower constructions, and tests six damaged controls. C++ builds are temporary. The core verifier uses the standard library and needs no network, numerical optimizer, computer algebra package or precomputed census.

| Option | Work performed |
|---|---|
| No option or `--full` | Full verification, including a separate nine-point benchmark |
| `--quick` | Lower bounds and the final template only. Reports `a10:null`. |
| `--dual` | Full verification with a second enumeration by pair subsets |
| `--audit` | Full verification plus that second enumeration without early deduplication, testing every raw decision by a second, matrix-based filter as well |

The full replay ends with `"upper_25":true,"a10":25,"erdos104_solved":false`. The diagnostic scripts in [CENSUS.md](CENSUS.md) are optional.

A [second upper-bound replay](review/README.md) enumerates signs by prefixes of the allowable words, checks the arc sums by a separate recurrence and independently reconstructs the sector dependencies. It shares the pair-subset generator and linear reduction with the main implementation. Run `python3 -IB certificates/erdos-104-ten/review/audit.py`.

## How the two bounds meet

1. [Three examples](examples/LOWER.md) exhibit 25 circles. Tracking the known 24-circle family did not locate a crossing. Instead we appended the triple (0,1,2) to the incidence pattern and solved nine angle equations jointly from randomized initial values. A rational contraction check then certified a genuine solution. Two examples have the same triples up to relabeling but different minimum spacings. The third has a different point degree sequence.
2. [Enumerate triple systems](CENSUS.md). Retain three points from each circle and impose the rhombus identities forced by equal radii. Up to relabeling, 1,264 systems with 26 triples and two with 27 remain. No larger ones survive.
3. [Sweep a line through the possible unit directions](ORDER.md). Linear reductions exclude 1,091 systems. A repeated term in a six-vector relation excludes 136. The directional sweep excludes 38 more. One system still allows 24,984 orders, including possible ties.
4. [Use Ptolemy on products of chord lengths](PROOF.md). For six unit vectors summing to zero with no antipodal pair, the product of the lengths of the five vector sums incident to any one vector is independent of which vector we choose. Taking logarithms turns this identity into linear equalities. Ptolemy gives inequalities with known signs. Integer combinations exclude 24,980 orders. The four others are equivalent under verified transformations. Both an [arithmetic–geometric mean argument](AFFINE.md) and an independent [rational sector subdivision](PROOF.md#5-independent-sector-proof-of-the-exceptional-order) exclude the last class.

### Classifying all optimal incidence patterns

[The classification](classification/README.md) gives **exactly two incidence patterns at 25** up to relabeling. Their smallest point degrees are five and six. Every circle in either pattern has exactly three incidences, and each pattern has a certified realization. A separate command, `python3 -IB certificates/erdos-104-ten/classification/classify.py`, regenerates and screens 429,954 candidates. It also gives $a(11)\le33$.

### Primary lower witness reconstructed from the triples

[lower.py](lower.py) is an additional proof of the first construction. It uses the 25 triples, ten rational approximate plane vectors and the linear reduction in [exact.py](exact.py). The resulting forms for points and centers produce 19 distinct unit differences up to sign. Set their squared lengths equal to one and impose a horizontal first center to fix rotation. This gives a square polynomial system $F$ in 20 real coordinates.

Let $c$ denote the supplied rational approximation, $r=10^{-9}$, $B=F'(c)^{-1}$ and $C$ the largest coefficient 1-norm of the unit forms. In the maximum norm ball of radius $r$, the derivative of each quadratic row changes in 1-norm by at most $4C^2r$. The last row is linear. The program verifies

$$
 \|BF(c)\|_\infty < r/100,\qquad
 4\|B\|_\infty C^2r < 1/100.
$$

Thus $z\mapsto z-BF(z)$ contracts the closed ball into itself. Its fixed point solves all equations. A linear form of coefficient norm $c_1$ has Euclidean error at most $2c_1r$. The checker uses this bound to separate points from one another, centers from one another, and all 175 remaining point-center distances from one. A [second implementation](examples/verify25.py) uses 18 unknowns and a different rational box.

### Other small cases

Deleting point zero in the first example preserves 20 circles. The nine-point census with threshold 21 gives 22 systems, all at 21. The linear test removes 13, repetition removes six and the sweep removes three. This reproduces $a(9)=20$ independently of the ten-point upper proof.

[extend25.py](examples/extend25.py) adjoins further exact linear combinations of the same vectors. For each point and each known unit direction $u$ it forms a candidate center $p-u$, counting distinct points per center. Separation in the original rational box certifies $a(11)\ge28$, $a(12)\ge31$ and $a(13)\ge34$. No optimality is asserted for these extensions.

**28 ≤ A003829(11) ≤ 32.** An [eleven-point extension search](eleven/README.md) excludes 33. Removing a point of minimum degree would leave one of the ten-point candidates at 25, or the original system would have degree nine at every point. The latter case reduces to three searches on specified degree lists. Run `python3 -IB certificates/erdos-104-ten/eleven/prove.py` to repeat the full ten-point classification and the eleven-point upper bound.

## Provenance and scope

The question is [OEIS A003829](https://oeis.org/A003829). The [nine-point result of Siddhartha Mahajan and Paras Chopra](https://siddhartha-mahajan.github.io/math/a003829-unit-circles/) and [fransys-code's independent project](https://github.com/fransys-code/unit-circles-nine-points) are prior work. The latter reports $24\le a(10)\le26$ with [16 undecided systems](https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/undecided_10_points_26_triples.json). All 16 occur in our census. Its counts differ from the published aggregate counts, as described in [CENSUS.md](CENSUS.md). We use our full regenerated list throughout. There is no claim of priority.

The first 24 triples and the starting matrix used for [the first example](examples/witness25.json) come from [fransys-code's 24-circle witness](https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/config_10_points_24_circles.json) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We added one triple and one vector, changed the geometric solution and supplied new verification. The incidence model, four-cycle rule and triple identity follow the [same author's proof](https://github.com/fransys-code/unit-circles-nine-points/blob/main/PROOF.md) under the same license. The enumeration, signed sweep, product certificates and replay code here are locally written. Numerical searches suggested the proof data. The checks of those data are exact.
