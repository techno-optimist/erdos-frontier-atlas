# Square-root mesh for complex and real quadratic phases

This independent argument complements [the fixed-series theta method](spiral.md). It also treats a real entire function and variable positive slopes throughout the stated sublinear range. It gives sharp mesh and local zero counts without locating individual zeros or proving simplicity. The notation $W_j,D_j,L_j,A_n$ and bound (4) are from [the distribution note](distribution.md). Its [direct comparison](distribution.md#direct-comparison-with-the-fixed-spiral) gives a shorter route to the complex upper bound on fixed annuli for slowly increasing slopes.

## Statement

Let $L_j\to\infty,\ L_j=o(j),\ |\log(L_{j+1}/L_j)|\le A/j$ eventually and let $\alpha$ be badly approximable, meaning $\inf_{h\ge1}h\|h\alpha\|>0$, where $\|\cdot\|$ is distance to the nearest integer. Use either choice

$$
 \xi_j=e^{i\pi\alpha j^2}\quad\text{or}\quad
 \xi_j=\cos(\pi\alpha j^2),\qquad
 f(z)=\sum_{j\ge0}\xi_j A_j\frac{z^j}{j!}.
$$

With $T=L_n$, for every fixed $R>0$ and all large $n$,

$$
 \operatorname{dist}(z,Z(f^{(n)}))
 \le C_R \frac{\sqrt{1+T|z|}}{T}
 \qquad (|z|\le R).
 \tag{10}
$$

Constants may depend on $\alpha,A$ and the sequence. For any fixed bounded open disk $U$ the supremum of this distance on $U$ has order $T^{-1/2}$. In particular $L_j=\sqrt j$ gives mesh $n^{-1/4}$ at order two, and the slowly increasing slopes in the distribution note give any prescribed superlinear upper growth envelope with the matching square-root mesh in their actual slope.

The cosine choice is real on the real axis. Both choices satisfy (2), (3) and (8) of the distribution note under their respective slope hypotheses for **every irrational** $\alpha$, yielding the matching lower bound on $U$ by area. The last section here proves that among irrational phases, bad approximability is **necessary and sufficient** for the upper bound $m_n(U)=O_U(T^{-1/2})$, even for one fixed bounded open disk $U$.

## A weighted quadratic-sum estimate

Let $Q\ge1$, $\beta$ badly approximable, and let $b_j$ on $\mathbb Z$ satisfy

$$
 |\Delta^p b_j|\le H Q^{-p}e^{-c|j|/Q}\quad(0\le p\le2),
 \qquad \Delta b_j=b_{j+1}-b_j.
$$

Define $S(\theta)=\sum_j b_j e^{i\pi\beta j^2+ij\theta}$. For a standard real Gaussian random variable $X$ and $B\ge1$,

$$
 \|S\|_\infty\lesssim H\sqrt Q,\qquad
 \left|\mathbb E |S(\theta+BX/Q)|^2-\sum_j|b_j|^2\right|
 \lesssim H^2Q B^{-1/2}.
 \tag{11}
$$

Constants depend only on $c,\beta$. The Gaussian here is just a convenient averaging kernel.

Indeed, the $h$-th Fourier coefficient of $|S|^2$ is a unit factor times the sum of $b_{j+h}\overline{b_j}e^{2\pi i\beta hj}$. The $\ell^1$ norms of the product and its second difference are at most
$C H^2 Q^{1-p}e^{-c'|h|/Q}$ for $p=0,2$, respectively, by the product rule and $|j+h|+|j|\ge (|h|+|j|)/2$. Two summations by parts and the trivial bound therefore give

$$
 |\widehat{|S|^2}(h)|
 \lesssim H^2 Q \frac{e^{-c'|h|/Q}}{1+Q^2\|h\beta\|^2}.
 \tag{12}
$$

In each block of $\lceil Q\rceil$ consecutive $h$'s the residues $h\beta\bmod1$ have pairwise circular distance $\gtrsim_\beta 1/Q$. Thus in that block $\sum_h(1+Q\|h\beta\|)^{-3/2}=O_\beta(1)$. Summing the blocks proves the first bound of (11). For the second, averaging adds the factor

$$
 e^{-B^2h^2/(2Q^2)}\lesssim
 (Q/(B|h|))^{1/2}\lesssim_\beta
 (Q\|h\beta\|/B)^{1/2}\qquad (h\ne0).
$$

The same block bound applies, leaving just the diagonal $\sum |b_j|^2$.

## Uniform Gaussian approximation at the moving maximum

Work with $r\le R+1,\ r>0$. Let $k=k(r)$ be the last maximizing index of $W_j(r)$. When $k$ is large, $k\asymp rT$ uniformly, and $k\le K T=o(n)$ by (4) and the tail bound. Set

$$
 Q=\sqrt{k},\quad a_m=W_{k+m}/W_k \quad(a_m=0\text{ if }m<-k),
 \quad b_m=e^{-m^2/(2k)},\quad \gamma=1/Q+k/n .
$$

Then, uniformly for $0\le p\le2$,

$$
 |\Delta^p(a_m-b_m)|\le C\gamma Q^{-p}e^{-c|m|/Q}.
 \tag{13}
$$

Here are details allowing for a nonsmooth sequence $L_j$. Write $\ell_s=\log D_{k+s}$, $t=|s|/Q$. For $|s|\le k/2+3$, (4) gives $\ell_0=O(1/k)$. The definitions and the increment bound give

$$
\begin{aligned}
 \ell_s&=-s/k+O_A(k^{-1}+s^2/k^2+|s|/n),\\
 \ell_{s+1}-\ell_s&=-1/k+O_A((|s|+1)/k^2+1/n).
\end{aligned}
$$

For the Gaussian the corresponding log ratio is $\ell_s^*=-(s-1/2)/k$. The differences between the two log ratios and between their first differences are $O_A(\gamma(1+t)^2/Q)$ and $O_A(\gamma(1+t)/Q^2)$, respectively. Summing the first bound from the mode yields
$|\log(a_m/b_m)|\le C\gamma(1+|m|/Q)^3$. By (4) both sequences are bounded by $C e^{-c m^2/k}$ here, since the log ratios fall by at least a constant times $1/k$ per step across the mode. Thus the $p=0$ claim follows from $|e^x-e^y|\le\max(e^x,e^y)|x-y|$.

For $p=1,2$ put $E_m=e^{\ell_{m+1}}-1$, with $E_m^*$ defined similarly. On this same interval $E_m,E_m^*=O((1+|m|/Q)/Q)$, and $E_{m+1}-E_m$ and its starred counterpart are $O(1/Q^2)$. The differences $E_m-E_m^*$ and $\Delta(E_m-E_m^*)$ are bounded by $C\gamma(1+|m|/Q)^2/Q^p$ with $p=1,2$, respectively. For the latter use $\Delta E_m=e^{\ell_{m+1}}(e^{\Delta\ell_{m+1}}-1)$. Now apply

$$
 \Delta a_m=a_m E_m,\qquad
 \Delta^2 a_m=a_m(\Delta E_m+E_m E_{m+1})
$$

and their starred versions, absorbing polynomial factors into the Gaussian. Outside $|m|\le k/2$ the terms at the endpoints are already exponentially small in $k$, and outward ratios are bounded away from 1 by (4) up to $\varepsilon n$ and by the geometric tail thereafter. This gives $O(e^{-c|m|})$ for the two sequences and their first two differences outside, sufficient because $\gamma\ge1/Q$. This proves (13).

By (11), replacing $a_m$ by $b_m$ inside either quadratic chirp therefore costs $O(\gamma\sqrt Q)$ uniformly in angle, even with an arbitrary linear phase. This error is $o(\sqrt Q)$ whenever $k\to\infty,\ n\to\infty,\ r\le R+1$.

## Upper bound and a nearby high value

Let $g_n=f^{(n)}/A_n$, $N=n+k$ and $\eta=e^{i\pi\alpha}$. Up to the unit factor $e^{ik\theta}$, $g_n(re^{i\theta})/W_k$ is approximated as above by either $C_+(\theta)$ or $(C_+(\theta)+C_-(\theta))/2$, where

$$
 C_\pm(\theta)=\sum_m b_m e^{im\theta}\eta^{\pm(N+m)^2}.
$$

By (11) each $C_\pm$ is bounded by $C\sqrt Q$ and its squared modulus averaged at $\theta+BX/Q$ equals $\sum b_m^2+O(Q/\sqrt B)$, with $\sum b_m^2\asymp Q$.

For the real choice we also need cancellation between the opposite chirps. In $\mathbb E[C_+(\theta+BX/Q)\overline{C_-(\theta+BX/Q)}]$ write $s=m+l,\ h=m-l$. The sum is exactly

$$
 \eta^{2N^2}
 \sum_{s\equiv h\ (2)}
 e^{i\pi\alpha(s^2+h^2)/2}
 e^{2\pi i\alpha Ns+ih\theta}
 e^{-s^2/(4Q^2)} e^{-(1+2B^2)h^2/(4Q^2)} .
$$

Insert $(1+(-1)^{s+h})/2$ and separate the two variables. Each product is $O(Q/\sqrt B)$ by the sup bound (11) with $\beta=\alpha/2$, which is still badly approximable, at scales $Q$ and $Q/\sqrt{1+2B^2}$. Here $Q\ge\sqrt{1+2B^2}$, which is harmless after fixing $B$.

Taking $B$ large and fixed, either model has mean squared modulus at least $c Q$ under this averaging. Its sup bound lets us discard $|X|>C_0$ for a fixed large $C_0$. Applying (13) then proves, for $n,k$ sufficiently large,

$$
 |g_n(re^{i\theta})|\le C W_k\sqrt Q,\qquad
 \max_{|\theta'-\theta|\le C/Q}|g_n(re^{i\theta'})|\ge c W_k\sqrt Q.
 \tag{14}
$$

## From high values to actual zeros

Write $\Psi(r)=\log W_{k(r)}(r)$, $\tau=r/\sqrt{k(r)}$. Across a fixed multiple of $\tau$ around $r$, (4) implies $k(u)=k(r)+O(\sqrt{k(r)})$, as the thresholds $r_j=j/L_{n+j}$ have log spacing comparable to $1/j$. On this interval,

$$
 \Psi(u)=\Psi(r)+k(r)\log(u/r)+O(1).
$$

Indeed the lower bound follows from using index $k(r)$ at $u$, and the upper bound from using $k(u)$ at $r$. Constants here may depend on the fixed multiple.

At $z$ with $|z|=r$ choose a high point $v$ on its circle from (14), so $|z-v|\le C\tau$. On $D(v,(C+1)\tau)$, avoiding zero for sufficiently large $k$, the harmonic function

$$
 P(\zeta)=\Psi(r)+k(r)\log(|\zeta|/r)+\tfrac14\log k(r)
$$

differs from $\Psi(|\zeta|)+\tfrac14\log k(|\zeta|)$ by $O(1)$. Thus $P+C_1-\log|g_n|\ge0$ there for fixed $C_1$, and its value at $v$ is $O(1)$. The area submean inequality for $\log|g_n|$ yields

$$
 \int_{D(z,\tau)}
 \left|\log|g_n(\zeta)|-\Psi(|\zeta|)-\tfrac14\log k(r)\right|dA(\zeta)
 \le C_2\tau^2.
$$

Now let $d=M\tau$ for $M\ge1$, with $k$ sufficiently large compared to $M^2$. On the larger disk $D(z,d)$, all local scales are comparable to $\tau$, and $\log k(u)-\log k(r)=O(1)$ with an absolute constant by $k(u)\asymp uT$. A cover by $O(M^2)$ local disks proves the same bound on $D(z,d)$ with right side $C_3 d^2$ **independent of $M$**.

Choose $\chi$ smooth with $0\le\chi\le1$, supported in the unit disk, equal to 1 on the disk of radius $1/2$. Write $\chi_d(\zeta)=\chi((\zeta-z)/d)$. Testing the distributional Laplacian and using $\|\Delta\chi_d\|_\infty\le C/d^2$ gives

$$
 \int\chi_d\,d\nu(g_n)=
 \frac1{2\pi}\int\chi_d\,\Delta\Psi+O(1)
 =\sum_j\int_0^{2\pi}\chi_d(r_j e^{i\theta})\,\frac{d\theta}{2\pi}+O(1).
 \tag{15}
$$

Only thresholds in the support's radial range are used. For $n$ large those are in the increasing range of (4), and the remaining $r_j$, $j>\varepsilon n$, exceed $R+1$. The formula follows since $\Psi$ is piecewise affine in $\log r$ with slope jumps 1 at the thresholds. The error is bounded independently of $M$.

There are $\gtrsim M\sqrt{k}$ thresholds within $d/4$ of $r$, by (4), and each contributes $\gtrsim M/\sqrt{k}$ from the arc with $|\theta-\arg z|\le d/(8r)$. Thus the main term is $\gtrsim M^2$. Fix $M$ large enough to beat the error. This gives a zero within $d$ whenever $k$ exceeds a fixed constant. If $k$ is smaller, then $r=O(1/T)$. Use a nearby point of radius $K_0/T$ with $K_0$ a sufficiently large fixed constant and apply the bound just proved, at cost $O(1/T)$. This gives (10) including the origin.

The same argument gives a mesoscopic count. If $0<r=|z|\le R,\ rT\to\infty,\ d=o(r)$ and $d\sqrt{T/r}\to\infty$, then

$$
 \nu(f^{(n)})(D(z,d))\sim \frac{T d^2}{2r}.
$$

Indeed consecutive thresholds in the relevant interval are $(1+o(1))/T$ apart uniformly, since $j\sim rT=o(n)$ and $L_{n+j+1}/L_{n+j}=1+O_A(1/n)$. The right side of (15), for a fixed smooth test at scale $d$, is consequently a Riemann sum for $T\int \chi_d(\zeta)\,dA(\zeta)/(2\pi|\zeta|)$, with error $o(Td^2/r)$. To see the relative scale, the angular average has size $O(d/r)$, derivative in the radial variable $O(1/r)$, and support of length $O(d)$, while $Td\to\infty$. Fixed smooth minorants and majorants of the disk indicator give the count. A majorant extending to radius $2d$ uses the same estimate with that radius.

## Converse by a near-rational phase

Suppose $\alpha$ irrational and not badly approximable. For **either** choice of coefficients, every bounded open disk $U$ satisfies

$$
 \limsup_{n\to\infty}\sqrt{L_n}\,m_n(U)=\infty.
 \tag{16}
$$

This leaves the cofinite property (C) intact. The failure is at the optimal mesh scale. Geometrically the local lattice of [the spiral model](spiral.md#1-an-auxiliary-lattice) can develop a short period, leaving large spaces between rows. The analytic argument below also includes the superposition of two opposite phases. The [deformed exponential analysis](deformed.md) addresses a different question about individual zeros when rows are thin.

Choose reduced fractions $p/q$ with $q\to\infty$ and $\delta=\alpha-p/q$ such that $q^2|\delta|\to0$, passing to a subsequence of constant sign $\sigma=\operatorname{sgn}\delta$. Fix $z_*=r e^{i\theta_*}\in U,\ r>0$. For each fraction let $n_0$ be the first index with $rL_{n_0}\ge1/|\delta|$. It tends to infinity, with $rL_{n_0}\sim1/|\delta|$ by the log increment bound. Also $1/|\delta|=o(n_0)$. Throughout

$$
 n_0\le n\le n_0+\left\lceil 2/(q|\delta|)\right\rceil,
$$

we thus have $rL_n\sim1/|\delta|$, and the mode $k=k_n(r)\sim rL_n$. Hence $Q=\sqrt k$ satisfies $Q/q\to\infty$ and $k\delta\to\sigma$.

In the cosine case choose $n$ in this range so that, with $N=n+k$,

$$
 \|2q\delta N\|\ge1/4.
 \tag{17}
$$

Here are details justifying the choice. Write $J=\lceil 2/(q|\delta|)\rceil$ and $k_0=k_{n_0}(r)$. At a fixed index $j$ near the mode, the log ratio $\log D_j$ changes by at most $AJ/n_0$ over the interval of derivative orders. By the spacing (4), $|k_n-k_0|\le C(1+k_0J/n_0)=o(J)$ throughout. Thus $2q\delta(n+k_n)$ differs by $o(1)$ from the progression $2q\delta(n+k_0)$ of step size $o(1)$ and total absolute span at least 4. Some value lies within $o(1)$ of a half-integer, proving (17). For the complex case $n=n_0$ already suffices.

The rational chirp $P_m=e^{i\pi p m^2/q}$ has $P_{m+q}=(-1)^{pq}P_m$. Put $s=0$ when $pq$ is even and $s=1/2$ otherwise. Then

$$
 P_m=\sum_{\ell=0}^{q-1} c_\ell e^{2\pi i(\ell+s)m/q},
 \qquad |c_\ell|=q^{-1/2}.
 \tag{18}
$$

Indeed $P_m e^{-2\pi i s m/q}$ is $q$-periodic and its circular autocorrelation at every nonzero shift modulo $q$ vanishes by summing $e^{2\pi i p h m/q}$. The finite Fourier inversion formula gives (18).

Choose $\ell_0$ and an angle $\theta_0$ with

$$
 \frac{\theta_0}{2\pi}+\alpha N+\frac{\ell_0+s}{q}\equiv 0\pmod1,\qquad
 |\theta_0-\theta_*|\le\pi/q.
$$

In particular $z_0=r e^{i\theta_0}\to z_*$. For $u\in\mathbb C$ set
$z=z_0e^{u/Q}$. Divide the normalized complex derivative $g_n(z)$ by the nonvanishing factor

$$
 W_k(r)\,e^{ik\theta_0+ku/Q}\,\eta^{N^2}\,c_{\ell_0}Q,
 \qquad \eta=e^{i\pi\alpha}.
$$

Using the same $a_m$ as in (13), the resulting analytic function is

$$
 \sum_{\ell=0}^{q-1}\frac{c_\ell}{c_{\ell_0}}\,
 \frac1Q\sum_m v_m(u)e^{2\pi i(\ell-\ell_0)m/q},
 \qquad v_m(u)=a_m e^{i\pi\delta m^2+um/Q}.
 \tag{19}
$$

Uniformly on $|u|\le H$ for any fixed $H$,

$$
 \frac1Q\left|\sum_m v_m(u)e^{2\pi i m x}\right|
 \le \frac{C_H}{1+Q^2\|x\|^2}.
 \tag{20}
$$

To see this, the proof of (13), before absorbing the Gaussian, gives for $|m|\le k/2$
$|\Delta^p a_m|\le C Q^{-p}(1+|m|/Q)^2 e^{-c m^2/k}$, $0\le p\le2$. Since $|\delta|Q^2=O(1)$, differences of $e^{i\pi\delta m^2+um/Q}$ of these orders are bounded by $C_H Q^{-p}(1+|m|/Q)^2 e^{H|m|/Q}$, by differentiating on the real line. Outside this region the $O(e^{-c|m|})$ bound on $a_m$ absorbs the extra exponential. Thus $\sum_m|v_m|=O_H(Q)$ and $\sum_m|\Delta^2 v_m|=O_H(1/Q)$. This proves (20) by summation by parts. It also applies with $-\delta$ in place of $\delta$.

The total off-peak contribution in (19) is $O_H((q/Q)^2)=o(1)$, by (20) and $\sum_{\ell\ge1}\ell^{-2}<\infty$. The peak term converges locally uniformly in $u$ by a Riemann sum and the Gaussian tail bounds just given, since $a_m=e^{-m^2/(2k)}+o(1)$ uniformly for bounded $|m|/Q$. Its limit is the nowhere vanishing function

$$
 \int_{\mathbb R}e^{-x^2/2+i\pi\sigma x^2+ux}\,dx
 =\sqrt{\frac{2\pi}{1-2\pi i\sigma}}\,
   \exp\left(\frac{u^2}{2(1-2\pi i\sigma)}\right),
$$

with the square root continued from positive real parameters.

For the cosine choice, the same normalization gives half this expression plus half the contribution from the negative chirp. In that contribution the frequencies are
$\theta_0/(2\pi)-\alpha N-(\ell+s)/q$, with $\ell$ running over $q$ consecutive indices. Multiplication by $q$ leaves fractional part $-2q\delta N\bmod1$, since $2s$ is integral. By (17) all frequencies are at least $1/(4q)$ from the integers. Their spacing $1/q$ and (20) again bound the whole contribution by $O_H((q/Q)^2)=o(1)$.

For every fixed $H$ the limiting function is bounded away from zero on $|u|\le H$. Thus for large indices the derivative has no zero in $D(z_0,rH/(2Q))$, by the local logarithm at $z_0$. Since $z_0\in U$ eventually and $Q\sim\sqrt{rL_n}$, taking $H$ arbitrarily large proves (16).
