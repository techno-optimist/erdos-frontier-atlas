# The exact lower limit for regular growth of order above two

Write $\rho_j(f)$ for the supremal distance in the plane to the zeros of $f^{(j)}$. Put
$$
 \beta=1-1/p,\quad \gamma=1/2-1/p,\quad
 W_p=\sup_{u>0}\frac{\sqrt{u(1+u/p)}}{(1+u)^{3/2-1/p}},
 \qquad B=\sqrt{\frac{4\pi}{3\sqrt3}}.
$$

**Proposed theorem.** For every fixed $2<p<\infty$,
$$
 \min_{\log M_f(r)\sim r^p/p}
       \liminf_{j\to\infty} j^\gamma\rho_j(f)=B W_p.
$$
The minimum is attained by a real entire function with all zeros of every derivative simple and $\rho_j=O(j^{-\gamma}\sqrt{\log j})$ for $j\ge2$. The limsup for every such function is [strictly larger](strict.md). At $p=2$ even the [liminf has a gap](endpoint.md). If one assumes only a finite positive type for $p>2$, the liminf can be zero, as shown in [the radial theorem](radial.md).

The lower bound follows from the [universal argument](universal.md). To attain it we use widely separated orders $N$ and prescribe a factor with a triangular lattice of zeros in derivative $N$. Its log modulus uses exactly the smallest Laplacian available in the radial upper bound, up to a vanishing allowance. Independent coefficients fill in the remaining growth. The central difficulty is that $\rho_N$ tests disks **arbitrarily far away**. Subsequent blocks change this derivative there. A second, much smaller random perturbation at every index prevents large holes in the outer region.

## 1. Saddle bounds

Use $k\ge j$ real, $m=k-j$ and
$$
 r=r_j(k)=m k^{-\beta},\qquad
 H_j(r)=\beta(k\log k-k)-(m\log m-m)+m\log r.
$$
At zero take limits. This expression is the maximum over $x\ge0$ of
$$
 \beta((j+x)\log(j+x)-(j+x))-(x\log x-x)+x\log r .
$$
The first and second derivatives of $H_j$ in $\log r$ are respectively $m$ and
$$
                    V=\frac m{1-\beta m/k}\in[m,pm].
$$
In particular $H_0(r)=r^p/p$. With $j=N>0$, $r/\sqrt V=N^{-\gamma} W(m/N)$ using the function inside the supremum above.

Write $f(z)=\sum_k d_k z^k/(k!)^{1/p}$. Throughout the construction $|d_k|\le C(2+k)^C$ with constants uniform in the random choices. Consequently at $|z|=r_j(k)$
$$
              \log|f^{(j)}(z)|\le H_j(r)+O(\log(2+k)).             \tag{1}
$$
For each individual term of index $i\ge j$, Stirling gives its log modulus for $d_i=1$ to $O(\log(2+i))$ by putting $x=i-j$ in the maximum above. For $i> C_p(2+k)$ the terms with the polynomial majorant decrease geometrically if $C_p$ is large, by the ratio $r(i+1)^\beta/(i+1-j)$ up to a factor tending to one. This proves (1). In particular a coefficient of size one at the nearest index realizes the upper exponent to $O(\log(2+k))$ if $m\ge1$. This follows by the second derivative in $x$, between $-1/x$ and $-1/(p x)$, using an adjacent positive integer if needed.

## 2. The block for order $N$

Take $N$ in the sequence $2^{i!}$ for all large integers $i$. Put
$$
      K=N^2,\qquad s=(1+1/\log N)W_p N^{-\gamma}.
$$
The integer intervals $[N,4K]$ are disjoint. We first specify the $N$-th derivative of one block, then integrate $N$ times with zero initial data.

Use a real entire function $S_N$ with zeros at a translate $\Lambda_N$ of a triangular lattice of cell area $2\pi s^2$, with
$$
 |S_N(w)|\asymp e^{|w|^2/(4s^2)}
       \min(1,\operatorname{dist}(w,\Lambda_N)/s).
$$
One can use the theta function of Section 4 of [the quantitative lower bound](patch.md) at scale one, multiplied by $e^{-z^2/4}$ to give the isotropic weight, then rescale by $s$. Orient the lattice with a real period and translate by half this period so the set is invariant under conjugation and excludes zero. The reflected function is a constant multiple of the original, by dividing out the common simple zeros and applying Liouville with the two-sided bounds. Reflecting twice gives a unimodular constant, so a choice of scalar phase makes the function real. The covering radius is $Bs$.

Define the residual profile
$$
 D(t)=H_N(e^t)-e^{2t}/(4s^2),\qquad
 A_l=\exp\left(\inf_{t\in\mathbb R} (D(t)-lt)\right)
            \quad(0\le l\le4K).
$$
All $A_l$ are positive. In fact $D''=V-r^2/s^2\ge m/\log N$ for large $N$, so $D'$ increases from zero to infinity and
$$
                    m/\log N\le D'\le m                         \tag{2}
$$
by the bound $r^2\le W_p^2 N^{-2\gamma}V$ for the second derivative and integration using $V=dm/dt$. At $r=r_N(k)$ with $k\le3K$ we have
$$
 \max_{0\le l\le4K} A_l r^l
        \ \ge\ \exp(D(\log r)-O(\log N)).                        \tag{3}
$$
Indeed take $l=\lfloor D'\rfloor$. For $l\ge1$ the interval from the tangent with slope $l$ to the evaluation point has length at most $\log N$, since $D''\ge m/\log N\ge l/\log N$ there. The slope loss is at most one. If $l=0$, then $m\le\log N$, and $D(t)-D(-\infty)\le m$ by integration of $D'\le m$ and $dm/dt\ge m$. Zero radius uses the constant term.

Take independent real variables $U_{N,l}$ uniform on $[-1,1]$ and form
$$
   P_N(w)=\sum_{l=0}^{4K} U_{N,l} A_l w^l,\qquad
   G_N(w)=S_N(w)P_N(w).
$$
Thus $|G_N(w)|\le C(4K+1)\exp H_N(|w|)$ everywhere. Keep only its Taylor terms of degrees $0$ through $4K-N$, and integrate as above. The resulting block of $f$ satisfies the polynomial bound on $d_i$ in Section 1. Indeed take the Cauchy bound on each coefficient at $r_N(i)$ and use Stirling there, with the constant term taken at zero.


## 3. Keeping the lattice

The probability step draws on [Hou’s use of a single coefficient near the saddle](https://arxiv.org/pdf/2607.20816#page=2) for fixed disks. We use real coefficients with two different amplitudes and simultaneous estimates on growing meshes.

In addition to these blocks add $(i+2)^{-A} V_i$ to every $d_i$, with $V_i$ independent uniform variables on $[-1,1]$, independent also of all $U_{N,l}$. There are no other terms. The constant $A>0$ will be fixed below. The global polynomial upper bound and thus (1) hold with constants independent of $A$.

For $k\le2K$, $|w|=r_N(k)$, we have
$$
 |f^{(N)}(w)-G_N(w)|
        \le e^{H_N(|w|)}\big(N^{C-A}+e^{-cK}\big).              \tag{4}
$$
Indeed the new terms have $|d_i|\le N^{-A}$ for $i\ge N$, so apply the proof of (1). Earlier blocks disappear. All later blocks and all discarded terms have $i>4K$, and their $d_i$ have the polynomial bound, by the same Cauchy argument also for discarded terms. At $x=i-N$ the exponent in Section 1 loses at least $(x-m)^2/(2px)$ from its maximum, by integrating its second derivative. This is at least a constant times $x$ in this range. Thus the tails sum as required, with zero radius immediate.

For every $\lambda\in\Lambda_N$ of modulus at most $r_N(3K/2)$ put $u=\lambda+N^{-4}$. Almost surely, for all sufficiently large $N$ simultaneously at all these sites,
$$
                  \log |G_N(u)|\ge H_N(|u|)-C_0\log N.          \tag{5}
$$
Here $C_0$ is fixed in terms of $p$ only. Indeed $u$ is at distance $N^{-4}$ from the lattice and within radius $r_N(2K)$, since $r_N'(k)\ge k^{-\beta}/p$. By (3) and the theta estimate, some $U_{N,l}$ has a multiplier $b$ in $G_N(u)$ with $|b|\ge N^{-C}e^{H_N(|u|)}$. Conditional on all other variables, the probability that $|G_N(u)|<N^{-100}|b|$ is at most $N^{-100}$, since the disk cuts a line in length at most the diameter. There are $O(N^3)$ lattice sites to test, by $r_N(2K)=O(N)$ and $1/s=O(\sqrt N)$. A union bound and Borel–Cantelli prove (5).

Fix $C_1>0$ so large that
$$
    H_N(|\lambda|)+C_1\log N-\log|f^{(N)}(z)|                    \tag{6}
$$
is positive wherever finite on $|z-\lambda|\le N^{-3}$ for all these sites. This choice is independent of $A$ by (1). Indeed $H_N$ varies by $o(1)$ there since $H_N'(r)=k^\beta\le(2K)^\beta$. Choose $A$ so large that (4) is at most $N^{-D} e^{H_N(|w|)}$ eventually, where $D=10(C_0+C_1+1)$. Then (6) is at most $(C_0+C_1+1)\log N$ at $u$ by (5). At the center, where $G_N(\lambda)=0$, it is at least $D\log N$. If there were no zero of $f^{(N)}$ on the disk, (6) would be positive harmonic, violating Harnack's inequality on the inner half disk. Thus every such lattice site is within $N^{-3}$ of a zero.

Each point of modulus at most $r_N(K)$ has a lattice site within $Bs$, and that site is within radius $r_N(3K/2)$ by the derivative bound for $r_N(k)$. Hence the distance to a zero is at most
$$
                        Bs+N^{-3}.                               \tag{7}
$$

## 4. Controlling all the outer regions at once

We prove a useful smoothing fact. Given any fixed real sequence of polynomial growth in the $d_i$ convention, adding $(i+2)^{-A}V_i$ makes the resulting series almost surely of regular growth $\log M_f(r)\sim r^p/p$ and gives, for every $j$ and every sufficiently large $k$ with $m=k-j\ge(\log k)^{10}$,
$$
 \sup_{|z|=r_j(k)}\operatorname{dist}(z,Z(f^{(j)}))
             \le C\sqrt m\, k^{-\beta}\sqrt{\log k}.              \tag{8}
$$
The bound is simultaneous and the constants may depend on $p,A$ and the polynomial bound. We may condition on all the blocks for this fact.

For every sufficiently large integer $i$, simultaneously for $0\le j\le i-2$ and $|k-i|\le1$, each $z$ on $|z|=r_j(k)$ has a point $u$ with
$$
       |u-z|\le C i^{-4},\qquad
       \log|f^{(j)}(u)|\ge H_j(|u|)-C\log i.                    \tag{9}
$$
Indeed use a square mesh of spacing $i^{-4}$ about the annulus, with $O(i^{10})$ points for each $j$. The corresponding real index differs from $i$ by at most $1+O_p(i^{\beta-4})$ since $r_j'(k)\ge k^{-\beta}/p$. The term of index $i$ has multiplier for $V_i$ of modulus at least $\exp(H_j(|u|)-C\log i)$ by Section 1, with the same Stirling comparison valid down to $m\ge1/2$ here. Use the conditional probability argument of (5) with $i^{-100}$, then sum over $j,i$.

Apply Sections 2 and 5 of [the transfer lemma](backward.md) with error $O(\log k)$, width $\sqrt m\, k^{-\beta}\sqrt{\log k}$, and window multiplier $\log k$. Indeed (9) holds throughout the window since its index half-length is $\sqrt m\,(\log k)^{3/2}=o(m)$. The upper bound is (1). This gives (8). At $j=0$ the same (9) applied on a circle of radius $r-r^{-p}$ and the maximum modulus principle give $\log M_f(r)=r^p/p+O(\log r)$ together with (1).

For $m<(\log k)^{10}$ at large $j$, move radially to the circle with $m=2(\log j)^{10}$. The cost including (8) there is $O(j^{-\beta}(\log j)^{10})$. Elsewhere the right side of (8) is at most $C k^{-\gamma}\sqrt{\log k}$. This proves the all-orders estimate. In particular, at $j=N$ and $k\ge K=N^2$, (8) gives $o(N^{-\gamma})$ uniformly, as $\gamma>0$. Combined with (7) this proves the asserted sharp lower limit.

Finally, all coefficients are almost surely nonzero. For fixed $j$ expose $V_j$ last. With the other choices fixed, $f^{(j)}$ is a nonconstant entire function plus a random real constant. Only countably many constants produce a multiple zero, by discreteness of its critical points. A countable union gives the simplicity assertion for all orders. The construction proves existence and makes no finiteness claim for the normalized limsup.
