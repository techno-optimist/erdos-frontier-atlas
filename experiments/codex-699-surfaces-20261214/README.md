# Two determinants for the cubic case of Erdős #699

P699 · S:triage:699 · 14 December 2026. Research draft for review.

Call a pair $(n,j)$ **bad** if $4\le j\le n/2$ and no odd prime divides both $\binom n3$ and $\binom nj$. We propose the following bound, leaving [the question](https://www.erdosproblems.com/699) open.

**Latest proposed theorem.** A Las Vegas algorithm lists all bad pairs through $X$ in expected $X^{199/1199+o(1)}$ bit operations. In particular the number of such pairs is $O(X^{1/6})$.

| Task | Bit complexity | Output |
|---|---|---|
| [Exact enumeration](listing/mean.md) | Expected $X^{199/1199+o(1)}$ | All bad pairs |
| [Deterministic shortlist](listing/batch.md) | $O(X^{101/601}(\log X)^{O(1)})$ | A superset of the bad rows |

These are complexity theorems. The algorithms have large constants and are not implemented end to end. They give no new numerical exclusion range. The [elementary fifth-root shortlist](../codex-699-cubic-20261214/README.md) is still the practical one here.

**How to read the proof.** Start with the quantities in Section 1 below, then [the three-coordinate proof](listing/prism.md). The first two coordinates are the fraction $s/a$ and a near cube root $A$. The third, $v/B$, tracks the same cube root after rescaling. Its difference from that root supplies a second small error. A [polarization identity](listing/angles.md) reduces a 3,600-column volume calculation to much smaller blocks. To get a second equation on each component, remove every multiple of its defining factor within the degree bounds by orthogonal projection. A [tilt of the two small integers](listing/residual.md) makes the remaining curves affordable. The [final improvement](listing/mean.md) changes basis on each interval, then counts how often the basis can be very unbalanced. The proof uses a [variable strip](listing/shape.md) for small multipliers and [different degree bounds for the two equations](listing/wider.md) for large ones.

**Deterministic alternative.** A [block search for polynomial divisors](listing/batch.md) carries the three-coordinate argument over to deterministic row generation. It uses the [degree-fifteen lemma](listing/fifteen.md) on small multipliers. The earlier [two-coordinate proof](listing/unified.md) gives the same $9/52$ exponent both for a deterministic row superset and in expectation for the exact list. There the small-multiplier argument uses a [strip of local coefficients](listing/strip.md), a [shift by an odd residue](listing/shift.md) and a [pole bound of fifteen](listing/fifteen.md). The [Taylor expansion argument](listing/curves.md) lists integral points on plane curves and can also be used independently.

**Earlier routes.** Sections 1–2 below give a counting proof of $O(X^{14/79})$. Section 3 gives $O(X^{28/153})$ without the pole calculation. The previous [eight-column bound](../codex-699-determinants-20261214/README.md) has exponent $15/79$. The [first listing theorem](listing/listing.md) and [deterministic version](listing/shortlist.md) supply common subroutines, and give the separate algorithmic bounds $O(X^{14/79})$ in expectation for exact pairs and $O_\epsilon(X^{8/43+\epsilon})$ deterministically for a row superset.

## 1. Quantities used by both arguments

We use the **reduced** convention of [the norm calculation](../codex-699-norms-20261214/cube.md), Section 1, based on [Plasma AI's residue groups](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_residue_groups). Only that elementary section is needed here. The [original reduction](../codex-699-cubic-20261214/README.md) handles odd rows and those with $2\parallel n$. For each fixed higher two-adic valuation there are just finitely many candidates by the bounds on $v$ there. Take $h=\nu_2(n)\ge5$.

Set $c=n-j$, $v$ equal to the odd part of $\gcd(j,c)$, $H=n/(2v)=2^{h-1}g$ and $d$ equal to the denominator of $jc/(n-1)$ in lowest terms. Here $g,d\in\{1,3\}$. Put
$$
 AB=Hv-1,\qquad B=\gcd(Hv-1,j-1),\qquad L=H-j/v=B\ell .
$$
The prime-power conditions at $n,n-1,n-2$ give positive integers $a,s,\ell$ with
$$
 aAv^2=d+B^2s,\qquad aA^3=d\ell^2+sH^2,\qquad
 d H^2=dB^2\ell^2+aA(2AB+1). \tag{1}
$$
The third equation also follows directly by writing $jc=v^2(H^2-L^2)$. We use
$$
 \gcd(a,s)=1,\quad av^2<2B,\quad a^2s v^3<8H,\quad
 \nu_2(a)=2\nu_2(\ell)=2t .
$$
For the gcd use the first equation and $\gcd(a,d)=1$. The odd positive integers $A,B$ are coprime. In particular,
$$
 A < \frac{2H}{av},\qquad
 0<1-\frac{H^2s}{aA^3}=\frac{d\ell^2}{aA^3}
     \ll\frac{1}{aAv^2}. \tag{2}
$$
Indeed $\ell/A=L/(Hv-1)\ll1/v$.

## 2. Scales and the two bounds

For fixed $H,g,d$ work in dyadic intervals for $v,a,B,s$. Write $V,U,K,S$ for their lower endpoints and
$$
 V=H^x,\quad U=H^u,\quad K=H^b,\quad
 \alpha=1+x-b,\quad Z=H^\alpha .
$$
Thus $A\asymp Z$ and $\ell\ll H^{1-b}$. Up to $O(1/\log H)$ in all exponent inequalities,
$$
 2x+u\le b,\qquad S\asymp H^{1+3x+u-3b},\qquad 3x+2u\le1.
$$
Put $\Delta=b-2x-u\ge0$ up to the same rounding. By (2) we have
$$
 0<1-H^2s/(aA^3)\ll H^{-1-x+\Delta}.
$$
In particular $S\asymp H^{1-3x-2u-3\Delta}$ and $\alpha=1-x-u-\Delta$. The distinction matters when $B$ is appreciably larger than $av^2$.

We treat $x\ge x_0=14/65$ and use the following lemmas.

* [The congruence surface](adic.md) bounds the number of pairs in a cell by
  $$
    O_\epsilon(H^{u+\alpha/8+x/3+\epsilon}).
  $$
  The $x/3$ comes from [three large divisors](three.md) forcing three distinct residues in a projection. Keeping track of poles sharpens this term. Replace it by
  $$
     \tfrac16\max\{x,1-3x-2u\}
  $$
  using [the mixed projection](weighted.md). Indeed its third input has size at most $O(H^{1-b})=O(H^{3x})$ since $b\ge2x+u$ up to rounding and $x\ge 1/5$. This substitution affects only the count along the curves in Section 3 of the congruence argument.

* [The rational approximation](rational.md) bounds their number by
  $O_\epsilon(H^{0.215+\epsilon})$ if $u+(x-x_0)/2\ge0.0925$. It uses a determinant with twelve columns, grouped into two complete sets of binary forms of degree five.

In the remaining cells take the sharpened version of the first bound. Its exponent without $\epsilon$ is at most
$$
 \frac18+\frac78 u-\frac x8+\tfrac16\max\{x,1-3x-2u\}
 \le\frac{26821}{124800}<0.215
$$
up to the rounding already noted. Both branches are increasing in $u$, and on substituting $u=0.0925-(x-x_0)/2$ both decrease in $x$. At $x=x_0$ they are respectively $26821/124800$ and $25853/124800$. Summing over logarithmically many cells at this $H$ gives $O(H^{14/65})$ pairs. For the shells with $V<H^{14/65}$ we simply count all rows at cost $O(H^{14/65})$.

Thus there are $O(\min(H^{14/65},X/H))$ bad rows for each $H$. Summing the two geometric progressions split at $X^{65/79}$ gives $O(X^{14/79})$ rows. The earlier [agreement lemma](../codex-699-determinants-20261214/pairs.md) gives the same exponent for pairs, since $14/79>1/6$.

## 3. Shorter route

To bypass the mixed projection entirely, take $x_0=0.224$, use $u+(x-x_0)/2=0.059$ as the dividing line and partition the rational approximation at exponent $0.2235$. The [same twelve columns](rational.md) work. In the remaining cells use the original $x/3$ in the first bound. The exponent is then at most
$$
 \tfrac18+\tfrac78u+\tfrac5{24}x
 \le\tfrac18+\tfrac78(0.059)+\tfrac5{24}(0.224)<0.2235
$$
up to rounding. The same geometric summation with $x_0=28/125$ proves $O(X^{28/153})$ for rows and pairs.

## Scope and checks

The result counts possible exceptions even if there are infinitely many. No step is a proof that the exceptional set is empty. The integer controls in `python3 -IB verify.py` are checks on the identities and exponent arithmetic. They do not establish the analytic or algebraic geometry arguments. No claim of formal verification or priority is made.

The replay solves the two linear optimization problems over rational vertices separately for the two proofs. It also tests the local expansions on synthetic solutions modulo $2^{192}$ and the square identity on three rows satisfying the two neighboring labels only. No actual bad row is used as a test. Four deliberately false variants must be rejected. The last pole calculation depends on the trace argument in the note, which is outside these arithmetic checks.

## Algorithms and finite checks

From this directory run

~~~sh
python3 -IB listing/verify.py
python3 -IB listing/binary.py
python3 -IB listing/taylor.py
python3 -IB listing/strip.py
python3 -IB listing/quotient.py
python3 -IB listing/unified.py
~~~

The first checks the enumeration schedule, a scaled dual, the two-variable local series, a 33-by-12 coefficient matrix and two residue charts. The second runs the binary-factor subroutine on small examples, checking every answer against direct search. It includes multiple roots modulo primes, a repeated quadratic and an irreducible quintic. Small trial divisions and direct root searches suffice there.

The third checks the deterministic exponent arithmetic and constructs auxiliary equations for both signs of a square root and a real cube root. Each interval has 1,024 integral inputs. The centers are rational, the Taylor coefficients use certified dyadic bounds, and an exact length test on the output replaces the asymptotic sufficient condition for these small examples. The three scripts also check seven deliberately damaged variants. These controls illustrate parts of the proof. They do not test the asymptotic running time.

The next three scripts check the two-coordinate argument. `strip.py` verifies 2,016 local evaluations, the four coefficient contradictions in the pole calculation and the strip sums. `quotient.py` tests smaller degree choices and performs exact projection, reduction and lifting on three synthetic lattices. It exhibits a false second equation if one omits shifts in the second variable. `unified.py` checks all 275 selected minors over the integers, verifies the four vertex bounds by rational arithmetic and rejects an overly short partition. The finite matrix checks establish only the stated inequalities and nonvanishings. The pole, volume and complexity arguments still require review.

For the sixth-root result also run

~~~sh
python3 -IB listing/shape.py
python3 -IB listing/wider.py
python3 -IB listing/polar.py
c++ -std=c++17 -O3 listing/prism.cpp -o prism
./prism
~~~

The Python checks cover six schedules, 3,738 modular prefix minors, 432 polarization identities, 256 comparisons of full and split Taylor ranks over the rationals, and 1,077 synthetic inverse checks. The C++ check treats 3,575 factor degree triples over a six-vertex region. It rejects a coarser interval choice. These are proofs of specific finite inequalities or arithmetic controls. The reasoning that reduces the problem to them is mathematical and remains subject to review.
