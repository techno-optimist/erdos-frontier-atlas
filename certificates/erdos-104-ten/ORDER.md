# Direction sweep for the ten-point unit-circle problem

This test is necessary for realization. It excludes all but one of the 1,266 templates in the independent census at 26 or more circles. The [next argument](PROOF.md) handles that template.

The incidence setup, rhombus reduction, four-term cancellation rule and elementary triple identity are from [the proof by fransys-code](https://github.com/fransys-code/unit-circles-nine-points/blob/main/PROOF.md), §§1–3, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The code here independently implements the reduction. The proof below replaces the cubic and weak-order enumeration in that source with a necessary condition on six signs and a half-turn sweep.

## 1. Exact reduction

Assign one plane vector to each point and each center. Translate point zero to the origin. If distinct symbols A and B are both unit distance from two distinct symbols C and D, then A+B=C+D. Indeed, the line CD bisects their common chord AB, and the circles have equal radii. Apply this identity first to repeated point pairs and then to all known unit distances. Points are distinct among themselves, and centers are distinct among themselves. A nonzero scalar multiple of an incidence vector is also nonzero. A point and a center are allowed to coincide unless constrained.

Each imposed identity eliminates a coordinate over the rationals. The code rescales all rows by a common nonzero factor after elimination, absorbed into the remaining free plane vectors. Write W for the resulting list of formal unit differences up to sign, and D for the directions in coefficient space of proven nonzero differences. A zero unit difference, unequal proportional unit lengths, or a forced collision in one class is impossible. Two symbols whose difference is formally equal up to sign to a member of W yield another unit edge.

Four unit vectors summing to zero cancel in pairs. In fact if two sum to a nonzero vector h, the unordered pair is determined by h, since both entries are on the unit circles centered at 0 and h. If h is zero the claim is immediate. For each formal four-term zero sum without formal opposite terms, discard a pairing if one of its prescribed zero sums has direction in D. Branch on every other pairing for one such relation, impose its equations and repeat. Each branch lowers the dimension. If the recursion has no leaves, the template is impossible.

## 2. The six-sign condition

Select a formal zero sum of six signed members of W, with repetitions allowed. If one antipodal pair occurs in the plane, the remaining four terms cancel in pairs. Accordingly keep the relation only if every perfect matching has a pair whose sum has direction in D. Each kept relation has no antipodal pair in any realization.

Pick a line through the origin avoiding every vector. Orient one of its two open semicircles as positive. Fold every term into that semicircle by negating it if necessary and record the sign. Sort the folded representatives in angular order. Coincident folded representatives within a kept relation have the same sign, since opposite signs would give an antipodal pair.

**Claim.** The six signs must be `++--++` or `+--++-`, up to global negation.

For a triple of unit vectors with cyclic gaps x,y,z summing to 2π, the squared norm of its sum is

    3 + 2(cos x + cos y + cos z) = 1 − 8 cos(x/2) cos(y/2) cos(z/2).

The equality follows by the sum-to-product formula and x+y+z=2π. No gap equals π. The norm is below one exactly when all gaps are less than π, or equivalently when the signs of its three folded representatives alternate in their induced order. Indeed for angles a≤b≤c in an interval shorter than π, alternating signs give gaps c−a, π−(c−b), π−(b−a), all strictly less than π since opposite signs cannot tie. With at most one sign change, all three original vectors lie in some open semicircle.

In a zero sum of six, every triple has the same sum norm as its complement. Thus any three positions alternate exactly when the complementary positions alternate. Check the 32 strings beginning with +. With at most one sign change, all six vectors lie in one open semicircle, contradicting their zero sum. The remaining strings satisfying the complement rule are precisely the two in the claim. The short exhaustive check is in `patterns()`. In particular, a retained row with some signed label repeated at least three times is impossible.

## 3. Exhaustive sweep

Turn the dividing line through π. Every label changes sides once. Split simultaneous crossings in any fixed order, treating repeated occurrences of a single label as one event counted with multiplicity. This refinement is legitimate even for equal or antipodal labels. Within each retained relation all its tied terms have identical signs. A single-term crossing removes the first sign and appends its negative, which permutes the four allowed strings. Therefore the same sign restrictions hold even between split crossings.

At every cut each retained row has two, three or four positive terms. Over successive single-term crossings its count runs through

    2, 3, 4, 3, 2, 3, 4, ...

up to cyclic shift. A duplicated term moves from one extreme to the other in a single event. From three with a known preceding count of two the next count is four, and conversely. These transition tests suffice for the exclusion even if additional impossible histories are left in the search.

The verifier enumerates all initial side assignments satisfying the count bounds, modulo global sign. It chooses a fixed label minimizing the number of eligible first crossings and takes it positive. This loses no realization. The line can start just before that direction, with this label first in its tied block, and one can choose either of the two sides as positive. For each possible initial cut, depth-first search tries every unused label allowed by the transition and count tests. A realization must yield a path flipping all labels once. If none exists, the branch is impossible. By default search stops on a first full path. With `--orders` it emits every full path.

## 4. Reproduction

Run `python3 -IB verify.py` from this directory. The driver compiles the half-turn sweep in a temporary directory and supplies its input directly. Function `patterns()` checks the six-sign claim. The C++ sweep uses `--orders` for the sole unresolved label system.

For the 1,266-line census with SHA-256 `b05660e36dd9ec5e1b68d7bb8275ddb8cd7b502ccee9126bf985df67111844a2` the results are

| Reason | Count |
|---|---:|
| Linear reduction and four-term cancellation | 1,091 |
| Triple repetition in a retained row | 136 |
| Sweep with no complete order | 38 |
| Order exists | 1 |

The sole surviving record is zero-based 1249, or line 1250. It has 20 labels and 47 retained rows. Of 2,700 starting cuts, the search visits 1,464,016 nodes and lists 24,984 paths. The in-memory order list has SHA-256 `2da0ac20c703ad3300b5ccc2bf0f729892386d77b528e58aab2dc4f239db5c3e`. Each line begins with O and lists signed one-based indices in W in nondecreasing angular order within the positive open semicircle. Adjacent angles can coincide. No multiplicities or symmetry factors are needed when rejecting every output order.

For the [16 previously undecided templates](https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/undecided_10_points_26_triples.json), zero-based 14 is the sole survivor. All other 15 fail the sweep. The [24-circle example](https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/config_10_points_24_circles.json) passes as a positive control. Both source data sets are by fransys-code under CC BY 4.0.
