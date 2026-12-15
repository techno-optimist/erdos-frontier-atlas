# An additional term at the Airy edge

Use the notation and the two deformed rays of [the edge note](edge.md), with \(\tau=|\epsilon|\), \(A(\lambda)=\operatorname{Ai}(-\lambda)\), and write \(\mathcal E(\lambda)\) for the normalized left side of (4). For every fixed \(C\), uniformly for \(|\lambda|\le C\) and \(\Re\epsilon>0\),
\[
 \mathcal E(\lambda)
 = A(\lambda)+2^{-2/3}\epsilon^{1/3}
   \left(\frac56\lambda^2 A(\lambda)+\frac13 A'(\lambda)\right)
   +O_C(\tau^{2/3}).
 \tag{A}
\]
As in the original argument, conjugation allows \(0\le\arg\epsilon<\pi/2\).

Indeed let \(G=-(\Phi(t)-\Phi(-i))/\epsilon\), \(G_0=i(v^3/3-\lambda v)\), and \(t=-i+(2\epsilon)^{1/3}v\). Expanding the exponential in \(\Phi\) one order further gives
\[
 G-G_0=2^{-2/3}\epsilon^{1/3}(\lambda v^2-v^4/6)
    +O_C(\tau^{2/3}(|v|^3+|v|^5)).
\]
This follows by expanding the part with \(u=1\) through degree four and the part multiplied by \(u-1\) through degree two. All Taylor remainders are uniform by boundedness of the exponential on the rays. On the part \(|t+i|\le1\), both real parts \(\Re G\) and \(\Re G_0\) are at most \(-c|v|^3+C'|v|\), by (3). Therefore
\[
 |e^G-e^{G_0}-(G-G_0)e^{G_0}|
 \le \tfrac12|G-G_0|^2 \exp(-c|v|^3+C'|v|).
\]
Use the preceding expansion or the first-order bound
\(|G-G_0|\le C''\tau^{1/3}(|v|^2+|v|^4)\).
All remainders integrate absolutely to \(O_C(\tau^{2/3})\), and the complementary tails are exponentially small by (3). Under the Airy integral, multiplication by \(v^2\) gives \(-A''=\lambda A\). Multiplication by \(v^4\) gives \(A^{(4)}=\lambda^2 A-2A'\). This proves (A).

At a simple Airy zero \(a_j\), the root already has \(\lambda_j-a_j=O_j(\tau^{1/3})\). Substitute this in (A), expand \(A\) at \(a_j\), and divide by the nonzero derivative. This gives
\[
 \lambda_j=a_j-\tfrac13 2^{-2/3}\epsilon^{1/3}+O_j(\tau^{2/3}),
 \qquad
 u_j=1+2^{-1/3}a_j\epsilon^{2/3}-\epsilon/6+O_j(\tau^{4/3}).
\]
In the original variable,
\[
 \boxed{z_j=-\frac{1}{e\epsilon}
   -\frac{a_j}{2^{1/3}e}\epsilon^{-1/3}
   +\frac{2}{3e}+O_j(\tau^{1/3}) .}
\]
The ordering and the passage to the boundary are those of the edge note, since the preceding first-order approximation is unchanged.
