## The phase condition is sharp

For the series in [the factorial note](fock.md) the stated power bounds characterize badly approximable phases. If $\alpha$ is any other real number then
$$
 \limsup_{n\to\infty}(n+1)^{1/2-1/p}\rho_n=\infty
 \qquad(p\ge2).
$$
At $p=2$ we even have $\rho_n=\infty$ for each fixed $n$. Also, for $p>1$ the optimal upper bound $O((n+1)^{-\beta/2})$ on every bounded disk fails. For irrational $\alpha$ it fails on each such disk.

Take coprime integers $a,q$, $q>0$, with $\delta=\alpha-a/q$ and $q^2|\delta|\to0$. For an irrational this is possible by failure of bad approximability, reducing fractions if necessary. For a rational repeat its reduced form. Choose $Y\to\infty$ such that
$$
 Y/q\to\infty,\qquad Y^2|\delta|\to0.
$$
Let $x=Y^2$. Then $\sqrt x\le Q\le\sqrt{px}$, uniformly in $n$. Choose $\theta$ modulo $2\pi$ so that
$$
 \theta+2\pi\alpha n+2\pi\delta x-\pi a=2\pi m/q
$$
for some integer $m$. Up to a constant phase the model $T$ is
$$
 Q^{-1/2}\sum_{j\in\mathbb Z}c_j e^{-A u_j^2/2+u_j w},
 \quad A=1-2\pi i\delta Q^2,\qquad
 c_j=\exp(\pi i a j^2/q+\pi i a j+2\pi i m j/q).
$$
The sequence $c_j$ is $q$-periodic. All coefficients in its finite Fourier expansion $c_j=\sum_{\ell=0}^{q-1}b_\ell e^{2\pi i\ell j/q}$ have modulus $q^{-1/2}$. Indeed the cyclic mean of $c_{j+h}\overline{c_j}$ vanishes for $h$ not divisible by $q$, by the geometric sum of $e^{2\pi i a h j/q}$. The mean is one for $q\mid h$. Taking the finite Fourier transform gives the assertion.

By Poisson summation of the Gaussian for each frequency, the displayed model equals, up to the same constant phase,
$$
 \sqrt{2\pi Q/A}\sum_{v\in\mathbb Z} b_{v\bmod q}
 e^{2\pi i xv/q}\exp\!\left(\frac{(w+2\pi i Q v/q)^2}{2A}\right).
$$
Since $A\to1$ and $Q/q\to\infty$, the term $v=0$ has modulus $\asymp_B\sqrt{Q/q}$ throughout $|w|\le B$ for any fixed $B$. The ratio of the summed absolute values of the other terms to this one is at most
$$
 \sum_{v\ne0} \exp(-c (Qv/q)^2+C_B|Qv/q|)=o_B(1).
$$
The normalized derivative in (3) of the factorial note differs from $T$ by $O_{p,B}(x^{-1/4})$ for *every* phase. Indeed sum both correction terms there absolutely, costing at most $C_{p,B} x^{-1/2}\sqrt Q$, and keep the same remainder estimate. Thus the derivative has no zeros in this chart for all sufficiently large $Y$. In particular the disk of radius $Br/(2Q)$ about $re^{i\theta}$ is zero-free by the local logarithm, where $r=r_n(x)$.

Take $n=\lfloor x\rfloor$. Then $r/Q\asymp n^{1/p-1/2}$, with constants independent of $B$. Taking $B$ arbitrarily large proves the first assertion. At $p=2$, fixing $n$ instead gives $r/Q\asymp1$ as $x\to\infty$. Finally take $n=\lfloor(x/r_*)^{1/\beta}\rfloor$ for a fixed $r_*>0$. Then $r\to r_*$ and $r/Q\asymp_{r_*} n^{-\beta/2}$, proving failure on any disk centered at the origin of radius larger than $r_*$. For irrational $\alpha$ we have $q\to\infty$, so the freedom in $m$ lets the centers converge to any prescribed point of modulus $r_*$. This proves the compact assertion.
