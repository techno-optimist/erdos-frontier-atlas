# A four-term exact run and a five-order minimum-degree plateau

Research addendum for P552 and P85, 14 December 2026.

Use the powers p = 2^(2t+1) ≥ 512 with floor(2^t √2) even from p552-odd-q.md. Put q = p−1. Together with established neighboring bounds this gives

    R(C₄,K₁,₍q²₊ᵣ₎) = q² + r + p                 for r = 0,1,2,3.

Equivalently, the largest minimum degree attainable by a C₄-free graph is p−1 at all five orders

    p²−p, p²−p+1, p²−p+2, p²−p+3, p²−p+4.

Under the least-forcing-degree convention of P85, all five values are p. For p = 512 the four Ramsey numbers at 261121 through 261124 are 261633 through 261636.

## Lower construction

In the orthogonal polarity construction of p552-odd-q.md, delete p−r absolute points in the first step and then the closed neighborhood of any remaining absolute point. This works for each r = 0,1,2,3,4. The result has p²−p+r vertices and minimum degree at least p−1. The simultaneous formula uses the same idea as [Kawane, Theorem 4](https://doi.org/10.5281/zenodo.24952193).

## Upper exclusions

At order p²−p the two-step count immediately prevents minimum degree p. At order p²−p+1+r for r = 0,1,2,3, a hypothetical graph with minimum degree at least p must be p-regular. In the notation of the previous proof A² = qI+J−D for a commuting r-regular graph D.

Case r = 0 is the familiar strict Moore-bound exclusion here. On the subspace perpendicular to constants, A has eigenvalues ±√q. Their sum −p would force q to be square, impossible since q ≡ 7 modulo 8.

Case r = 1 is also classical. D is a perfect matching, so all eigenvalues of A on that subspace are among ±√(q±1). Neither q+1 = p nor q−1 ≡ 6 modulo 8 is square. In each rational eigenspace of D the two signs have equal multiplicities by conjugacy, contradicting trace −p.

Case r = 2 follows from [Yi Yu, aiXiv:2612.01411](https://aixiv.online/abs/2612.01411) as stated. A separate short proof for the indicated powers appears below, so this addendum does not require that preprint's correctness.

Case r = 3 is proved in p552-odd-q.md.

## Optional independent r = 2 check

D is a disjoint union of cycles. Every eigenvalue β of D is ζ+ζ⁻¹ for some root of unity ζ of order d. If q−β is not a square in Q(β), then the restriction of A to the β-eigenspace orthogonal to the constants has trace zero. Indeed the space is defined over Q(β) and A² acts there as q−β, so the two square-root signs have equal multiplicity by conjugacy. It suffices to rule out a square for every β.

Suppose γ² = q−β in Q(β). Then γ is an algebraic integer. Use the standard description of the cyclotomic integers as Z[ζ] (Washington, Introduction to Cyclotomic Fields, 2nd edition, Theorem 2.6, also cited in [Baake et al.](https://arxiv.org/pdf/math/0609393#page=6)). Every real cyclotomic integer belongs to Z[β], as follows by writing it as a + ζb, a,b in Z[β], using ζ² = βζ−1, and taking imaginary parts if d > 2. For d = 1,2,3,4,6, the number β belongs to {−2,−1,0,1,2}. None of q+2 = p+1, q+1 = p, q = p−1, q−1 = p−2 and q−2 = p−3 is a square. Here p is a power of two of odd exponent ≥ 9, and p+1 cannot be a square by the consecutive-even-factors argument.

For 4 | d and d > 4 there is a field automorphism ζ ↦ −ζ, sending β to −β. Write γ = P(β) with P integral. Then P(β)²−P(−β)² is divisible by 4β in the ring of integers, by factoring as the product of the difference and the sum. Yet the supposed square identity gives −2β. Since β ≠ 0 this would make 1/2 an algebraic integer.

For odd d let σ send ζ to ζ². Then σβ = β²−2 and σγ ≡ γ² modulo 2. Squaring lifts the congruence to q−σβ ≡ (q−β)² modulo 4. Since q ≡ 3 modulo 4, this gives β²+β ≡ 0 modulo 2. Reducing in any residue field over 2, β must be 0 or 1. Thus ζ reduces to a root of x²+1 or x²+x+1 and has order 1 or 3 there. The order of an odd-order root of unity is preserved in that residue field, as x^d−1 is separable there. Hence d = 1 or 3, already treated.

For d = 2m with m odd use the automorphism squaring −ζ, an m-th root of unity. Then σβ = 2−β². The same congruence now yields β ≡ 0 modulo 2. Thus −ζ has order 1 after reduction, forcing m = 1, already treated.

This excludes all squares and gives the contradiction 0 = −p. The r = 2 bound itself is prior work. The purpose of this check is to keep the four-term run independently derivable by the same deficiency-matrix framework.
