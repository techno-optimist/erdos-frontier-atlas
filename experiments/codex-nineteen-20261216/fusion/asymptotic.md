# Almost all successful donors are close to stars

**Proposed theorem for review.** Choose one unlabelled tree independently and uniformly at each order from 2 to $n$. Ask when the [one-donor reduction](README.md) applies. Include the trivial case of a spanning star. Write $P_n$ for this probability.

With $\rho=1/2.95576\ldots$ the radius of the rooted tree series, we obtain

$$
P_n\sim K n^{9/2}\rho^n
$$

for an explicit positive finite $K$ below. With probability tending to one conditional on success there is just one possible donor order. Write $d$ for the degree of the deleted vertex in the donor. The conditional probability that its order exceeds $d+T$ can be made arbitrarily small by taking $T$ large and then $n$ large. And $d/n$ in a successful reduction has limiting density $2x$ for $0<x<1$. Break ties arbitrarily and set $d=0$ in the exceptional case of a spanning star.

The [finite count](census.md) motivated this question. These are frequencies of a particular induction step. They say nothing about the chance of a packing by other means. No lower-order packing theorem is required to count the applicable reductions.

## Counting defects

Let $a_m,b_m$ count rooted and unrooted unlabelled trees of order $m$. We use the estimates of [Otter, *The Number of Trees* (1948)](https://users.math.msu.edu/users/magyarp/Math482/Otter-Trees.pdf), also summarized by [Pach, Pluhár, Pongrácz and Szabó](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i2p38/pdf/),

$$
a_m\sim A m^{-3/2}\rho^{-m},\qquad
b_m\sim B m^{-5/2}\rho^{-m}.
$$

Call $m-1-q$ the defect of a vertex of degree $q$ in an $m$-tree. Root there. A branch of size $i+1$ uses $i$ units of defect. Once the nontrivial branches and $q$ are known, fill out the root degree with leaves. Count unordered collections of nontrivial branches by

$$
F(z,u)=\prod_{i\ge1}(1-u z^i)^{-a_{i+1}},\qquad
f_s=[z^s]F(z,1),\qquad g_k=[u^k]F(\rho,u).
$$

The coefficient for defect $s$ and $k$ nontrivial branches counts exactly the rooted types at any prescribed degree $q\ge k$. It therefore bounds the number of unrooted types satisfying that condition from above. For a unique qualifying vertex the counts agree.

With $L=A/\rho$ we need two estimates.

$$
\rho^s f_s=O((s+1)^{-3/2}),\qquad
\rho^s[z^s u^k]F(z,u)\sim L g_{k-1}s^{-3/2}\quad(k\ge1\text{ fixed}).
$$

Write $C(z)=\sum_{i\ge1}a_{i+1}\rho^i z^i$. Its coefficients are asymptotic to $Li^{-3/2}$. In

$$
\log F(\rho z,u)=u C(z)+
  \sum_{h\ge2}\frac{u^h}{h}\sum_{i\ge1}a_{i+1}(\rho z)^{ih},
$$

the second term is analytic for $|z|<1/\sqrt{\rho}$ when $|u|\le1$. Indeed, on any smaller closed disk of radius $r$, summing $(\rho r)^{ih}$ over $h\ge2$ costs at most a constant times $(\rho r)^{2i}$. In particular $F(\rho,1)$ is finite.

Two sequences bounded by constants times $w_s=(s+1)^{-3/2}$ have convolution bounded by the product of the constants times $C_0 w_s$ for an absolute $C_0$. Split at the midpoint and sum the smaller-index factor. This iterates, so the factorial denominators in the exponential give the first bound. If the sequences have asymptotic coefficients $c_1,c_2$ relative to $w_s$ and sums $S_1,S_2$, their convolution has coefficient $c_1 S_2+c_2 S_1$. Keep a fixed number of terms at each end, then increase that number. Relative to $w_s$ the middle is bounded by a constant times the tail sum of $w$. For a fixed power of $u$ we only need finitely many terms of the exponential, since the logarithm has no constant term in $u$. Applying this rule gives the coefficient of $u^k$ in $L u F(\rho,u)$, proving the second estimate.

## The main range

Let $R$ be the $n$-tree. Write $r=n-1-d$ for the degree of its chosen vertex, so its defect is $d$. The donor has order $j=d+t$, degree $d$ and defect $t-1$. The criterion requires $1\le t\le r$ and at most $t$ nontrivial branches at the chosen vertex of $R$. Take $0<\varepsilon<1/2$, restrict to $\varepsilon n\le d\le(1-\varepsilon)n$, and keep $1\le t\le T$ with $T$ fixed for now.

* At the donor the count is exactly $f_{t-1}$ for sufficiently large $n$. Its high vertex is unique, since two vertices of degree $d$ require at least $2d$ vertices.
* At the spanning tree the rooted count is asymptotic to
  $L d^{-3/2}\rho^{-d}\sum_{k=0}^{t-1}g_k$.
  We may require that this be the **only** vertex of degree at least $\varepsilon n/2$. The discarded count is exponentially smaller, as shown below. Thus we also have the same asymptotic for the unrooted count. The estimates are uniform in this range for fixed $\varepsilon,T$.

For the uniqueness assertion, a nontrivial branch would have to contain another such vertex. In a rooted branch of size $m$ that vertex has degree at least $h=\lceil\varepsilon n/2\rceil-1$ after removing the edge to the original root. The number of rooted $m$-trees of this kind is at most

$$
m\sum_{q=h}^{m-1} f_{m-1-q}=O(m\rho^{-m+h}).
$$

Re-root first at the high vertex, then choose a root in at most $m$ ways. With that branch distinguished, the remaining branches have defect $d-m+1$ and at most $f_{d-m+1}$ possibilities. Summing over $m$ costs at most a polynomial in $n$ times $\rho^{-d+h}$, which is negligible.

Divide the spanning and donor counts by $b_n$ and $b_{d+t}$ respectively. Multiplying gives, for a single $d,t$,

$$
(1+o(1))\frac{L}{B^2}\, n^{5/2} d\,\rho^{n+t}
 f_{t-1}\sum_{k=0}^{t-1}g_k .
$$

With uniqueness imposed, different values of $d$ cannot occur together in the main range. For fixed $d$ and different $t$ the donor tests concern independent orders. Each donor probability is exponentially small uniformly here. For the lower bound, subtracting all pairwise overlaps for fixed $d$ therefore incurs a relative error tending to zero. The sum without uniqueness gives the matching upper bound. Over $an\le d\le bn$ in this range, the sum of $d$ is asymptotic to $(b^2-a^2)n^2/2$ for $a<b$.

## The tails

The spanning star contributes $1/b_n$, negligible on the claimed scale. For each fixed $M$, the terms $1\le d\le M$ together cost $O_M(n^{5/2}\rho^n)$ by testing only the spanning tree. In particular we need no estimate for the union of common low-degree donor events there.

For $d>M$ bound each pair of probabilities by the unrestricted rooted counts $f_d$ and $f_{t-1}$ divided by the two unrooted counts. The first coefficient bound gives

$$
O\left(n^{5/2}\rho^n
   \frac{(d+t)^{5/2}}{d^{3/2}t^{3/2}}\right)
=O\left(n^{5/2}\rho^n\left(\frac{d}{t^{3/2}}+\frac{t}{d^{3/2}}\right)\right).
$$

Sum the second term over the entire range $d>M,\ t\le n$. Its cost relative to $n^{9/2}\rho^n$ is $O(M^{-1/2})$. For the first term the part with $t>T$ costs $O(T^{-1/2})$ and the part outside the central interval of $d$ costs $O(\varepsilon)$ on the same scale. Taking $n$ to infinity first and then sending $M,T$ to infinity and $\varepsilon$ to zero proves the formula with

$$
K=\frac{A}{2 B^2}\sum_{s\ge0} f_s\rho^s\sum_{k=0}^s g_k .
$$

The first summand is positive, and the sum is at most $F(\rho,1)^2$. The same estimates discard multiple successes from different donor orders. The central interval calculation gives limiting probability $b^2-a^2$ for $d/n$ in $[a,b]$ conditional on success. Finally, when $t$ stays bounded, at most $t-1$ of the $d$ branches at the donor vertex can contain more than one vertex. This gives the stated sense in which the successful donor is close to a star.
