# Even starting degrees and a finite gap of 0.0007 for Erdős 1041

There is an explicit monic polynomial of degree 16 whose zeros are simple and in the open unit disc and for which every path joining distinct zeros in the open unit lemniscate has length greater than $2.0007$. Exactly one pair can be joined there. The same lower bound holds for one-dimensional Hausdorff measure of connected sets joining two zeros there.

There are also counterexamples arbitrarily close to $z^n-1$ in degrees
$$
 n\in\{14L,112L,16L,128L\},\qquad
 L=5^a9^b11^c13^d15^e17^f19^g21^h23^j
$$
with all exponents nonnegative integers. The degree-14 and degree-16 starting patterns have zero middle coefficient.

The negative answer to [Erdős problem 1041](https://www.erdosproblems.com/1041) is due to [ani](https://www.erdosproblems.com/forum/thread/1041#post-8861) in degree seven. See also [Will Cook's account](https://github.com/wcook04/plectis-erdos/blob/main/paper/1041/erdos-1041-lemniscate-newton-flow.tex). We use the [degree-nine geometry](paths.md) and the [even-input extension](neutral.md). A useful way to find starting points was to impose five real stationary points on a real polynomial and force the values at the conjugate pairs of stationary points to be real too. Multiplying by $i$ made a small perturbation of the real part decisive. For the finite gap we then adjusted the coefficients numerically to move almost all the critical values just outside the unit disc. The resulting integers below are checked independently of these searches.

## 1. Data and notation

Use the three tables named N14, N16, E16 in [evenpaths.py](evenpaths.py), which is part of the specification. A pair of integers represents a Gaussian integer in real, imaginary order. In each table let $a_1,\ldots,a_{n/2}$ be the entries in the first list divided by $10^{14}$, and $b_1,\ldots,b_{n-1}$ those in the second list divided by $10^{11}$. The final two digits of the name give $n$. Write $\omega=e^{i\pi/(2n)}$. Put
$$
 Q_0(T)=iT^n+\sum_{k=1}^{n/2}a_k T^k,\qquad
 Q_s(T)=Q_0(T)-i\sum_{k<n/2,\ k\ge1}\bar a_k s^{n-2k} T^{n-k}.
$$
Use $s=0$ for the two N tables and $s=.006$ for E16. Run the exact checks under Python 3.9+ with

~~~sh
python3 -IB evenpaths.py
~~~

For the finite example set $\rho=1-10^{-49}$ and define
$$
 F(\omega s T)=-1+s^n Q_s(T),\qquad f(\rho z)=\rho^n F(z).
$$
These are monic since $\omega^n=i$. Also $a_{n/2}\in(-1+i)\mathbb R$ so its coefficient in $F$ is purely imaginary. The other paired coefficients of $F$ are negative conjugates, giving the reciprocal symmetry of the roots.

## 2. Exact tests for critical points and positive paths

At every listed center $b$ write $Q_s(b+t)=\sum e_j t^j$, with $\delta=10^{-8}$. The discs of radius $\delta$ are disjoint. The check
$$
 |e_1|+\sum_{j=3}^n j|e_j|\delta^{j-1}<2|e_2|\delta
$$
gives one simple critical point per disc by Rouché. Use the sum and maximum of absolute coordinates as upper and lower bounds for modulus. The critical value enclosure centered at $e_0$ of radius $\sum_{j=1}^n|e_j|\delta^j$ gives the following bounds. Write $c$ for the critical point in the last disc.

| Table | Other real parts below | $\Re Q_s(c)$ | $\Im Q_s(c)$ |
|---|---|---|---|
| N14, N16 | $-9\cdot10^{-12}$ | $(2,4)\cdot10^{-10}$ | modulus above $.001$ |
| E16 | $-9\cdot10^{-10}$ | $(.000176,.000177)$ | $(-.0014709,-.0014707)$ |

For each $n$ take the two directions $d_1,d_2$ in the row below, with decimals exact.

| $n$ | $d_1$ | $d_2$ |
|---|---|---|
| 14 | $.53203208-.84672420i$ | $-.11196448+.99371221i$ |
| 16 | $-.09801714-.99518473i$ | $-.63439328+.77301045i$ |

Each $d_j$ is within $10^{-6}$ of a root $u_j$ of $iT^n-1$ by Rouché comparing the linear term there with the constant and remaining terms. The two roots are distinct. Throughout $|d-d_j|\le10^{-6}$ and $t\ge1.8$ we have
$$
 |Q_s(td)/t^n-1|<.1 .
$$
Indeed $|i d_j^n-1|<10^{-5}$, $|d|<1.00002$, and summing the lower terms with this bound at $t=1.8$ costs less than $.09$. Thus these tails satisfy
$$
            2\Re Q_s(T)>s^n|Q_s(T)|^2                         \tag{1}
$$
when $s=0$ or $t\le 1/s$.

Take the two polygons from the last critical center $b_{n-1}$ to $1.8 d_j$. For N14 insert the point $-.281+.3346i$ on the way to the second endpoint. For N16 insert $.2823-.2991i$ and $-.1632-1.6439i$ on the way to the first endpoint. For E16 both segments are direct. Every segment satisfies (1) by the following polynomial test.

On a segment $T=A+t(B-A)$, $0\le t\le1$, expand the difference in (1) as $\sum_{k=0}^m v_k t^k$. Its Bernstein coefficients
$$
        \sum_{k\le j}\binom jk v_k/\binom mk ,\qquad 0\le j\le m,
$$
give a lower bound by their minimum since the basis is nonnegative and sums to one. Bisect by de Casteljau averaging when necessary. For N14 the pieces per segment are $[2],[1,2]$, for N16 they are $[1,5,1],[2]$, and for E16 they are $[2],[1]$. The same check applies to a list of alternatives by requiring some one of the polynomials to be positive on each piece.

## 3. The finite degree-16 gap

Take E16. For $|z|\le1.01$ the perturbation of $z^{16}-1$ in $F$ has modulus less than $10^{-18}$ by the triangle inequality. Linear Rouché comparison around each sixteenth root of unity at both radii $10^{-8},2\cdot10^{-8}$ gives one simple root in each neighborhood. The reciprocal conjugate of the root in the smaller disc lies in the larger disc, so each root has modulus one. After contraction the zeros of $f$ therefore have modulus $\rho$.

Since $\rho^{-16}<1+10^{-47}<1+9\cdot10^{-10}s^{16}$, the critical bounds put exactly one simple critical point $\rho\omega s c$ over the open unit disc, with value $v=\rho^{16}(-1+s^{16}Q_s(c))$. The two segments in Section 2 continued along the tails to $d_j/s$ give paths in $\Omega=\{|f|<1\}$ after scaling by $\rho\omega s$. Each endpoint $\omega d_j$ before contraction can be joined to the corresponding zero $z_j$ of $F$ within $.01$ of $\omega u_j$, since $|F|\le(1+.01)^{16}-1+10^{-18}<1$ throughout this disc. Thus $\rho z_1,\rho z_2$ are connected in $\Omega$ and $|z_j-\omega d_j|<.000002$.

As in the [degree-nine proof](paths.md), the covering over the value disc punctured at $v$ has one generating transposition. Filling in the fibre leaves one degree-two component and fourteen single ones. The connected pair is therefore unique.

Cut the value disc along $\lambda v$ with $1\le\lambda<1/|v|$. Its preimages in the $T$ plane satisfy
$$
 Q_s(T)=(1-\lambda)/s^{16}+\lambda Q_s(c).
$$
Since $\lambda-1\le(10^{-47}+.000177s^{16})/(1-.000177s^{16})<.0001771s^{16}$, the right sides lie in
$$
        [-.000001,.000178]+i[-.001471,-.001470].
$$
The rectangle $W=[.182,.44]+i[-.065,.13]$ contains $c$. On its boundary, test the four alternatives that $Q_s(T)$ is to the left, right, below or above the value box. The Bernstein check in Section 2 verifies this with $6,3,1,4$ pieces on the left, top, right and bottom edges respectively. Consequently the two preimages above the slit in the double component stay inside $W$ in these coordinates, by continuation from $c$.

The double component splits into two sheets off the slit. Every path joining the roots therefore meets $\rho\omega s W$. Its length is bounded below at such a meeting point by
$$
 \rho\sum_{j=1}^2 |z_j-\omega s T|
 \ge \rho\left(2-s\Re[T(\bar d_1+\bar d_2)]-.000002 s\right)>2.0007.
$$
Here $|T|<1/2$, both projections use $|z_j|=1$, and the maximum real part on $W$ is attained at $.182-.065i$.

For the Hausdorff measure claim, a connected subset of $\Omega$ having finite length $M$ in that sense gives paths in $\Omega$ between its two roots of length at most $M+\varepsilon$. Indeed partition it by dyadic intervals $[2^k,2^{k+1})$ of distance to the complement of $\Omega$. Hausdorff outer measure is additive for these Borel cuts. Cover each piece by sets of diameter below $2^{k-2}$ with sum of diameters within a chosen error of its measure. Discard sets missing the piece, take convex hulls and thicken slightly to open convex sets inside $\Omega$, keeping total errors below $\varepsilon$. Connectedness gives a finite chain of distinct overlapping sets joining the roots, since otherwise the reachable and unreachable sets would separate the connected set. Joining consecutive intersection points by segments proves the claim. The path estimate above is uniform with a strict margin.

## 4. Propagating the two new starting patterns

For N14 and N16 set $P(\omega T)=Q_0(T)$. This is monic, its middle coefficient is zero, and we have one positive critical level as required by [the lift](lift.md). For the final center in Section 2, take $r=.001$. On $|T-c|=r$ the comparison with $e_2(T-b_{n-1})^2$ gives
$$
 |e_2|(r-\delta)^2 >
 10^{-9}+\sum_{j=1}^n|e_j|\delta^j+
 \sum_{1\le j\le n,\ j\ne 2}|e_j|(r+\delta)^j.
$$
Hence $Q_0(T)-Q_0(c)$ has exactly two zeros inside and modulus above $10^{-9}>\Re Q_0(c)$ on the circle. Also $.25<|c|<.3$ so $r<.03|c|$.

The positive polygons and tails show that the rays in directions $\omega u_1,\omega u_2$ are in the same positive component, using the short joins to $1.8u_j$ from the tail estimate. By direct substitution of the centers and the $10^{-6}$ direction errors,
$$
       -\Re[c(\bar u_1+\bar u_2)]/|c|>.41\quad(n=14),
       \qquad >.72\quad(n=16).
$$
The direction sums have modulus below $.5$ and $1$ respectively. Thus degree 14 meets the angle requirement of [the seven-based propagation](near.md) and degree 16 that of [the nine-based propagation](multipliers.md). The same geometry applies to an even degree input with zero middle coefficient. By [the even-input proof](neutral.md) Section 1, any finite sequence of the nine odd lifts preserves this constraint and an optional final eightfold lift is allowed. This gives the four stated families. No iteration beyond the proved even-input rule is used.
