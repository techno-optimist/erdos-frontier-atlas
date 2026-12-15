# A complementary parity band for the cycle–star Ramsey number

Research candidate · P552, S:deep:552 · related P85 · 14 December 2026

Write f(n) for R(C₄,K₁,ₙ), with n leaves. Let p ≥ 64 be even, q = p − 1, n = q² + 3 and N = p² − p + 4 = n + p.

**Upper bound.** If some integer j ≥ 1 satisfies

    (2j)² + 4 ≤ p ≤ (2j + 1)² − 5,                          (A)

then f(n) ≤ N. This saves one over the general Parsons bound. The bands have asymptotic density 1/2 among even p. Between consecutive even squares the ratio of the number of covered even integers to all even integers in that block tends to 1/2.

**Exact values.** For every p = 2^(2t+1) ≥ 512 for which floor(2^t √2) is even,

    f((p−1)²+3) = p²−p+4.                                  (B)

There are infinitely many such t. In particular p = 512 gives f(261124) = 261636.

## 1. An induced-cycle lemma

Assume a counterexample to the upper bound. The red graph G has no four-cycle and minimum degree at least p. Any two distinct vertices have at most one common neighbor. At a vertex v, all non-returning two-step walks have distinct endpoints. Thus q deg(v) ≤ N − 1 = pq + 3, forcing regularity of degree p.

Write A for the red adjacency matrix. Join distinct vertices in D if they have no common neighbor in G. Then D is cubic. Using D also for its adjacency matrix and J for the all-ones matrix, we have

    A² = qI + J − D,        AD = DA.

Write Γ(v) for the neighbors of v in G. The graph H of edges common to G and D consists exactly of the edges in no G-triangle. Each Γ(v) induces a matching in G. Because p is even, the number of unmatched vertices in Γ(v) is even, and since that number is deg_H(v) ≤ 3, it is 0 or 2. Let S consist of the vertices with H-degree two, and put s = |S|.

**Claim.** G[S] = H[S]. Suppose t,y in S were adjacent in G but not in H. For either x in H(t), the only common G-neighbor of x and y is t. Therefore Γ(x) has no intersection with H(y). On the other hand t belongs to Γ(y) ∩ D(x). The (y,x) entry of AD = DA gives

    |D(y) ∩ Γ(x)| = |Γ(y) ∩ D(x)| ≥ 1.

Consequently the unique member of D(y) outside H(y) is a G-neighbor of x. This holds for both H-neighbors of t, which would then have that vertex and t as two distinct common neighbors. This contradicts C₄-freeness.

In particular S induces cycles of length at least five. A useful additional identity follows by putting aᵤ = |Γ(u) ∩ S| for u outside S and letting e be the number of edges of D[S] outside H. Summing over u outside S gives

    Σ aᵤ = (p−2)s,       Σ aᵤ(aᵤ−1) = s(s−5) − 2e.

Indeed among unordered pairs in S, exactly s + e have no common neighbor in G, and exactly s other pairs have their common neighbor inside S.

## 2. An explicit bound on s

All eigenvalues of D lie in [−3,3]. On the space perpendicular to the constant vector, A² = qI − D, so the absolute values of the eigenvalues of A there are at most u = √(p+2). The indicator of S has squared projection length s²/N on the constant line, so

    2s = 1_Sᵀ A 1_S ≥ p s²/N − u(s − s²/N).

With z = √p this gives

    s ≤ N(2+u)/(p+u) ≤ p(z+1).                             (1)

For the last inequality use N ≤ p² and (p+u)(z+1) − p(2+u) = p(z−1) − (p−z−1)u > 0, since u < z + 1/z. The conclusion also holds if S is empty.

## 3. A signed trace with positive coefficients

Let L be the number of positive eigenvalues of A minus the number of negative ones on the space perpendicular to the constants. No eigenvalue there vanishes, as q > 3. Its dimension N − 1 is odd, so L is odd.

On that space A(qI−D)^(−1/2) acts by eigenvalues ±1. On the constant line it acts by p/√(p−4). Since ‖D‖ ≤ 3 < q, the binomial expansion converges absolutely and gives

    L = −p/√(p−4) + Σ_{i≥1} cᵢ tr(ADⁱ) / q^(i+1/2),
    cᵢ = binom(2i,i)/4^i.

All terms in the sum are nonnegative because the matrices have nonnegative entries. We have tr(AD) = 2s, tr(AD²) ≤ 6N by counting ordered adjacent pairs inside each D-neighborhood, and tr(ADⁱ) ≤ 3^i N by row sums. With c₁ = 1/2, c₂ = 3/8 and cᵢ ≤ 5/16 for i ≥ 3 this yields

    −p/√(p−4) ≤ L ≤ −p/√(p−4) + s/q^(3/2)
                          + N/q^(5/2) · (9/4 + 135/[16(p−4)]).     (2)

Here are convenient explicit bounds at p ≥ 64. Since (1−x)^(−3/2) ≤ 1 + 2x for 0 ≤ x ≤ 1/64 (the derivative is less than 2), (1) implies

    s/q^(3/2) ≤ (1+1/z)(1+2/p) ≤ 1 + (41/32)/z.

The last positive term in (2) is at most

    (64/63)^3 · (9/4 + 135/960)/z < (13/5)/z.

Also p/√(p−4) > z + 2/z and p²/(p−4) = p + 4 + 16/(p−4) < p + 5. Therefore

    −√(p+5) < L < −√p + 1 + 2/√p.                         (3)

Under (A) the left endpoint is at least −(2j+1). The right endpoint is below −(2j−1) because √p − 2j ≥ 4/(√p+2j) > 2/√p. This open interval contains no odd integer, a contradiction.

## 4. A matching lower bound and infinitely many powers

For any power of two p ≥ 4 use the graph on the p²+p+1 points of PG(2,p) joining distinct points of dot product zero. Polar lines of distinct points meet in exactly one point, so the graph contains no four-cycle. Each point's polar line has p+1 points. The absolute points, whose polar lines contain themselves, have degree p, and all other points have degree p+1. In characteristic two the absolute points form the line x₀+x₁+x₂ = 0. They are independent. This line is the polar line of the nucleus [1:1:1], and every other point has at most one neighbor on it.

Delete p−3 absolute points. The resulting graph has p²+4 vertices, and all vertices except possibly the nucleus have degree at least p. Choose one remaining absolute point v of degree p and delete its closed neighborhood, including the nucleus. Every surviving vertex loses at most one neighbor in this second step, by C₄-freeness. The remaining graph has p²−p+3 vertices, minimum degree at least p−1, and complement maximum degree at most n−1. This proves f(n) ≥ N.

For p = 2^(2t+1) ≥ 512 with floor(√p) = 2j, we have 4 | p and p is not a square, so p ≥ (2j)²+4. Also (2j+1)² − p is positive and 1 modulo 8. It cannot be 1, since the two positive even integers 2j and 2j+2 would then have product a power of two. The only powers of two differing by two are 2 and 4. Thus the difference is at least 9 and (A) holds. Finally, floor(2^t √2) is even precisely when the t-th binary digit after the point of √2 is zero. Infinitely many such digits occur, since an eventually all-ones binary expansion would be rational. This proves (B).

## Literature and scope

- Reid Kawane, [Zenodo 24952193](https://doi.org/10.5281/zenodo.24952193), Theorems 1, 3 and 4. Theorem 1 covers the other parity of q at q²+3 up to an exceptional set. Theorems 3 and 4 treat q²+2 for q odd. The argument here at q²+3 for q odd adapts the strategy of those last two results. Its induced-cycle proof uses the extra far neighbor and matrix commutation. The lower construction deletes one fewer absolute point. The signed trace uses the full nonnegative series, with a geometric tail bound.
- Luis Boza, [arXiv:2409.12770v2](https://arxiv.org/pdf/2409.12770), Theorem 4 covers q ≡ 2 modulo 6, q ≥ 8.
- This proof is for review. It asserts no priority and does not resolve the unbounded-deficit question in P552. For p below 64 no upper bound is asserted here. The case p = 8, q = 7 and n = 52 remains outside the result.
