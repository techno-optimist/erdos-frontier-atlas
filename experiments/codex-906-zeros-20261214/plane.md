# One constant for the entire plane

Here is a growth test for an arbitrary prescription $V_n>0$ tending to infinity. The constant in the distance bound is to work simultaneously at every point of the complex plane. In [the compact version](binomial.md) it could depend on the region.

For $s>0$ define
$$
 W_i[s]=\max_{0\le m\le i}\{V_m-(i-m)/s\},
 \qquad
 H(s)=\log\sup_{k\ge0}\prod_{0\le i<k}\frac{s W_i[s]}{i+1}.
$$
Thus the allowable rate of decrease in the majorant is now tied to the radius where growth is tested. Let $G$ be a finite positive function with no regularity assumed.

**Theorem.** There exists a transcendental entire function $f$ with $\log M_f(r)\le G(r)$ eventually and
$$
 \operatorname{dist}(z,Z(f^{(n)}))\le C\frac{\sqrt{1+V_n|z|}}{V_n}
 \quad (z\in\mathbb C,\ n\ge n_0)                                    \tag{1}
$$
if and only if $H(ar)\le G(r)$ eventually for some $a>0$. One can require real coefficients and that every zero of every derivative, including $f$ itself, be simple.

The uniform necessity is [the variance argument](drops.md). For nondecreasing $V$ the test reduces to [the ordinary product test](schedules.md). We prove the general sufficiency. The proof uses [the quadratic Fourier estimates](fourier.md) and gives all changes needed to apply them.

## 1. Choosing a length scale for each coefficient

Suppose $H(ar)\le G(r)$ eventually. Fix a large absolute number $P$, to be chosen below. All $H(s)$ are finite by monotonicity. For every fixed $r$, products in the definition of $H(Pr)$ decay at least geometrically in the upper index, by comparison with $H(2Pr)$. This also holds uniformly on compact intervals of $r$.

We first construct positive numbers $S_i$ and nondecreasing radii $R_i\to\infty$ with
$$
 S_i=W_i[P R_i],\qquad S_{i+1}\ge S_i-1/(P R_i).
$$
Start at $j=0$. Increase $r$ from zero until some $N>j$ satisfies
$$
 \prod_{i=j}^{N-1}\frac{r W_i[Pr]}{i+1}=1 .                            \tag{2}
$$
Take the largest such $N$ at the first radius. Each finite product increases continuously from zero to infinity and the uniform tail bound on every bounded interval follows by bounding the product at its right endpoint. Thus this rule is well defined and every other product from $j$ is at most 1 at this radius. Put $R_i=r$ for $j\le i<N$, set $S_i=W_i[Pr]$ there, and resume at $j=N$.

The successive block radii are strictly increasing, since every nonempty product starting at $N$ was strictly less than 1 at the old radius by (2) and the tie rule. They cannot tend to a finite limit $r_*$, since the products from zero to the successive endpoints evaluated at $r_*$ would be at least 1, contradicting the tail bound. Monotonicity of $W_i[s]$ in $s$ now gives the stated fall bound.

Define $p_i(t)=t^i\prod_{h<i}S_h/i!$. At any block radius $r$ the two endpoint terms are equal and maximal among all $p_i(r)$. Indeed intermediate terms of a block are below its starting term at the block radius by construction. For smaller arguments they remain below the starting term and for larger arguments they are below the ending term. Comparing successive endpoints proves the claim. Thus
$$
 \sup_i p_i(t)\le e^{H(Pt)}.                                         \tag{3}
$$
For the maximizing endpoint at $t$, each of its preceding factors has $R_h\le t$ and hence $S_h\le W_h[Pt]$, which proves (3).

## 2. Quantizing upward changes

Set $L_0=S_0$. Given $L_i$, put $d=L_i-1/(P R_i)$. If $d\ge S_{i+1}/2$ set $L_{i+1}=d$. Otherwise reset $L_{i+1}=S_{i+1}$. Then
$$
 \tfrac12 S_i\le L_i\le S_i ,
$$
by the fall bound. Between resets the slopes decrease, and a reset exceeds twice the declined value. Set
$$
 A_k=\prod_{i<k}L_i,\qquad
 g(z)=\sum_{k\ge0}\cos(\pi\alpha k^2) A_k z^k/k!,\qquad
 \alpha=(\sqrt5-1)/2 .
$$
The absolute majorant for $g$ at $t$ is at most $2e^{H(2Pt)}$ by (3), so $g$ is entire. In fact $H(t)/t\to\infty$, by $W_i[t]\ge V_i\to\infty$ and comparison with each fixed exponential series at $t/2$. Also $H(2t)-H(t)\to\infty$ since maximizing indices for $H(t)$ go to infinity (all fixed adjacent term ratios diverge).

We will show (1) for $g+\delta e^z$ with $|\delta|\le1$. A final dilation $f(z)=(g+\delta\exp)(bz)$, $b=a/(4P)$, gives the growth bound by the preceding observations and changes only the constant in (1). The countable-exception argument of [the schedule proof, Section 5](schedules.md#5-real-coefficients-and-simple-zeros-everywhere) permits real $\delta$ giving simplicity everywhere. Indeed the derivative values of $g$ at zero are unbounded along a subsequence, since $L_i\to\infty$ and the cosines have positive mean square.

## 3. Removing the indices with the wrong length scale

Fix a radius $r>0$ and a derivative order $n$. We may assume both $n$ and $r V_n$ sufficiently large, with thresholds independent of each other. Work at moduli
$$
 r/2\le t\le2r,\qquad K=128,\qquad \epsilon=K/P\le 1/100 .
$$
Let $M$ be the first index with $R_M\ge r/K$, and set $s=\max(0,M-n)$. The nonnegative absolute weights in $g^{(n)}/A_n$, before the cosines, are
$$
 a_j(t)=\frac{A_{n+j}}{A_n}\frac{t^j}{j!}\quad(j\ge0).
$$
For $j\ge s$ each step of the slope $L_{n+j}$ drops by at most $\epsilon/r$. If $s>0$, the index $M$ ends a block at $r_*=R_{M-1}<r/K$. Maximality of $p_M(r_*)$ implies
$$
 S_{M-1}\ge M/r_*,\qquad
 L_M\ge\tfrac12(S_{M-1}-1/(P r_*))\ge K M/(3r).
$$
For $0\le j<s$ the same maximality and $L_i\ge S_i/2$ give
$$
 \frac{a_s(t)}{a_j(t)}
 \ge \left(\frac{t}{2r_*}\right)^{s-j}
       \frac{M!j!}{(n+j)!s!}
 \ge (K/4)^{s-j}.                                                    \tag{4}
$$
In particular $a_s(t)\ge1$, also true if $s=0$. The earlier terms have total size at most $a_s(t)$.

## 4. Profiles with small curvature

Partition $j\ge s$ into consecutive runs between resets, treating $s$ as the start of the first run. For a run starting at $h$ and ending just before $l$ (possibly $l=\infty$), define a sequence of slopes $u^h_j$ for $j\ge0$. On the run use $L_{n+j}$. Extend to earlier indices with slope $L_{n+h}+\epsilon(h-j)/r$. To later indices extend from $l-1$ with decline $\epsilon/r$ per step, replacing all nonpositive values by zero. Define the profile coefficients $a^h_j(t)$ by
$$
 a^h_h(t)=a_h(t),\qquad a^h_{j+1}(t)=a^h_j(t)\frac{t u^h_j}{j+1}.
$$
All backward divisions are by positive factors. Each profile agrees with the actual weights throughout its run, including the index $l$ if finite. For all $j\ge s$ we have $a^h_j\le a_j$, since the backward extension uses larger slopes than the actual past and the forward extension uses smaller slopes than the actual future.

Write
$$
 \lambda_h=L_{n+h}+\epsilon h/r .
$$
Then $u^h_j$ is nonincreasing with each decline at most $\epsilon/r$, and
$$
 \max(0,\lambda_h-\epsilon j/r)\le u^h_j\le\lambda_h .
                                                                         \tag{5}
$$
The levels $\lambda_h$ are nondecreasing. For consecutive runs $h,l$ the reset rule gives
$$
 \lambda_l\ge 2\lambda_h-\epsilon l/r .                                \tag{6}
$$
This uses $L_{n+l-1}-1/(P R_{n+l-1})\ge L_{n+h}-\epsilon(l-h)/r$. Moreover
$$
 \lambda_s\ge V_n/2
$$
because $S_{n+s}=W_{n+s}[P R_{n+s}]\ge V_n-\epsilon s/r$. When $s>0$ we also have $r\lambda_s\ge K M/3$.

Use the peak height and last peak index
$$
 H_h(t)=\log\max_j a^h_j(t),\qquad k_h(t)=\max\arg\max_j a^h_j(t).
$$
These heights are piecewise affine in $\log t$ with right derivative $k_h(t)$. By (5) and the ratio rule,
$$
 \frac{t\lambda_h}{1+2\epsilon}-1\le k_h(t)\le t\lambda_h.             \tag{7}
$$
For later use, the sum of the weights is at most $C(1+r\lambda_h)e^{H_h}$ since the forward ratios past $4r\lambda_h$ are at most $1/2$. If $s>0$, the ratios of the first profile are at least two up to index $\lfloor r\lambda_s/8\rfloor$, and $s\le3r\lambda_s/K$. Hence $a_s(t)\le C e^{H_s(t)-c r\lambda_s}$. This also holds when $s=0$. In particular $H_s(t)\ge c r\lambda_s-O(1)$. Equation (4) therefore makes the actual early terms negligible. Early terms added by any extended profile are negligible on its own peak scale by the same ratio bound, since $s\le3r\lambda_h/K$ for every $h$.

## 5. Finding one dominant profile

Keep the first run and each run $l$ whose level is at least $4/3$ times the level of the immediately preceding run $h$. Kept levels increase geometrically. For a discarded run (6) implies
$$
 l\ge r\lambda_l/(2\epsilon).
$$
Its peak occurs before $l$ by (7). On indices up to $l$ its weights are bounded by the preceding profile's. In fact they agree at $l$, and the slopes of the new profile at earlier indices are at least the old ones, by the $\epsilon/r$ bound on declines and the upward reset at $l$. Consequently $H_l\le H_h$. Only terms assigned to the discarded run need to be counted, and their sum is at most
$$
 C e^{H_l-c l}.                                                       \tag{8}
$$
Indeed they have index at least $l$, far beyond $4r\lambda_l$, where ratios are already at most $1/2$.

Thus the upper envelope of all peak heights is achieved among kept runs. It is locally finite on $[r/2,2r]$. For example, for $j\ge s$ all profiles are bounded by the convergent majorant $a_j(2r)$, and by (7) the peak indices go uniformly to infinity along an infinite sequence of kept levels. They are $\ge s$ for every profile. For distinct kept levels (7) gives a gap between their peak indices at least $c\,t\max(\lambda_h,\lambda_l)$ in order of their levels, uniformly for large $rV_n$. Hence each kept profile wins on an interval.

Take a large fixed $B>1$. As in [the schedule proof](schedules.md#3-near-any-radius-there-is-a-single-dominant-line), remove from each kept winning interval portions of length $B\sqrt{r/\lambda_h}$ at either end. Their total length is at most $C B\sqrt{r/\lambda_s}$ by geometric separation. There is therefore some
$$
 r\le t_0\le r+2 C B\sqrt{r/\lambda_s}
$$
where one kept profile $h$ wins for $|t-t_0|\le B\sqrt{r/\lambda_h}$. Take $rV_n$ sufficiently large in terms of $B$ throughout. In the inner interval $|t-t_0|\le (B/2)\sqrt{r/\lambda_h}$, integration of the peak-index gap with respect to $\log t$ gives for each other kept run $l$
$$
 H_l(t)\le H_h(t)-c B\max(\lambda_l,\lambda_h)\sqrt{r/\lambda_h}.      \tag{9}
$$

Let
$$
 G_h(z)=\sum_{j\ge0}\cos(\pi\alpha(n+j)^2)\, a^h_j(1) z^j .
$$
On the inner annulus, with $t=|z|$,
$$
 \left|\frac{(g+\delta\exp)^{(n)}(z)}{A_n}-G_h(z)\right|
 \le C_B \exp\{ H_h(t)-c_B\sqrt{r\lambda_h}\}.                          \tag{10}
$$
We detail the sum since a large jump in the prescription may put the winning level far above the first one.

* For $j\ge s$ the amplitude difference is nonnegative, vanishes on the winning run and is at most the assigned weight elsewhere. Other kept profiles cost at most the sum of $C(1+r\lambda_l)e^{H_l}$. By (9) there are $O(1+\log(r\lambda_h))$ lower levels at exponentially small relative cost, and the higher levels grow at least geometrically, giving the bound in (10).
* For discarded levels at least $\lambda_h/2$, (8) costs in total at most $C e^{H_h-c' r\lambda_h}$ because the starting indices $l$ are distinct integers at least $r\lambda_h/(4\epsilon)$. For any smaller discarded level, its preceding kept ancestor has level below $\lambda_h/2$ and at least its height. Apply (9) to that ancestor, retaining $e^{-cl}$ from (8) for summation.
* The actual weights before $s$ are bounded by (4) and the first peak estimate following (7), using (9) if the first run does not win. The backward extension of the winner before $s$ has an exponentially small tail by the same ratio argument. Finally $e^t/A_n$ is harmless. We have $A_n\ge1$ eventually and $H_s(t)\ge c r\lambda_s-O(1)$ with $\lambda_s\ge V_n/2\to\infty$. Again apply (9) if needed.

## 6. Zeros of a gently declining profile

We justify that a perturbation as in (10) has a zero within $C\sqrt{r/\lambda_h}$ of any given point of modulus $t_0$, for sufficiently large fixed $B$. All constants below are independent of $B$ before it is chosen. The threshold for $rV_n$ may subsequently be increased. Write $k=k_h(t)$ and $Q=\sqrt{k}$. Throughout the annulus $k\asymp r\lambda_h$. Normalize the weights by their peak and write $v_m=a^h_{k+m}(t)/a^h_k(t)$, extended by zero to negative indices $k+m$. Then
$$
 |\Delta^p(v_m-e^{-m^2/(2k)})|
 \le C (Q^{-1}+\epsilon) Q^{-p} e^{-c|m|/Q},\qquad p=0,1,2.            \tag{11}
$$
Here $\Delta$ is forward difference. To see the uniformity, on $|l|\le k/2+3$ the log ratio
$$
 \ell_l=\log(tu^h_{k+l-1}/(k+l))
$$
exists by (5). Its value at zero is $O(1/k)$ by the peak crossing, since adjacent slopes change by at most $\epsilon/r$ and are comparable to $\lambda_h$. Direct subtraction gives
$$
 \ell_l=-l/k+O(1/k+l^2/k^2+\epsilon |l|/k),\qquad
 \ell_{l+1}-\ell_l=-1/k+O((1+|l|)/k^2+\epsilon/k).
$$
Compared with the Gaussian log ratio $-(l-1/2)/k$, the differences of order zero and one are bounded respectively by $C\gamma(1+|l|/Q)^2/Q$ and $C\gamma(1+|l|/Q)/Q^2$, where $\gamma=Q^{-1}+\epsilon$. Both log ratios decrease at least $c/k$ per step, giving Gaussian upper tails here. Summation yields $|\log(v_m/e^{-m^2/(2k)})|\le C\gamma(1+|m|/Q)^3$. For the two differences use $\Delta v_m=v_m E_m$ and $\Delta^2v_m=v_m(\Delta E_m+E_m E_{m+1})$, where $E_m=e^{\ell_{m+1}}-1$. Subtract the corresponding Gaussian formulas as in [the proof of (13)](fourier.md#uniform-gaussian-approximation-at-the-moving-maximum), absorbing polynomial factors into the Gaussian. Beyond $|m|=k/2$ monotone ratios bound both tails and their first two differences by $C e^{-c|m|}$. This proves (11), including any truncation at a zero slope.

By [the quadratic Fourier bound (11) and the two-phase calculation following (13)](fourier.md), the Gaussian sum has modulus at most $C\sqrt Q$ and at some angle within $C/Q$ of each angle has modulus at least $c\sqrt Q$. These constants are uniform in $n+k$ and $Q$ for large $Q$. By the same Fourier bound applied to (11) above the replacement costs at most $C'(Q^{-1}+\epsilon)\sqrt Q$. All constants here are uniform for $0<\epsilon\le1/100$. Now fix $P$ so large that $C'\epsilon<c/4$. Taking $rV_n$ large as well, (10) preserves the two bounds up to fixed factors after multiplying by $e^{H_h(t)}$. Write
$$
 U(t)=H_h(t)+\tfrac14\log k_h(t).
$$

For completeness we detail the passage from high values to zeros. Write $\tau=\sqrt{r/\lambda_h}$ and let $z_0$ have modulus $t_0$. Put $F=(g+\delta\exp)^{(n)}/A_n$. On any disk of radius $\tau$ within the interior of the annulus, with room for a sufficiently large fixed multiple of $\tau$, one has
$$
 \int_{\rm disk} |\log|F(z)|-U(|z|)|\,dA(z)\le C\tau^2.             \tag{12}
$$
In fact in this region the thresholds $t_j=j/u^h_{j-1}$ at which the peak index changes are spaced between $c/\lambda_h$ and $C/\lambda_h$. This follows from the monotone slopes, (5), the upper bound on declines and $j\asymp r\lambda_h$ there. Thus throughout a fixed multiple of $\tau$ around a point of modulus $t$, $U(|z|)$ differs from the harmonic function
$$
 H_h(t)+k_h(t)\log(|z|/t)+\tfrac14\log k_h(t)
$$
by $O(1)$, by integrating the peak index in $\log t$. The logarithm of the modulus is bounded above by $U+O(1)$, and a point within $C\tau$ of the center on the same circle attains at least $U-O(1)$. Apply submean at this point on a disk containing the given one, using the harmonic comparison to bound the integral of the nonnegative deficit. This proves (12).

Take $d=D\tau$ with $D$ large but fixed and $B>4D$ sufficiently large to leave room for (12). On $|z-z_0|\le d$, $\log k_h(|z|)$ differs from $\log k_h(t_0)$ by $O(1)$ with an absolute constant. Cover by $O(D^2)$ local disks. Testing the Laplacian against a smooth cutoff supported on this disk and equal to one on its central half, with $0\le\chi\le1$ and $|\Delta\chi|\le C/d^2$, (12) gives
$$
 \int \chi\,d\nu(F)=\frac1{2\pi}\int\chi\,\Delta H_h+O(1).
$$
The error constant is independent of $D$. The radial height is piecewise linear in the logarithmic radius, with unit slope jumps at the thresholds, so the measure on the right before the error puts one unit uniformly on each threshold circle. There are at least $c d\lambda_h$ thresholds within $d/4$ of $t_0$, each contributing at least $c d/r$ by arc length. The main term is at least $c D^2$. Choose $D$ large enough, then $B$ and the lower threshold for $rV_n$. This proves existence of a zero.

## 7. Conclusion

From any point of modulus $r$ move first along its radius to modulus $t_0$, then to the zero just found. The total distance is $O(\sqrt{r/\lambda_s}+\sqrt{r/\lambda_h})=O(\sqrt{r/V_n})$. When $rV_n$ is bounded, apply the result at radius a fixed sufficiently large multiple of $1/V_n$ to get distance $O(1/V_n)$ by the triangle inequality. This proves (1) at all radii with one constant. The perturbation and final dilation of Section 2 finish the proof.
