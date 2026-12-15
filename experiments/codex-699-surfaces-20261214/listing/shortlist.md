# A deterministic shortlist without integer factorization

**Proposed theorem.** For every fixed \(\epsilon>0\), there is a
deterministic algorithm producing a set of integers containing
every bad row \(n\le X\) for the cubic case of [Erdős #699](https://www.erdosproblems.com/699)
in
\[
                    O_\epsilon(X^{8/43+\epsilon})
\]
bit operations. It can return spurious rows. This improves the exponent
\(1/5\) in the [elementary shortlist](../../codex-699-cubic-20261214/README.md).
The [randomized listing theorem](listing.md) has a smaller exponent
and verifies the pairs exactly.

We retain the two-adic construction but discard the varying-denominator
method. We cannot afford to factor even one general resultant per
auxiliary curve. The point of the following lemma is that one can
stop the pole argument earlier and still get a useful projection
without the fixed-divisor exceptions.

## 1. A lower bound on the projection degree

Fix \(a,d,H,t\) as in [the listing argument](listing.md). Consider an
absolutely irreducible plane curve in \((v,L)\) on which
\[
 u=Hv,\qquad w=L/H,\qquad M=u-1,\quad D=2u-1,\quad K=dH^2/a
\]
and
\[
 A=K(1-w^2)/D,\qquad \ell=HwA/M,\qquad
 s=(aAv^2-d)A^2/M^2,\qquad aA^3=d\ell^2+H^2s                 \tag{1}
\]
are rational functions, with \(u,s\) nonconstant. The last identity
follows algebraically from the preceding ones. Assume \(A,\ell\)
are not identically zero. Write \(p_P\) for pole order, or zero
at a regular point of the smooth projective model of the curve.

**Lemma.** If this curve has any of the desired points
(\(u\ge4,\ 0<w<1\) suffices), then
\[
        \mathcal D=\sum_P\max\{3p_P(u),3p_P(s),p_P(\ell)\}\ge12 .
                                                               \tag{2}
\]

Suppose instead \(\mathcal D<12\). Let \(k=\deg u\), the total pole
order of \(u\). Then \(1\le k\le3\), and \(1\le\deg s\le3\).
At any pole of \(A\) away from \(u=0\), of order \(r\), the pole
order of \(s\) is at least \(3r\), by (1). This includes poles
of \(u\). Conversely any pole of \(s\) shared with \(u\) must
be a pole of \(A\). At any pole of \(A\) above \(u=0\), the order
\(r\) is even, \(w\) has pole order \(r/2\) and \(\ell\) has pole
order \(3r/2\), again by (1).

### A shared pole of \(u,s\)

Here \(s\) has a triple pole and \(A\) a simple pole there. No
other pole of \(A\) is possible, since even one over zero adds
at least three to \(\mathcal D\). Hence \(A\) is a parameter of
degree one. No other pole of \(u\) is possible either. In the
parameter \(A\), the function \(u\) is a polynomial of degree
\(k\), and \(w^2=1-AD/K\) is a polynomial of degree \(k+1\).
Thus \(w\) is a polynomial and \(k=1\) or 3.

When \(k=1\), use \(u\) itself as parameter. Then \(w\) is linear
with \(w(1/2)=\pm1\). Regularity of \(s\) at \(1\) forces either
\(A(1)=0\) or \(A(1)=K\), hence \(w(1)\in\{0,1,-1\}\). Such a
nonconstant linear function has \(|w|>1\) at every real \(u\ge4\).

When \(k=3\), \(\ell=HwA/M\) is bounded at infinity by the degrees.
It has no finite poles by the last equation of (1). So it is a
nonzero constant. But \(B=M/A\) satisfies
\[
           d\ell^2 B^2+2aA^2 B+aA-dH^2=0 .
\]
This has no root in \(\mathbb C(A)\). Its discriminant divided by
four is \(a^2 A^4-da\ell^2 A+d^2\ell^2 H^2\), which cannot be the
square of a polynomial by its cubic and linear coefficients. A
rational square root of a polynomial would be a polynomial.

### Disjoint poles of \(u,s\)

Now \(k+\deg s\le3\) and any pole of \(A\) is over zero. If \(k=1\),
then \(w\) is rational in \(u\) and \(A\) vanishes at infinity,
since a nonzero finite value would give \(w^2\) a simple pole.
Thus \(A\) has a pole at zero. Its order must be two, as order
\(r\ge4\) gives \(s\) pole order \(3r-2\). Thus
\(A=(c_0+c_1u)/u^2\). For \(\deg s\le2\), the expression \(aAv^2-d\)
must vanish to order at least two at zero. It is linear or constant,
so this would give \(s=0\).

The only remaining case is \(k=2,\deg s=1\). If \(A\) is constant,
then \(s\) is a rational function of \(u\), impossible by degrees.
Otherwise there are six units of pole weight from \(u\) and three
from \(s\). Thus every pole of \(A\) must be at the unique pole of
\(s\), since any further one adds at least three via \(\ell\).
Its order must be two since order four or more would contribute
at least six at that point. In the parameter \(s\), therefore,
\(A\) is quadratic and \(\ell\) is cubic, both polynomials by (1).
Differentiate (1) in this parameter to get
\[
 d\ell(3A'\ell-2A\ell')=H^2(A-3sA').
\]
The right side is a nonzero quadratic. It cannot be divisible by
a cubic. This proves (2).

## 2. Effective deterministic projection

Use the rationally irreducible auxiliary curves from Section 4 of the
[listing theorem](listing.md). On vertical components simply output the
possible integer \(v\) as a candidate row \(2Hv\). On nonvertical
components solve the intersection of the equation with its \(L\)
derivative first, retaining the rows. This captures all rational
points in the geometrically reducible case by conjugation. Identically
vanishing denominators in (1), or identically zero \(A,\ell\), exclude
the desired points. Constant \(s\) is handled by the bounded recovery
in Section 2 there, using this fixed \(a\).

On all remaining components use only the **last** projection test
in Section 5 there. Try \(f=v^3+t_1s^3+t_1^2\ell/2^t,\ Y_1=v+b_1L\)
with the same finite ranges for \(t_1,b_1\) and require degree at
least twelve in \(Y_1\). By (2) and the [projection argument](../weighted.md)
one such test succeeds if any desired point remains. Compute the
image equations and recover candidates as there. Replace the modular
curve routine by [deterministic Taylor expansion](curves.md).
There is no call to integer factorization or finite-field root
finding. For each class this costs
\[
      O_\eta\left(H^\eta\max\{V,S,(H/K_0)^{1/3}\}^{1/4}
                    (\log H)^{O(1)}\right),
\]
where \(K_0\) now denotes the dyadic lower endpoint for \(B\).
All quantities are from the original cell, with \(K_0\) called
\(K\) there. The parameter \(\eta>0\) is any sufficiently small
fixed rational number.

## 3. Schedule

Use Section 2 of the [listing theorem](listing.md) with
\(x_0=8/35\) as the direct cutoff in place of \(x_*\). For the
direct branch at small \(v\) just list the rows \(2Hv\). In a
remaining dyadic cell first test \(US\le H^{x_0}\). If so, try
all \(a,s\) and recover possible rows as there. Otherwise construct
the two-adic equations in Sections 3–4 there with the chosen \(\eta\),
and apply Section 2 above.

Write \(x=\log_H V,\ u_0=\log_H U\) and use
\(\alpha=\log_H(HV/K_0)\). For \(US>H^{x_0}\) we have, up to
\(O(1/\log H)\) throughout,
\[
 x\ge x_0,\quad
 u_0\le1-3x-x_0,\quad
 \alpha\le1-x-u_0,\quad
 \log_H S\le1-3x-2u_0,\quad (H/K_0)^{1/3}\ll V .
\]
The exponent of the cost including all \(a\) and all residue classes,
apart from \(2\eta\) and logarithms, is bounded by
\[
           u_0+(1-x-u_0)/8+\max\{x,1-3x-2u_0\}/4.
\]
Both branches increase in \(u_0\). On substituting \(1-3x-x_0\)
for \(u_0\), the maximum term is \(x\) since \(2x+2x_0\le1\)
when \(x_0\le x\le(1-x_0)/3\). The result decreases in \(x\) and
is at most \(1-27x_0/8=x_0\).

Output only candidates in the range of the original question,
without the final verification step of the exact listing. Sort and
deduplicate if desired. Summing over \(H\) as there gives the
claimed exponent \(x_0/(1+x_0)=8/43\) with the arbitrarily small
loss, choosing \(\eta\) sufficiently small compared with \(\epsilon\).
The argument concerns asymptotic complexity. The earlier direct
shortlist remains the practical one here.
