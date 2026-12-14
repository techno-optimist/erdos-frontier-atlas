# From one disk to every bounded region

Let $V_n>0$ tend to infinity in any manner, let $G$ be a finite positive growth envelope, and write
$$
 W_j^{(A)}=\max_{0\le i\le j}\{V_i-A(j-i)\},\qquad
 P_W(r)=\log\sup_{k\ge0}\frac{r^k}{k!}\prod_{j<k}W_j .
$$

**Theorem.** Each of the following conditions implies the others.

1. There is a transcendental entire $f$ with $\log M_f(r)\le G(r)$ eventually and at least $c V_n$ zeros of $f^{(n)}$ in $|z|\le K$ for every large $n$, counted with multiplicity, for some $c,K>0$.
2. With the same growth bound there is a real entire transcendental $f$ all of whose derivatives, including order zero, have only simple zeros, and for every $R>0$
   $$
    \operatorname{dist}(z,Z(f^{(n)}))
      \le C_R \frac{\sqrt{1+V_n|z|}}{V_n}
       \quad (|z|\le R,\ n\ge n_R).                                   \tag{1}
   $$
3. For some $A,a>0$ one has $P_{W^{(A)}}(ar)\le G(r)$ for all sufficiently large $r$.

The area argument in [the schedule note](schedules.md) and the [variance bound](drops.md) give $2\Rightarrow1\Rightarrow3$. The [sparse construction](gaps.md) gives an elementary direct proof of $3\Rightarrow1$. Here we show $3\Rightarrow2$. Dependence on $R$ matters. In contrast to the nondecreasing case, the global bound with a single constant does not follow in general, as shown in [the examples](drops.md).

## 1. Declining slopes produce binomial series

Assume 3 and abbreviate $W=W^{(A)}$. Increase $A$ if needed so $A\ge1$ (this decreases $W$). Define the nondecreasing integer sequence
$$
 U_j=j+\lceil W_j/A\rceil .
$$
Indeed $W_{j+1}\ge W_j-A$. Take $T_0=U_0$, and for $j\ge1$ put
$$
 T_j=
 \begin{cases}
 U_j & \text{if }U_j-j\ge 2(T_{j-1}-j),\\
 T_{j-1} & \text{otherwise}.
 \end{cases}                                                         \tag{2}
$$
Then $T_j$ is nondecreasing, and
$$
 W_j/(2A)\le T_j-j\le W_j/A+1 .
$$
In particular $T_j-j$ is positive. At each change of value there is a jump by at least a factor two in the positive remaining length, with the same inequality also when the old length is zero.

Use a sufficiently small fixed $b>0$ that $b(T_j-j)\le(a/4) W_j$ for all $j$ (use $\inf W_j>0$). Put
$$
 B_k=b^k\prod_{j<k}(T_j-j),\qquad
 f_0(z)=\sum_{k\ge0}\xi_k B_k z^k/k!,\qquad
 \xi_k=\cos(\pi\alpha k^2),\quad \alpha=(\sqrt5-1)/2 .
$$
As in [the schedule proof](schedules.md#2-a-collection-of-exponential-series), the absolute majorant is entire and $o(e^{G(r)})$, with $G(r)/r\to\infty$.

Fix $n$. Let $D$ run through the distinct degrees $T_{n+j}-n$ for $j\ge0$, in increasing order, starting with $D_0=T_n-n\ge V_n/(2A)$. Write $s_D$ for the first $j$ giving that degree. Use $(D)_j=D!/(D-j)!$ for $j\le D$, and zero otherwise. For
$$
 a_j=B_{n+j}/(B_n b^j),\qquad c_D=a_{s_D}/(D)_{s_D},
$$
we have
$$
 a_j=\max_D c_D(D)_j,\qquad c_{D_0}=1 .                               \tag{3}
$$
Indeed the ratio $a_{j+1}/a_j=T_{n+j}-n-j$ is at most $D-j$ before $s_D$ and at least $D-j$ thereafter for $j<D$. Equality holds in (3) at every index assigned to $D$. In particular if $D<E$ are consecutive and $s=s_E$, then
$$
 s\le D,\quad c_E/c_D=(D)_s/(E)_s,\qquad E-D\ge D-s .                \tag{4}
$$
The last inequality follows from (2).

At radius $t$ put $x=\log(1+bt)$, $H_D(x)=\log c_D+Dx$. The positive binomial series for degree $D$ sums to $e^{H_D(x)}$. Its normalized absolute weights are probabilities for a binomial random variable with $D$ trials and success probability $p=bt/(1+bt)=1-e^{-x}$. As before, the upper envelope of these lines is locally a finite maximum by convergence of the absolute majorant at every larger radius.

## 2. Small jumps occur too late to matter

Fix $R>0$ and work on $0\le t\le R+1$. Put $X=\log(1+b(R+1))$. Fix a small constant $0<\delta<e^{-X}/10$. Keep $D_0$ and each degree $E$ with preceding degree $D$ satisfying $E-D\ge\delta D$. Kept degrees grow by a factor at least $1+\delta$.

For a discarded $E$ we have $s=s_E>(1-\delta)D$ by (4), so $s/E>1-2\delta$. Further, for all large $n$,
$$
 \log(c_D/c_E)
 =\sum_{j<s}\log\frac{E-j}{D-j}
 \ge (E-D)\sum_{j<s}\frac1{E-j}
 \ge (E-D)\log\frac{E+1}{E-s+1}
 > (E-D)X.
$$
Here $E-s+1\le 2\delta E+1$ and $E\ge D_0\to\infty$. Thus a discarded line never wins, by comparison with its predecessor.

We must also bound the aggregate contribution of discarded degrees. For each discarded $E$ **only use coefficients assigned to it** in (3). All such indices are $\ge s_E>(1-2\delta)E$, whereas $p\le1-e^{-X}$. Their sum at $t$ is at most $e^{H_E(x)-cE}$ for a constant $c=c_X>0$. Indeed for a binomial variable $Y$, use Markov's inequality on $e^{hY}$ and
$$
 \log(1-p+p e^h)-h(1-2\delta)\le -c
$$
for small fixed $h>0$, by the uniform negative derivative at zero. Since the degrees are distinct integers the discarded terms cost at most $C e^{\max H_D-cD_0}$. We will need a bound on the scale of the **winning** degree, which can be far greater than $D_0$. We refine the sum below.

## 3. Isolating a binomial model

Take $0<r\le R$ and suppose $r D_0$ is sufficiently large. For a large fixed $L$ there exists $t_0$ with
$$
 r\le t_0\le r+C_\delta L\sqrt{r/D_0}
$$
and a kept degree $D$ winning for $|t-t_0|\le L\sqrt{r/D}$. Indeed delete portions of that length at each end of each kept winning interval in the $t$ variable, as in [the exponential construction](schedules.md#3-near-any-radius-there-is-a-single-dominant-line). The total length is at most $2L\sum_{\rm kept}\sqrt{r/D}=O_\delta(L\sqrt{r/D_0})$. Take $C_\delta$ strictly larger than this implied constant. Increasing the lower threshold for $rD_0$ puts these neighborhoods in $[0,R+1]$ with $r/2\le t\le2r$.

In the smaller interval $|t-t_0|\le(L/2)\sqrt{r/D}$, every competing line, discarded or kept, satisfies
$$
 H_E(x)-H_D(x)\le -c_R L |E-D|\sqrt{r/D},                              \tag{5}
$$
by comparison at the appropriate endpoint using $dx/dt\ge b e^{-X}$. For any other kept degree the difference $|E-D|$ is at least $c_\delta\max(D,E)$. As in [the schedule proof](schedules.md), the number of smaller kept degrees is $O_\delta(1+\log(rD))$ and the larger ones grow geometrically. Their total cost is $O(e^{H_D-c_R'\sqrt{rD}})$.

For discarded $E\ge D/2$, sum the bound $e^{H_D-cE}$ of Section 2. For smaller discarded $E$ use (5) as well as that bound, obtaining $e^{H_D-c_R L\sqrt{rD}/2-cE}$. Summing gives the same final estimate for discarded terms as for the other kept degrees.

Define
$$
 F_{n,D}(z)=\sum_{j=0}^D \binom Dj \xi_{n+j}(bz)^j .
$$
Subtract the coefficients of the winning binomial from (3). The difference in each nonnegative amplitude is zero at indices assigned to $D$ and at most the assigned amplitude elsewhere. Therefore on the smaller annulus
$$
 \left|\frac{f_0^{(n)}(z)}{B_n c_D}-F_{n,D}(z)\right|
 \le C_R (1+b|z|)^D e^{-c_R'\sqrt{rD}}.                               \tag{6}
$$
The same holds with $f_0$ replaced by $f_0+\varepsilon e^z$ for $|\varepsilon|\le1$. Indeed $B_n\to\infty$, and $H_D\ge c_R rD$ on this annulus if $D=D_0$. Otherwise (5) against $D_0$ and geometric separation give $H_D\ge c_R'\sqrt{rD}$, using $H_{D_0}\ge0$. Constants may be decreased.

## 4. Zeros of the binomial model

We supply the local estimate used with (6). Fix $0<t\le R+1$ and write
$$
 p=\frac{bt}{1+bt},\qquad k=\lfloor (D+1)p\rfloor,\qquad
 Q^2=Dp(1-p)\asymp_R Dt .
$$
For $Dt$ sufficiently large, the maximum binomial probability is attained at $k$, is comparable to $Q^{-1}$ by Stirling, and its relative weights $v_m=\Pr(Y=k+m)/\Pr(Y=k)$ satisfy
$$
 \sum_{m\in\mathbb Z}|v_m-e^{-m^2/(2Q^2)}|\le C_R .                  \tag{7}
$$
To see this, for $|l|\le c_R Q^2$ with small fixed $c_R$ expand the logarithm of the ratio
$$
 \frac{v_l}{v_{l-1}}=\frac{D-k-l+1}{k+l}\frac{p}{1-p}.
$$
Since $|k-Dp|\le1$ and $Dp,D(1-p)\ge Q^2$, its logarithm is $-l/Q^2+O((1/Q^2)+l^2/Q^4)$. Summation gives
$$
 |\log v_m+m^2/(2Q^2)|\le C(|m|/Q^2+|m|^3/Q^4)
$$
in this range. Both weights are at most $C e^{-c m^2/Q^2}$ there by taking $c_R$ small. The exponential difference inequality now gives (7) on this range, by summation of the Gaussian times the displayed error. Beyond both endpoints the binomial has outward ratios bounded away from one by monotonicity and the endpoint expansion, and both tails are exponentially small in $Q^2$.

By [the quadratic sum bound and the two-phase calculation in (11)–(14)](fourier.md), applied to the Gaussian at scale $Q$ with $N=n+k$, the modulus of the Gaussian chirp with these cosine coefficients is at most $C\sqrt Q$ everywhere in angle, and at least $c\sqrt Q$ somewhere within $C/Q$ of each angle. The calculation is uniform in $N$ and uses no relation between $Q$ and $N$. The error (7) costs only $O_R(1)$. Consequently $|F_{n,D}|$ is bounded above by a constant times
$$
 \exp U(t)=(1+bt)^D(Dt)^{-1/4}
$$
on $|z|=t$ and below by a positive constant times the same quantity within angular distance $C_R/\sqrt{Dt}$ of any angle.

These estimates persist under the error (6) wherever the relevant arc is available. They imply a zero within $B_R\sqrt{t_0/D}$ of any point of modulus $t_0$ in (6), for sufficiently large fixed $B_R$ and then $L>4B_R$. Here are the details to track the constants. Set $\tau=\sqrt{t_0/D}$ and center at such a point. Throughout a disk of radius $B_R\tau$ the above estimates hold for the perturbed binomial, with witnesses within $C_R\tau$ of points in the interior half of the disk. At any witness $v$, approximate $U(|z|)$ by its affine tangent there on the disk of radius $(C_R+2)\tau$ about $v$. The error is $O_R(1)$, since the Hessian is $O_R(D/t_0)$ when $Dt_0$ is large. Hence by submean applied at $v$, on each radius-$\tau$ disk in the interior half the $L^1$ discrepancy between the perturbed log modulus and $U$ is $O_R(\tau^2)$. Constants are independent of $B_R$ once $B_R$ is large and $Dt_0$ sufficiently large in terms of it. A cover by $O(B_R^2)$ such disks and a smooth cutoff supported in the interior half, equal to one in the interior quarter, give a bounded error $O_R(1)$ when testing the Laplacian, exactly as in [Section 5 of the schedule note](schedules.md#5-real-coefficients-and-simple-zeros-everywhere). But
$$
 \Delta U(|z|)=\frac{Db}{|z|(1+b|z|)^2}\gtrsim_R \tau^{-2}
$$
contributes at least $c_R B_R^2$. Choose $B_R$ so that the contribution is strictly positive after the error. This proves the zero assertion.

Starting at $z=re^{i\theta}$ we have moved at most $C_R\sqrt{r/D_0}$ in radius and then $O_R(\sqrt{r/D})$ locally. Since $D\ge D_0\ge V_n/(2A)$ this gives (1) for $rD_0$ large. For bounded $rD_0$ apply the result at a fixed sufficiently large multiple of $1/D_0$, at cost $O_R(1/D_0)$. Finally choose a real $|\varepsilon|\le1$ to ensure all derivatives have simple zeros by the countable-exception argument in [the schedule note](schedules.md). This one choice works on every compact set and proves the theorem.
