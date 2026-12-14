# Four-cycles versus stars at q² + 3

Research candidate, 14 December 2026 • P552, S:deep:552 • related P85

**Claim.** For every even integer q ≥ 4,

    R(C₄,K₁,₍q²₊₃₎) ≤ q² + q + 4.

Here the star has q² + 3 leaves. The bound is one below Parsons' general bound. This is an upper bound, with no matching construction assumed. It does not decide Erdős's question about an unbounded additive deficit.

## Proof

Suppose a coloring on N = q² + q + 4 vertices avoids a red C₄ and a blue star with q² + 3 leaves. The red graph G has minimum degree at least k = q + 1. Any two distinct vertices have at most one common neighbor. Thus for every v the non-returning two-step walks from v have distinct endpoints, and q deg(v) ≤ N − 1 = qk + 3. Since q ≥ 4, G is k-regular.

Let A be its adjacency matrix. Join two distinct vertices in D exactly when they have no common G-neighbor. Using D also for its adjacency matrix, we have

    A² = qI + J − D,    AD = DA,

where J is all ones. In particular D is cubic. Write Γ(v) for G-neighbors. Inside Γ(v) the G-edges form a matching. Every unmatched neighbor is a D-neighbor of v and conversely the D-neighbors in Γ(v) are exactly these unmatched vertices. Their count is odd, hence one or three.

**The parity reduction.** Suppose some v has three unmatched neighbors. All D-neighbors of v then belong to Γ(v). For u in Γ(v), the blocks Bᵤ = Γ(u) ∖ (Γ(v) ∪ {v}) partition the vertices outside the closed neighborhood of v. Choose a matched pair u,w in Γ(v), possible because k ≥ 5. Then |Bᵤ| = k − 2 is odd. Each x in Bᵤ has exactly one neighbor in Γ(v), namely u, and at most one in each block (otherwise x and the block's index have two common neighbors). It has none in B_w, as this would make a four-cycle with u,w. Its k − 1 remaining neighbors therefore occupy the k − 1 other available blocks, including Bᵤ, one each. This gives a perfect matching on odd Bᵤ, impossible.

Consequently the common edges of D and G are a perfect matching M. Write M(x) for the mate of x. The other edges of D make a 2-regular graph F. Denote its two neighbors at each x by F(x). These are non-neighbors in G.

**The double count.** Fix x. Write t = M(x) and Yₓ = Γ(t) ∖ {x}. For y in Yₓ, M(y) is not adjacent in G to x, since otherwise x,t,y,M(y) would be a four-cycle. Evaluate AD = DA in entry (y,x). We obtain

    |F(y) ∩ Γ(x)| = 1 + |Γ(y) ∩ F(x)|.                    (1)

Count ordered pairs (x,y) with y in Yₓ and F(y) contained in Γ(x). For fixed x, (1) says the count equals the number of G-edges between Yₓ and F(x), since the rightmost intersection is either empty or a singleton. Each p in F(x) contributes one such edge if it has a common G-neighbor with t, and zero otherwise. That common neighbor cannot be x, and D(t) = {x} ∪ F(t). Thus the count at x is

    2 − |F(x) ∩ F(M(x))|.

Let b count vertices y for which the two members of F(y) are mates in M. In the sum over all x of the intersection sizes, each such y contributes twice and no other y contributes. Hence the total count is 2N − 2b.

On the other hand, each y occurs in at most one counted pair, since x must be a common G-neighbor of its two F-neighbors. When those two are M-mates they have no common neighbor, so y does not occur at all. It follows that

    2N − 2b ≤ N − b,

forcing b = N. On each F-cycle, the vertices two steps before and two steps after any vertex must therefore both be its unique M-mate. The cycle length divides four, so every F-cycle has length four. The two diagonals belong to M and D is a disjoint union of copies of K₄.

**The contradiction.** Let c = N/4 be the number of these four-vertex blocks, and let U be the subspace of vectors constant on each block. The orthogonal projection onto U is P = (I + D)/4, which commutes with A. Both U and its orthogonal complement are A-invariant. The trace of A on U is tr(AP) = N/4 = c because tr A = 0 and exactly one incident edge per vertex belongs to both A and D.

On U orthogonal to the all-ones vector, A² = (q − 3)I. The trace on this space is c − k = q(q − 3)/4 > 0. As a nonzero integer multiple of √(q − 3), this rational trace forces q − 3 to be a square. On U's orthogonal complement, A² = (q + 1)I and the trace is −c ≠ 0. Thus q + 1 is also a square. No two positive integer squares differ by four. This contradiction proves the claim.

## Scope and prior work

- [Luis Boza, Theorem 4, arXiv:2409.12770v2](https://arxiv.org/pdf/2409.12770) proves the bound for q ≡ 2 mod 6 and q ≥ 8, using triangle divisibility and the parity reduction.
- [zach7036, sections 5, 6 and 7b](https://github.com/zach7036/c4-star-ramsey/blob/main/R_C4_K1_39.md) gives the parity reduction and cubic deficiency spectrum for q = 6, closing that case with a moment certificate. Its matching and far-pair structure motivated this work.
- [Kawane, Zenodo 24952193](https://doi.org/10.5281/zenodo.24952193), Theorem 1, gives the upper bound for a density-one subset of even q by spectral estimates with residual exceptions. The double count does not require that spectral estimate.
- The proposed step beyond those sources is (1) and its two-way count, which removes the residual exceptions. No priority claim. In particular q = 4 and q = 6 reproduce existing bounds. The case q = 2 is deliberately excluded, as the Petersen graph evades the parity reduction.
