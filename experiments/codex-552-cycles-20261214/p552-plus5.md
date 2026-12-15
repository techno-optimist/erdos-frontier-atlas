# A triangle inequality for unmatched degrees and a band at q² + 5

Research candidate · P552, S:deep:552 · 14 December 2026

Let q ≥ 256 be even. If some integer j ≥ 1 satisfies

    (4j)² + 16 ≤ q ≤ (4j+2)² − 14,

then R(C₄,K₁,₍q²₊₅₎) ≤ q² + q + 6. This is one below the general Parsons bound for an asymptotic half of the even q. The first q covered is 272. No matching lower bound is assumed here.

## A restriction valid at every deficiency

Let a C₄-free k-regular graph have adjacency matrix A and order N = k(k−1) + 1 + r. Write Γ for its neighborhood map. Join distinct vertices without a common neighbor in the graph D. Then D is r-regular and A² = (k−1)I + J − D, so AD = DA. Write H for the graph of edges common to A and D, exactly the edges of A in no triangle. Write F = D ∖ H and h(v) = deg_H(v).

**Triangle inequality.** Every edge ty belonging to a triangle in A satisfies

    h(t) + h(y) ≤ r.

For each x in H(t), the unique common neighbor of x and y is t. Since ty is a triangle edge this neighbor is absent from H(y). But t belongs to Γ(y) ∩ D(x). The (y,x) entry of AD = DA gives

    |D(y) ∩ Γ(x)| = |Γ(y) ∩ D(x)| ≥ 1.

Thus Γ(x) meets F(y). The sets Γ(x) ∩ F(y) for different x in H(t) are disjoint, as t is already the common neighbor of any two such x, and t does not belong to F(y). Hence h(t) ≤ |F(y)|.

## Deficiency five

A coloring on N = q² + q + 6 vertices avoiding the forbidden graphs yields a C₄-free red graph of minimum degree at least k = q + 1. Distinct endpoints of non-returning two-step walks give q deg(v) ≤ N − 1 = qk + 5, forcing regularity. Use the preceding lemma with r = 5.

At each vertex the red neighborhood induces a matching, so h is odd and at most five. Since k > 5, every vertex lies in a triangle. No h can be five by the triangle inequality and h ≥ 1. Thus h ∈ {1,3}. Let S be the vertices with h = 3 and s = |S|. No triangle edge has both ends in S, so S induces maximum degree at most three. On the subspace perpendicular to the constants, A² = qI − D implies |θ| ≤ √(q+5) for all eigenvalues θ of A there. Projecting the indicator of S onto the constant line gives

    3s ≥ k s²/N − √(q+5)(s − s²/N).

Let z = √q ≥ 16 and x = 1/q. Using N ≤ q²(1+2x) and √(q+5) ≤ z + 5/(2z) yields

    s/q^(3/2) ≤ (1+2x)(1+3/z+5x/2)/(1+1/z+x) ≤ 1+2/z+3x.     (1)

The second inequality follows by multiplying through. The excess on the right is 3x/2 − x/z − 2x².

As before, let L be the signed inertia on the space perpendicular to the constants. It is odd because N is even and q > 5 excludes zero eigenvalues. The absolutely convergent binomial expansion gives

    L = −(q+1)/√(q−5) + Σ_{i≥1} cᵢ tr(ADⁱ) / q^(i+1/2),
    cᵢ = binom(2i,i)/4^i.

We have tr(AD) = N+2s. In the red graph induced by D(v), every H-neighbor of v is isolated. An edge to another H-neighbor would make a triangle, and an edge to an F-neighbor would contradict the defining lack of a common neighbor with v. Hence tr(AD²) ≤ 12N, counting ordered red edges on at most four F-neighbors at each vertex. Also tr(ADⁱ) ≤ 5^i N and cᵢ ≤ 5/16 for i ≥ 3.

Set C(x) = (1+x)/√(1−5x) − (1+x+6x²)/2. Nonnegativity and the geometric tail bound give

    −z C(x) ≤ L ≤ −z C(x) + s/q^(3/2)
                         + (1+2x)/z · [9/2 + (625/16) x/(1−5x)].

For 0 < x ≤ 1/256 the following elementary inequalities hold.

    1/2 + 3x ≤ C(x) ≤ 1/2 + 3x + 10x²,
    (1+2x)[9/2 + (625/16) x/(1−5x)] ≤ 9/2 + 50x.

For the first, bound (1−5x)^(−1/2) below by 1+5x/2+75x²/8 and above by 1+5x/2+(75x²/8)/(1−5x), using decreasing binomial coefficients cᵢ. The second follows by multiplication. Since (1+6x+20x²)² < 1+14x and 7/2+3/z+50x < 4, combining with (1) yields

    −√(q+14)/2 < L < −√q/2 + 1 + 4/√q.

The band assumptions put L strictly between −(2j+1) and −(2j−1), since √q − 4j ≥ 16/(√q+4j) > 8/√q. There is no odd integer there.

## Scope

This is a proposed extension of the deficiency-graph and spectral-inertia approach of [Kawane](https://doi.org/10.5281/zenodo.24952193), whose Theorems 1–4 concern offsets two and three. It neither settles P552's unbounded-deficit question nor claims priority. The triangle inequality is reusable at any offset. In particular it also gives the induced-cycle reduction used in p552-odd-q.md.
