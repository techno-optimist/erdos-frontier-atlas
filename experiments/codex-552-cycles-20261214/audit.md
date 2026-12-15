# Independent proof audit of the three P552 candidates

I found no gap in the upper bounds, densities or claimed matching lower bounds in the three drafts. This is a mathematical review and a finite check. It does not assess publication priority, the cited papers or the unresolved general question.

## Common checks

For a blue star with n leaves the red minimum degree in an avoiding coloring on N vertices is at least N−n. Every non-returning two-step walk from a given vertex in a simple C₄-free graph has a different endpoint. Thus with k=q+1 and N=qk+1+r, minimum degree k forces regularity whenever q>r. Then A²=qI+J−D, D is r-regular and AD=DA follows because A commutes with J.

For q>r, the inertia difference L on the space perpendicular to the constants is an integer of parity N−1. On the full space the trace of A(qI−D)^(−1/2) is L+k/√(q−r). Subtracting the constant-line contribution gives the **negative** leading term in both drafts. The constant coefficient of the series has trace zero. The remaining coefficients and mixed traces are nonnegative. In particular the lower estimates on L have the stated direction. The i≥3 tail is bounded by

    (5/16) r³ N / [q^(7/2) (1−r/q)].

The triangle inequality works for all r, including when h(t)=0. Every x in H(t) forces a member of Γ(x)∩F(y). Distinct choices of x already share t, which lies outside F(y), so the forced sets are disjoint.

## Specific checks

* **Even q, offset three.** In the three-unmatched case k≥5 ensures a matched pair exists. The block Bᵤ itself is among the k−1 allowed targets, so it really induces a perfect matching. In the later double count F(x) and Γ(M(x)) are disjoint, since an intersection would give x and its far neighbor the common neighbor M(x). Each y with two mated F-neighbors is counted twice in the intersection sum and cannot witness a counted pair. This forces D to be a union of K₄. If 4 does not divide N the argument can stop here. Otherwise the two traces c−k=q(q−3)/4 and −c are both nonzero and force distinct positive squares differing by four. Petersen at q=2 demonstrates the excluded case.
* **Odd q, offset three.** The induced cycles follow from the triangle inequality because 2+2>3. The pair identity subtracts exactly s+e missing unordered pairs and s pairs whose unique common neighbor lies in S. The two sets are disjoint. In bounding s, using u<z+1/z in the difference in the draft leaves 1+1/z>0. The first two trace coefficients are s and at most 9N/4, with denominators q^(3/2), q^(5/2). The final upper coefficient is at most 41/32+13/5−2=301/160<2. At p=(2j)²+4 the right exclusion after squaring has margin (p−2)²−4j²p=4. The left exclusion at p=(2j+1)²−5 uses the strict lower bound. At p=512 the parameters are n=261124 and N=261636.
* **Powers of two.** The only possible difference one between the next odd square and a power of two in the argument is p=8, since the two positive even factors would have to be 2 and 4. Irrationality supplies infinitely many zero binary digits and therefore infinitely many qualifying powers. This argument gives no positive density of qualifying exponents. The polarity construction deletes p−3 absolute points, leaving v of degree p. Its closed neighborhood includes the nucleus. A surviving vertex was nonadjacent to v and loses at most one neighbor during that step. This proves the lower bound with N−1 vertices.
* **Even q, offset five.** Each H-neighbor of v is isolated in G[D(v)], since its red adjacency to any point of D(v) would supply a common neighbor with v. This justifies the 12N bound, with a refinement below. The signed series has first term (N+2s)/(2q^(3/2)), so the N part contributes positively and the stated C has the correct subtraction. The cardinality estimate has polynomial slack 3x/2−x/z−2x². Both upper envelopes for C and the tail pass at x=1/256 by monotonicity after dividing out the stated powers of x. The final strict inequalities exclude both odd endpoints. At q=(4j)²+16 the upper margin is (q−8)²−16j²q=64.

## Density

Use half-open blocks so square endpoints are counted once. For j≥4 the counts among even parameters are

| Draft | Block | Covered | All even | Ratio |
|---|---|---:|---:|---:|
| Odd q | [(2j)²,(2j+2)²) in p | 2j−3 | 4j+2 | 1/2−4/(4j+2) |
| Even q, offset five | [(4j)²,(4j+4)²) in q | 8j−12 | 16j+8 | 1/2−16/(16j+8) |

The cumulative error against one half is O(J) up to block J, including a partial last block, among Θ(J²) even parameters. Thus both natural densities really are one half in the stated parity classes.

## Optional strengthening of the odd-q band

The original band holds for even p≥36, so it includes p=40,42,44. At a vertex of S only one F-neighbor remains after the two isolated H-neighbors are discarded from G[D(v)]. Thus tr(AD²)≤6(N−s). The combined s contribution to the upper bound is at most

    (1−9/(4q)) s/q^(3/2) ≤ (1−9/(4q))(1+2/p)(1+1/√p) ≤ 1+1/√p.

The derivative estimate remains valid since (9/4)(36/35)^5<4. The remaining positive terms are at most

    (36/35)^3(9/4+135/512)/√p = (938223/343000)/√p < 3/√p.

Subtracting p/√(p−4)>√p+2/√p gives the same strict upper endpoint. The lower endpoint remains strict because 16/(p−4)<1. For the previous band p=20, that last strict comparison fails and the argument leaves L=−5 possible.

## Optional strengthening of the offset-five band

For even q≥64 the same approach gives the upper bound throughout

    (4j)² + 8 ≤ q ≤ (4j+2)² − 14.

The first covered integer becomes 72, with 8j−8 covered even parameters per block for j≥2. A C₄-free graph on four vertices has at most four edges because a K₄ missing only one edge still contains a four-cycle. A vertex outside S has four F-neighbors and one in S has two. Consequently

    tr(AD²) ≤ 8(N−s) + 2s = 8N−6s.

For any u,v the entry (DAD)ᵤᵥ counts the ones of the 5×5 submatrix of A on rows D(u) and columns D(v). Any two columns share at most one row with a one. This remains true even if the row and column sets overlap. Hence the row sums dᵢ satisfy Σ binom(dᵢ,2)≤10. Thirteen ones would force at least 11 by balancing the rows as 3,3,3,2,2. Thus (DAD)ᵤᵥ≤12 and for i≥3

    tr(ADⁱ) = tr(DAD D^(i−2)) ≤ 12 · 5^(i−2) N.

Write y=1/√q, x=y², B=1+y²+6y⁴=N/q². Using 1+2y² ≤ √(1+5y²) ≤ 1+5y²/2 in the spectral bound gives

    s/q^(3/2) ≤ B(1+3y+5y²/2)/(1+y+y²+2y³) ≤ 1+2y+y²/2.

After multiplication the second inequality has slack y³(3/2−4y−17y²−15y³)>0 for 0<y≤1/8. The original lower bound L>−√(q+14)/2 still follows since −1/2+(75/8)(1+x)/(1−5x)≤4639/472<10 and 76x+240x²+400x³≤20441/16384<2 at x≤1/64. Retain one more term in the lower bound C(x)≥1/2+3x+71x²/8. The geometric tail now gives

    L ≤ −C(x)/y + (1−9y²/4)s/q^(3/2) + 3By + (75/4)By³/(1−5y²)
      ≤ −1/(2y) + 1 + 2y − 7y²/4
          + y³[3+18y²+(75/4)B/(1−5y²)−71/8−9/2].

The omitted term −9y⁴/8 is negative. The bracket increases to 79997/7552<11 at y=1/8. Since 11y<7/4 we get

    L < −√q/2 + 1 + 2/√q.

This is below −(2j−1) when q≥(4j)²+8, since (q−4)²−16j²q≥16. Together with the original left endpoint this excludes every odd integer.

## Reproducible finite checks

Run `python3 -B check.py` in this directory. The script uses integer and rational arithmetic with no external dependencies. Largest graph order is 273. Every eligible first-stage deletion and every surviving absolute center was tested for r=0,1,2,3,4. In the offset-three case the results were

| Field | Choices tested | Final order | Minimum red degree | Maximum blue degree |
|---|---:|---:|---:|---:|
| F₄ | 20 | 15 | 3 | 11 |
| F₈ | 504 | 59 | 7 | 51 |
| F₁₆ | 9520 | 243 | 15 | 227 |

Retaining the nucleus leaves it with degree three in the last two rows, which fails the required lower bound on minimum degree. The script checks the Petersen counterexample and the cubic graph G(6,2), which saturates 8N−6s=60 for the mixed second trace. Both examples have q≤r and are excluded from the series argument. It also checks the rational estimates, exact odd-integer endpoint exclusions and adjacent controls from each first eligible j through 10000 and at j=10^50. Just outside each tested band the displayed open interval admits an odd integer. This only tests the estimates. It makes no claim of graphs realizing that integer.
