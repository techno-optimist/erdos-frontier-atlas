# The first zeros of the deformed exponential near the parameter 1

This is a research draft for review. We use the normalization fixed by \(E_q'(z)=E_q(qz)\),
\[
 E_q(z)=\sum_{k\ge0}q^{k(k-1)/2} z^k/k!.
\]
See [Eremenko's list of Sokal's conjectures](https://www.math.purdue.edu/~eremenko/dvi/sokal.pdf). Sokal has already indicated [Airy asymptotics by saddle points](https://www.homepages.ucl.ac.uk/~ucahad0/sokal_EPSRC_research.pdf#page=6). The points to check here are uniformity up to tangential approaches, and exclusion of any closer zeros outside the Airy scaling window.

**Claim.** Put \(q=e^{-\epsilon}\), with \(\Re\epsilon>0\), and take principal powers. Write \(0<a_1<a_2<\cdots\) for the positive numbers with \(\operatorname{Ai}(-a_j)=0\). For every fixed \(J\), as \(\epsilon\to0\) in this whole half-plane, the first \(J\) zeros in order of increasing modulus are simple and satisfy
\[
 z_j(q)=-\frac{e^{-1-\epsilon/2}}{\epsilon}
 \left(1+2^{-1/3}a_j\epsilon^{2/3}+O_J(|\epsilon|)\right).
 \tag{1}
\]
Thus \(|z_j|<|q||z_{j+1}|\) simultaneously for \(1\le j\le J\) when \(0<|\epsilon|\) is sufficiently small in terms of \(J\). The same claims hold for \(\Re\epsilon=0\) by continuity, away from \(\epsilon=0\). No effective threshold is asserted here.

## 1. An integral and its turning point

Write \(\tau=|\epsilon|,\ \theta=\arg\epsilon\). Complex conjugation allows \(0\le\theta<\pi/2\). Use the scaled variable \(u=-e^{1+\epsilon/2}\epsilon z\). The Gaussian Fourier integral term by term gives
\[
 E_q(z)=\frac{1}{\sqrt{2\pi\epsilon}}\int_{\mathbb R}
 e^{-\Phi(t)/\epsilon}\,dt,\qquad
 \Phi(t)=t^2/2+u e^{it-1}.
 \tag{2}
\]
For fixed parameters absolute convergence justifies the interchange. At \(u=1\) the saddle at \(t=-i\) has vanishing second derivative.

First consider
\[
 u=1+2^{-1/3}\epsilon^{2/3}\lambda,\qquad |\lambda|\le C.
\]
Use the contour through \(-i\) with incoming and outgoing rays \(t=-i+r e^{i\beta}\), \(r\ge0\), at angles
\[
 \beta_-=5\pi/6+\theta/3,\qquad
 \beta_+=\pi/6+\theta/3.
\]
Both rays point into the upper half-plane. The real axis deforms to this contour since \(\cos(2\beta-\theta)>0\) for the sectors swept out and \(e^{it}\) stays bounded there after translating the vertex.

For \(u=1\) let \(H(r)=\Re[e^{-i\theta}(\Phi(-i+r e^{i\beta})-\Phi(-i))]\). Uniformly on both rays,
\[
 H(r)\ge c\min(r^3,r)
 \tag{3}
\]
with an absolute \(c>0\). Indeed \(H(0)=H'(0)=H''(0)=0\) and
\[
 H''(r)=\sin\beta-e^{-r\sin\beta}\sin(\beta-r\cos\beta),\qquad
 H'''(r)=e^{-r\sin\beta}\cos(r\cos\beta).
\]
Thus \(H'''\) is bounded below by a positive constant on \([0,1]\). On \([1,3]\) the second derivative is nonnegative. To see this, on the outgoing ray the angle \(\beta-r\cos\beta\) stays in \([-\pi,\beta]\) with \(\beta\le\pi/3\), and on the incoming ray it stays in \([\beta,2\pi]\) with \(\beta\ge5\pi/6\). On the outgoing ray for \(r\ge3\), \(H''\ge 1/2-e^{-3/2}>0\). On the incoming ray for \(r\ge3\),
\[
 H(r)\ge (\sin\beta)r^2/2+r\sin(\beta-\theta)-1-\cos\theta
 \ge r/2-1,
\]
since \(\cos\theta\le3\sin\beta\) and \(\sin(\beta-\theta)\ge1/2\). This proves (3).

Changing \(u\) changes the phase difference by at most \(|u-1|\min(r,2)\). Set \(t=-i+(2\epsilon)^{1/3}v\). On the new rays of arguments \(5\pi/6,\pi/6\), Taylor expansion gives
\[
 -\frac{\Phi(t)-\Phi(-i)}{\epsilon}
 =i(v^3/3-\lambda v)+O_C\!\left(\tau^{1/3}(|v|^4+|v|^2)\right).
\]
The bound is uniform since the derivatives of the exponential on each ray are bounded. For \(r\le1\) the real parts of both exponents are at most \(-c_1|v|^3+C_1|v|\), by (3). The difference between their exponentials is bounded by the displayed error times the exponential of this common upper bound. For \(r\ge1\) the tails are exponentially small by (3). Thus
\[
 \frac{\sqrt{2\pi\epsilon}\ e^{\Phi(-i)/\epsilon}}
 {2\pi(2\epsilon)^{1/3}}E_q(z)
 =\operatorname{Ai}(-\lambda)+O_C(\tau^{1/3}).
 \tag{4}
\]
Here we used the [Airy contour integral](https://dlmf.nist.gov/9.5.E4) with \(t=-iv\) in the standard Airy variable.

## 2. Excluding competing zeros

For each fixed \(C\), we claim that any zero with \(|u|\le1+C\tau^{2/3}\) must have \(|1-u|=O_C(\tau^{2/3})\). Suppose instead a sequence of such zeros has \(|1-u|/\tau^{2/3}\to\infty\). Take a subsequence for which \(u\) converges.

Choose a saddle \(t_0=-iw\) where
\[
 w e^{1-w}=u,\quad |w|<1,\quad
 d=1-|w|,\quad d/\tau^{1/3}\to\infty,\quad |1-w|=O(d).
 \tag{5}
\]
If the limit is different from 1, this follows by continuity of the inverse inside the unit disk. Indeed for \(|u|<1\), \(w=u e^{w-1}\) has a unique solution in the open disk by Rouché. For \(|u|=1\), a solution on its boundary requires \(w=1=u\). Taking radial limits and using the implicit function theorem gives the required local inverse at every other point of the unit circle. If \(u\to1\), take
\[
 1-w=\sqrt{2(1-u)}+O(|1-u|).
\]
This branch follows by local analytic inversion after taking a square root. Since \(\Re(1-u)\ge-C\tau^{2/3}\), the square root has real part comparable to \(\sqrt{|1-u|}\) along the assumed sequence. This gives (5).

Let
\[
 \alpha=\theta/2,\quad D=-\log|w|,\quad L=D/\sin\alpha.
\]
The case \(w=0\) cannot give a zero. When \(\alpha=0\) set \(L=\infty\). Deform the contour in (2) to the diagonal
\[
 t=t_0+e^{i\alpha}s,\qquad -L\le s<\infty
\]
preceded, if \(L<\infty\), by a horizontal ray from the left ending at the initial point of this diagonal. The deformation uses a bounded vertical shift on the left and a rotation through angles between \(0\) and \(\alpha\) on the right. Each is valid for fixed parameters by Gaussian decay.

On the diagonal put \(U=\Re[e^{-i\theta}(\Phi(t)-\Phi(t_0))]\). Then \(U(0)=U'(0)=0\) and
\[
 U''(s)=1-\Re(w e^{i e^{i\alpha}s})\ge1-|w|e^{-s\sin\alpha}.
\]
For positive \(s\) this is at least \(d\), and for \(-L\le s\le0\) it is at least \(d(1-|s|/L)\) by concavity of the lower bound. Hence \(U(s)\ge d s^2/3\) throughout. Substitute \(s=\sqrt{\tau/d}\,y\). On bounded \(y\)-intervals the exponent after removing the saddle value is
\[
 -\frac{1-w}{2d}y^2+O\!\left(\sqrt{\tau/d^3}\,|y|^3\right).
\]
The Gaussian bound and \(L\sqrt{d/\tau}\ge\sqrt{d^3/\tau}\to\infty\) now show that the diagonal integral, after removing \(e^{-\Phi(t_0)/\epsilon}\), equals
\[
 e^{i\alpha}\sqrt{\tau/d}
 \left(\sqrt{\frac{2\pi d}{1-w}}+o(1)\right).
 \tag{6}
\]
The quantity in parentheses stays bounded away from zero by (5).

It remains important to control the horizontal ray as \(\theta\) approaches \(\pi/2\). For \(h\ge0\) write
\[
 t=t_0-L e^{i\alpha}-h,\quad
 K=D\cot\alpha+h,\quad \psi=\arg w-K,\quad
 A=\cos\theta,\quad B=\sin\theta,\quad \sigma=\log|u|.
\]
Now \(u e^{it-1}=e^{i\psi}\), and \(\Im t=\sigma-1\). Along this ray let \(V(h)=\Re[e^{-i\theta}(\Phi(t)-\Phi(t_0))]\). Differentiation gives
\[
 V'(h)=A(K-\Im w+\sin\psi)+B(1-\cos\psi-\sigma).
\]
Since \(\Im w=|w|\sin(\psi+K)\le|w|(\sin\psi+K)\), completing the square in \(\sqrt{2(1-\cos\psi)}\) gives
\[
 \begin{aligned}
 V'(h)&\ge AdK-A^2d^2/B+\tfrac12 B(1-\cos\psi)-B\sigma\\
 &\ge \tfrac12 AdK+\tfrac12 B(1-\cos\psi)-B\sigma .
 \end{aligned}
 \tag{7}
\]
Indeed \(A/B=\cot(2\alpha)\le\frac12\cot\alpha\) and \(D\ge d\).

If \(A\ge1/2\), then \(V'(h)\ge c d^2\) eventually, using \(K\ge d\) and \(\sigma\le C\tau^{2/3}=o(d^2)\). If \(A<1/2\), use
\[
 \int_0^h (1-\cos(\psi_0-v))\,dv
 \ge h-2|\sin(h/2)|\ge c\min(h^3,h)
\]
and (7). This gives \(V(h)-V(0)\ge c_2\min(h^3,h)-C\tau^{2/3}h\). Consequently the absolute horizontal contribution after removing the same saddle value is at most
\[
 e^{-d L^2/(3\tau)}
 O_C\!\left(\tau/d^2+\tau^{1/3}\right)
 =o(\sqrt{\tau/d}).
\]
For the last comparison put \(b=d/\tau^{1/3}\to\infty\) and use \(L\ge d\). This contradicts cancellation of (6), proving the claim.

## 3. Identifying the first zeros

By (4), Rouché's theorem and the [simple negative zeros of the Airy function](https://dlmf.nist.gov/9.9.i), each fixed \(a_j\) gives one simple zero with \(\lambda=a_j+O_j(\tau^{1/3})\). Simplicity of the Airy zeros also follows from uniqueness for its differential equation. Choose \(C\) greater than \(2^{-1/3}a_{J+1}+1\). By Section 2, all competing zeros in \(|u|\le1+C\tau^{2/3}\) lie in a fixed compact \(\lambda\)-disk. On a slightly larger disk with no Airy zero on its boundary, (4) gives only the stated Airy zeros, each once. Their moduli satisfy
\[
 \log|u_j|=2^{-1/3}a_j\tau^{2/3}\cos(2\theta/3)+O_j(\tau).
\]
As \(\cos(2\theta/3)\ge1/2\), the order is strict, with consecutive logarithmic gaps greater than \(\Re\epsilon\) for sufficiently small \(\tau\). This proves (1) and the claimed separation. The estimates are uniform for \(\Re\epsilon>0\). At fixed small nonzero imaginary \(\epsilon\), local uniform convergence of the defining series and Rouché on circles between these uniformly separated zeros give the boundary statement.
