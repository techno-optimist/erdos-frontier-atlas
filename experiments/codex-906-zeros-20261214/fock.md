# A single series with no large holes in any derivative

How large a disk can miss all the zeros of one derivative if its center can be anywhere in the plane? The following explicit family works at the critical order two and at every higher order. It also gives [the cofinite property in Erdős #906](distribution.md) at every order greater than one, with individual control of the large zeros. The construction has complex coefficients. For real coefficients and irregular prescriptions see [the radial theorem](radial.md).

Fix $1<p<\infty$, put $\beta=1-1/p$, and let $\alpha$ be badly approximable, for example $(\sqrt5-1)/2$. Consider
$$
 f(z)=\sum_{k\ge0} e^{\pi i\alpha k^2}\frac{z^k}{(k!)^{1/p}} .
$$
Write $\rho_n$ for the supremum over $z\in\mathbb C$ of the distance to the nearest zero of $f^{(n)}$. Then
$$
 \log M_f(t)\sim t^p/p,\qquad
 \rho_n\asymp_{p,\alpha}(n+1)^{1/p-1/2}\quad(p\ge2).                  \tag{1}
$$
For $1<p<2$, $\rho_n=\infty$ for every $n$. For **all** $p>1$ the supremum of the distances on any fixed bounded open disk has order $(n+1)^{-\beta/2}$ as $n\to\infty$.

In particular at $p=2$ one radius works simultaneously for every derivative on the whole plane, while the holes in any fixed bounded region shrink. For $p>2$ even the largest holes anywhere shrink, at the optimal power of $n$ by [the growth argument](radial.md#4-proof-of-the-thresholds).

## 1. A lattice of local zeros

For $n\ge0$ and $r>0$ define $x>0$ and $Q$ by
$$
 r=r_n(x)=\frac{x}{(n+x)^\beta},\qquad
 Q^2=\left(\frac1x-\frac{\beta}{n+x}\right)^{-1}.
$$
The first equation has a unique solution. We have $x\le Q^2\le p x$, and $d\log r_n(x)/dx=1/Q^2$. Our local scale is $r/\sqrt{x}$. All estimates for $x\to\infty$ below are uniform in $n$.

At a point $re^{i\theta}$ use the chart $z=r e^{i\theta+w/Q}$, and set
$$
 T(w)=Q^{-1/2}\sum_{j\in\mathbb Z}
 e^{\pi i\alpha(n+j)^2+ij\theta}
 \exp\left(-u_j^2/2+u_jw\right),\qquad u_j=(j-x)/Q .
$$
By [the lattice computation, Sections 1–2](spiral.md), for $x\ge1$ on each fixed $w$-disk the model is uniformly bounded with all its fixed derivatives, and its modulus is comparable to the distance to its zeros capped at one. Its simple zeros are
$$
 \frac{j+1/2-x}{Q}
 +iQ\{\pi-\pi\alpha(2n+2j+1)-\theta+2\pi l\},\qquad j,l\in\mathbb Z.   \tag{2}
$$
Indeed the periods use $Q$ in place of $\sqrt R$, and the offset $x$ only translates the zero lattice. Translation of the integer phase index by $n$ changes the angle and an overall phase. The period, mean-square and separation arguments are unchanged. In particular both the minimum separation and the reciprocal of the covering radius are bounded below uniformly.

## 2. A uniform approximation

Let $a_j=r^j((n+j)!)^\beta/j!$ for $j\ge0$ and $m=\lfloor x\rfloor$. On every fixed $w$-disk we claim
$$
 \frac{e^{-xw/Q}}{\sqrt Q\,a_m e^{u_m^2/2}}\,
 f^{(n)}(r e^{i\theta+w/Q})
 = T(w)+O(x^{-1/2}).                                                 \tag{3}
$$
Here $a_j$ is exactly the amplitude of the $j$-th term of the derivative at radius $r$.

For $|u_j|\le x^{1/20}$ expand the log ratio at $x$.
$$
 \begin{aligned}
 \log(a_j/a_{j-1})
 &=\beta\log\left(1+\frac{j-x}{n+x}\right)
       -\log\left(1+\frac{j-x}{x}\right)\\
 &=-\frac{j-x}{Q^2}+b(j-x)^2+O_p(|j-x|^3/x^3),\\
 b&=\tfrac12(x^{-2}-\beta(n+x)^{-2}).
 \end{aligned}
$$
Since $y^2/2+y/2$ and $y^3/3+y^2/2+y/6$ have backward differences $y$ and $y^2$, summation from $m$ and exponentiation give
$$
 \frac{a_j}{a_m e^{u_m^2/2}}
 =e^{-u_j^2/2}\left(1-\frac{u_j}{2Q}
      +\frac{bQ^3}{3}u_j^3+O_p((1+|u_j|^6)/x)\right).
$$
The bounded-offset terms from $m-x$ are $O_p(1/x)$. Both displayed correction coefficients are $O_p(x^{-1/2})$. The normalized absolute sum of the remainder, even with $e^{B|u_j|}$ for fixed $B$, is $O_{p,B}(x^{-3/4})$. The signed corrections are the same coefficients times $T'$ and $T^{(3)}$, bounded on the chart. This proves (3) once the tails are bounded.

For those tails, the logarithm of the ratio at real index $y>0$ has derivative $\beta/(n+y)-1/y\le-1/(py)$. It vanishes at $x$. On $[x/2,2x]$ summing the inequality bounds $a_j/a_m$ by $C_p e^{-c_p u_j^2}$. Outside that interval the outward ratios are bounded away from one and the endpoint weights exponentially small in $x$. Thus the tails beyond $x^{1/20}$ in the $u$ coordinate, even after the exponential weight, are smaller than any fixed inverse power. This also holds for the Gaussian terms and the polynomial corrections.

## 3. The moving spiral

It follows from (2)–(3) and Rouché that every point with $x$ sufficiently large is within $C r/\sqrt x$ of a simple zero. In a chart of sufficiently large fixed radius take a circle of radius $C'/\sqrt x$ about a nearby model zero. For $C'$ sufficiently large the model dominates the error on this circle. On the smaller chart every zero is accounted for in this way by the lower bound for $|T|$. In particular every zero at large $x$ is simple and separated from other zeros by at least $c r/\sqrt x$. To see the latter, center a chart at any such zero and use the uniform separation of (2), taking the comparison on a slightly larger fixed disk.

More precisely, put $x_j=j+1/2$. For every sufficiently large $j$ there is exactly one zero within
$$
 C\frac{r_n(x_j)}{x_j}\quad\text{of}\quad
 r_n(x_j)e^{i(\pi-\pi\alpha(2n+2j+1))}.                               \tag{4}
$$
These disks are disjoint for large indices and exhaust all zeros with large $x$. Indeed the chart at the proposed center has a model zero at 0, and every actual zero for large $x$ is within $O(x^{-1/2})$ in chart coordinates of (2). Taking the chart centered at the actual zero gives $|x_j-x|=O(1)$ and an angular difference $O(1/x)$, sufficient by the logarithmic derivative of $r_n$. For disjointness an overlap would force the two $x_j$ values to differ by $O_p(1)$, using $(\log r_n)'(x)\ge1/(px)$. A nonzero bounded index difference gives an angular separation bounded away from zero by irrationality. Uniqueness in each disk also follows from the local separation just proved.

## 4. Covering radii

For bounded $x$ there is always a zero within $O((n+1)^{-\beta})$ by moving to any fixed sufficiently large value of $x$ and using the preceding result. Elsewhere the upper bound has scale
$$
 \frac{r}{\sqrt x}=\frac{\sqrt x}{(n+x)^\beta}.
$$
For $\beta\ge1/2$ and $x\ge1$ this is at most $(n+1)^{1/2-\beta}$. Conversely take $x=n+C_0$ for a sufficiently large fixed $C_0$. There is a nearby zero at distance at most a constant times this local scale, with its own scale comparable, since $d\log r_n/dx\ge1/(px)$. The separation at that zero leaves a disk of radius a fixed fraction of the scale disjoint from the zero set. This gives the lower bound in (1). For $\beta<1/2$ the same argument with $n$ fixed and $x\to\infty$ gives unbounded holes.

For bounded $r$ and large $n$ one has $x=O(n^\beta)$ from the defining equation (first exclude $x\ge n$), so the upper bound is $O(n^{-\beta/2})$. At a fixed nonzero point in the interior of any prescribed bounded disk one has $x\asymp n^\beta$, and the same separation argument provides a matching lower bound within that disk.

Finally the growth estimate in (1) follows from Cauchy's coefficient inequality and the absolute majorant. The term $t^j/(j!)^{1/p}$ peaks at $\lfloor t^p\rfloor$ and decays geometrically after $2^p t^p$, so Stirling gives the same leading logarithm for the largest term and the sum.

## 5. Why the exponents cannot improve

For any transcendental entire $g(z)=\sum a_k z^k/k!$ with $\log M_g(t)=O(t^p)$, take $n=n(R)$ maximizing $|a_n|R^n/n!$. Then $n\to\infty$, since later terms beat each fixed prefix, and $n=O(R^p)$ by Cauchy's coefficient bound at $2R$. Indeed $M_g(2R)$ is at least $2^n$ times this maximum, which diverges. For $|z|<R$,
$$
 |g^{(n)}(z)/a_n|\le
 \sum_{j\ge0}\binom{n+j}{j}(|z|/R)^j
 =(1-|z|/R)^{-n-1}.
$$
Jensen's formula at $2t$ for $0<t\le R/4$ thus bounds the zero count inside $t$ by $(n+1)\log(1-2t/R)^{-1}/\log 2$. Taking $t=R/4$, at most $n+1$ zeros are available to cover the disk of radius $R/8$ with disks of radius less than $R/8$. Comparison of areas gives $\rho_n\ge c R/\sqrt n\gtrsim n^{1/p-1/2}$. For any fixed bounded open disk choose a fixed $t$ enclosing its unit neighborhood. There are at most $O_t(n/R)$ zeros available, giving a lower bound $c\sqrt{R/n}$ on the supremal distance if this distance is less than one. Otherwise the required lower bound $c' n^{-\beta/2}$ holds directly. These obstructions apply along the same unbounded sequence of derivative orders.

For $1<p<2$ every fixed derivative has growth $\log M_{g^{(n)}}(R)=O_n(R^p)$ by Cauchy. A finite covering radius would require at least $c_nR^2$ zeros within $R$ by area, contradicting Jensen's formula at $2R$ (factor out any zero at the origin). Thus the fixed-radius threshold at order two is necessary.

## 6. Removing finite exceptions to simplicity

For the explicit golden phase the simplicity and separation above are asserted at large $x$. If desired one can also choose a single badly approximable phase so that **all** zeros of **every** derivative are simple. Indeed replace the phase by $q^{k(k-1)/2}$, $q=e^{2\pi i\alpha}$, rotating the argument accordingly. In derivative $n$ the extra factor $q^{nj+n(n-1)/2}$ is another rotation and constant. The remaining series
$$
 \sum_{j\ge0} q^{j(j-1)/2}\frac{((n+j)!)^\beta}{j!}z^j
$$
satisfies the same heat equation as [the deformed exponential, Section 5](deformed.md#5-exceptional-parameters-for-multiple-zeros), with the same compact convergence of mixed derivatives, a nonzero constant term and only a simple zero at $q=0$. That argument excludes at most countably many parameter values for each $n$. Avoid their union, also excluding the exceptional phases of the ordinary unit-factorial series. There are uncountably many badly approximable choices by bounded continued fractions.

For this choice the separation bound at bounded $x$ extends in the form $c_B(n+1)^{-\beta}$ for $x\le B$ at either of two distinct zeros. Indeed, after rotation and normalization, substituting $z=w/(n+1)^\beta$ gives convergence on compact sets to the unit-factorial series. The coefficient multiplier is
$\prod_{i=1}^j((n+i)/(n+1))^\beta\le(j!)^\beta$ and tends to one for each fixed $j$. Two zeros coalescing in a bounded region would give a multiple limiting zero by Rouché. The finitely many remaining orders are dealt with by compactness.

## Sources and scope

The maximal-term argument in Section 5 is in the tradition of [Erdős and Rényi's successive derivative bounds](https://www.renyi.hu/~p_erdos/1957-09.pdf). The factorial series with quadratic phase and its zero lattice belong to the classical literature on the pits effect. See the references in [the spiral note](spiral.md#prior-work) and [the distribution note](distribution.md#prior-work-and-scope). The point here is uniformity in the derivative order **and** the location at the same time. [Hou, p. 2](https://arxiv.org/pdf/2607.20816#page=2) reports that the construction in Theorem 2 of [Boas and Reddy's expanded paper](https://doi.org/10.1016/0022-247X(73)90153-4) was withdrawn in their [erratum](https://doi.org/10.1016/0022-247X(75)90195-X). The fixed-radius assertion for each $p>2$ as described in the [#906 discussion](https://www.erdosproblems.com/forum/thread/906) follows from (1). This is separate from their Theorem 1 and from the cofinite question answered earlier by probabilistic constructions. No priority claim is intended.
