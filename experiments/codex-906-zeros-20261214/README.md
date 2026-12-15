# Zeros of high derivatives and the cost of filling the plane

These are informal mathematical drafts for review, dated 14 December 2026. They were developed with AI assistance in a local Atlas worktree. No proof-assistant, peer-review or priority claim is made. The example scripts test formulas. The two quantitative appendices include rational checks of their numerical constants. The separate finite classification of divisibility tables uses exhaustive computation.

[Erdős #906](https://www.erdosproblems.com/906) asks for density along every increasing subsequence of derivative orders. In the transcendental version this says that every fixed open disk contains a zero of every sufficiently late derivative. Earlier probabilistic constructions already give existence, including [Hou, Theorem 1.2](https://arxiv.org/pdf/2607.20816) at order two and [Kohlmeyer and Kruer](https://hexagonmath.org/pdf/2611.00759v1) at order one. The question here is quantitative. What does it cost to prescribe a covering radius, and how much does it matter whether the center of a test disk can move arbitrarily far away?

## The short route

Try [a single explicit function](fock.md). For $p>1$ and a badly approximable real $\alpha$ such as $(\sqrt5-1)/2$, set
$$
 f_p(z)=\sum_{j\ge0} e^{\pi i\alpha j^2}\frac{z^j}{(j!)^{1/p}}.
$$
Write $d_n(z)$ for the distance to the nearest zero of the $n$-th derivative. On each fixed bounded open disk the supremum of $d_n$ has order $(n+1)^{-(1-1/p)/2}$. Over the **entire plane** it is infinite if $1<p<2$, of constant order for $p=2$, and of order $(n+1)^{1/p-1/2}$ for $p>2$. These estimates are simultaneous for a single series of each order, with $\log M(r)\sim r^p/p$. The proof uses Sections 1–2 of [the lattice estimate](spiral.md). The [phase converse](phase.md) explains the arithmetic condition. No computer search for the functions is required.

## Varying the phase

The proposed [all-scale formula](phase_rate.md) treats every irrational
phase. For $p>1$ each fixed disk contains zeros of all sufficiently
late derivatives exactly in the irrational case, in the sense that
this must work for every disk. The whole-plane question is different.
For $p\ge2$ let $q_i$ denote the increasing convergent denominators
and $N=n+1$. The largest distance is comparable to
$$
          \sup_i \frac{q_{i+1}}{(N+q_i q_{i+1})^{1-1/p}}.
$$
It can be infinite. [Slow and fast powers](spectrum.md) classifies all
possible lower and upper exponents of decay in the finite case.
For $p=4$ and irrationality exponent 3, the slow exponent is $1/12$
and the fast exponent can be any number from $3/20$ to $1/4$.
On any one fixed bounded disk they are always $1/4$ and $3/8$.

[Dimension of each phase set](dimension.md) gives the proposed
Hausdorff and packing dimensions for every attainable pair. In the
order-four example the Hausdorff dimension approaches $5/9$ as the
fast exponent increases toward $1/4$, then jumps to $2/3$ at equality.
The arithmetic dimension argument is independent of the estimates
for the series.

The [leading constants on each circle](lines.md) go beyond comparison
up to factors. A two-dimensional lattice describes the largest hole
and the separation of individual zeros with relative error tending to
zero. It can become very thin, in which case the zeros organize
themselves in rows. The formula works for every fixed irrational
phase, uniformly in the derivative order.

Among these series, the [smallest limsup constant](constants.md) for
$n^{1/2-1/p}\rho_n$ when $p\ge2$ is attained exactly by phases with
continued fractions ending in all ones. The next constant requires a
tail entirely of twos. At order two the two limits are $\sqrt{\pi/2}$
and $\sqrt{3\pi/(4\sqrt2)}$. For higher orders a fixed relative
oscillation persists. A [universal bound](universal.md) places the
best example within 14 percent of the optimum over **all** entire
functions at the same order and type, using the maximum modulus
near a large Taylor coefficient and the area required to cover a
disk with smaller disks. The unrestricted optimum remains unknown.

## What can a triangular grid achieve?

Normalize $\log M_f(r)\sim r^p/p$, fix $p\ge2$, and set
$$
 \gamma=\tfrac12-\tfrac1p,\qquad B=\sqrt{4\pi/(3\sqrt3)},\qquad
 W_p=\sup_{u>0}\frac{\sqrt{u(1+u/p)}}{(1+u)^{3/2-1/p}}.
$$
Let $\rho_n$ be the largest distance anywhere in the plane to a zero of derivative $n$.

* For $p>2$ the [exact minimum of the lower limit](attainment.md) of $n^\gamma\rho_n$ is $B W_p$. A real example with simple zeros throughout attains it. The construction puts a triangular lattice in selected derivatives and adds a small perturbation at every Taylor index. The [local modulus lemma](backward.md) controls all the intervening orders. A [variant with large holes](spikes.md) shows why the square root of a logarithm appears in that perturbation estimate.
* The [upper limit is strictly larger](strict.md) for every function, including functions with only a limsup growth constraint. Even a single nearly triangular covering distorts at later derivative orders. The improvement is [uniform in the order](absolute.md), with a conservative [explicit factor](patch.md) of $1+10^{-80}$. At [order two](endpoint.md) even the lower limit has a strict gap from the triangular bound. The example at higher orders cannot extend across that endpoint.
* The best quadratic-phase upper limit is $\sqrt\pi W_p$, also a [sharp obstruction for locally quadratic phases](local.md). Over unrestricted functions, [perturbing the rows](better.md) and [controlling the perturbation](effective.md) give an example with upper limit at most $(1-1.7\cdot10^{-7})\sqrt\pi W_p$. The construction uses a finite [covering system of Fibonacci periods](periods.md). The related [Problem 276 investigation](../codex-276-covers-20261214/README.md) asks what happens when every term needs a prime divisor from a prescribed finite set.

The unrestricted optimal upper limit lies strictly inside the original interval. Its exact value is unknown here. The analytic arguments and numerical inequalities need independent review.

## Four growth tests

Write $M(r)=\max_{|z|=r}|f(z)|$ and impose $\log M(r)\le G(r)$ eventually, with $G$ any finite positive function. The tests below are equivalences of existence, up to the constants implicit in the distance bounds and a fixed dilation allowed **inside** the tests. The notes include real examples with simple zeros throughout. Let $V_n>0$ tend to infinity, without any monotonicity assumption.

1. For the original cofinite property alone the exact test is $G(r)/r\to\infty$. See [distribution and growth](distribution.md), which gives deterministic constructions, a local limiting measure, and real choices including Rudin–Shapiro signs. The [Fourier proof](fourier.md) supplies sharp local counts for a class of regular weights.
2. For at least $cV_n$ zeros counted with multiplicity in some one fixed disk at every late order, put $W_i(A)=\max_{m\le i}(V_m-A(i-m))$. The exact test for some $a,A>0$ and every large $r$ is
   $$
    \log\sup_{k\ge0}\prod_{i<k}\frac{ar W_i(A)}{i+1}\le G(r).
   $$
   The same test works for $d_n(z)\le C_R\sqrt{1+V_n|z|}/V_n$ on every $|z|\le R$. See [necessity by variance](drops.md), [direct sufficiency for counts](gaps.md) and [the compact theorem](binomial.md).
3. If one constant must work across the whole plane in this last distance bound, the test is the same **with $A=1/(ar)$**. See [the adaptive construction](plane.md). For nondecreasing schedules all three prescriptions in items 2–3 have [the same product test](schedules.md). Otherwise [examples](drops.md#three-counterexamples) separate them. Replacing $V_n$ by its [running maximum](peak.md) can make an attainable schedule impossible at any growth.
4. For the stronger Euclidean bound $\sup_z d_n(z)\le C/V_n$ at every order, see [the radial theorem](radial.md). Here the product in item 3 uses $V_n^2$ in place of $V_n$ and $(ar)^2$ in place of $ar$. Thus a fixed radius for all derivatives has a quadratic growth threshold. A radius tending to zero uniformly over the whole plane is possible exactly when $G(r)/r^2\to\infty$. Section 5 includes the fastest subsequence decay for a power envelope, with a logarithmic improvement over the all-orders rate.

The radial theorem also allows prescribed counts on annuli, expressed through a distance bound depending both on location and on the derivative order. The quantity inside its test is a prescribed lower density scale. It does not force equality with the actual zero counts.

## How the constructions differ

* Dividing out zeros increases a maximum-modulus ratio. Applied to the positive series of absolute values, a variance identity shows exactly how fast this increase can disappear at later derivatives.
* Sparse terms give the one-disk count. For spatial distribution use binomial profiles on bounded sets. For the entire plane, the maximizing Taylor coefficients themselves choose the scales at which a slope can decline.
* A quadratic phase supplies nearby large values. A Laplacian estimate converts those values to zeros. For the explicit series a local theta function does more, locating individual zeros on a moving spiral.

## Another question reached from the lattice

The fixed exponential series has a radial deformation with $E'_q(z)=E_q(qz)$. [The tail note](deformed.md) studies individual zeros up to the unit circle for almost every angle and multiple zeros for all but countably many parameters. The separate [Sokal and complete-graph notes](sokal/README.md) study its first zero, reciprocal coefficient signs and reliability polynomials. Those results have their own computer-assisted proof and replay. They are independent of the high-derivative constructions.

## Checking examples

Run these commands here with standard Python 3.9 or later. No downloads or packages are required.

    python3 -IB checks.py
    python3 -IB probe.py
    python3 -IB positions.py
    python3 -IB profiles.py
    python3 -IB dimensions.py
    python3 -IB profile_alt.py
    python3 -IB rows.py
    python3 -IB patch.py
    python3 -IB effective.py
    python3 -IB periods.py

The first uses exact fractions for moment identities, matches 4,559 binomial envelope entries and checks adaptive block endpoints twice on a finite prescription. It also tests the first correction to the spiral numerically. The second checks correlations and rational phase decompositions, with deliberately omitted shifts and resonant cases. The third compares 100 numerical roots at different derivative orders with their predicted positions, and counts zeros in three sample disks by both root location and numerical winding. Pass `--json` to emit the figure coordinates. These floating-point checks are diagnostic and do not certify an infinite statement.

The fourth check uses 1,140 finite continued-fraction blocks, 3,416 support queries, and 43,497 exact comparisons for the two descriptions of the logarithmic profile. Replacing the whole future by the next term gives a wrong answer on 15,924 of those comparisons.

The fifth checks 3,288 child cylinders, 8,344 rational inequalities for recorded steps, and three examples of the dimension formulas.

The sixth is an independent arithmetic check of phases, Gauss sums
and the formula involving all future denominators. The seventh checks
1,795 circumradius comparisons and then tests 15 numerical roots
of truncated series on five sets of rows. Omitting intermediate
rectangles and reflecting the predicted tangent both fail.

The last three replays check the explicit lower and upper constants with four negative controls each, then the optimal finite period tables.
