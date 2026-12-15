# All nontrivial reliability zeros of complete graphs lie in the open unit disk

**Proposed computer-assisted proof.** We use \(p\) for edge failure probability and \(q\) for its reciprocal when passing from reliability to connected graphs. The result answers [Buys, Question 4.1, p. 7](https://arxiv.org/pdf/2604.07541#page=7) and implies [Sokal's Big Conjecture 3, p. 8](https://webspace.maths.qmul.ac.uk/p.j.cameron/csgnotes/sokal/talk1.pdf#page=8). This concerns complete graphs. The general Brown–Colbourn assertion for arbitrary graphs is false.

## 1. Reduction to a boundary estimate

Use \(C_n(v), T_n(q)=C_n(q-1)/(q-1)^{n-1}\) of [the preliminary argument](../reliability.md). These are respectively the generating polynomial of connected simple graphs on \(n\) labelled vertices by edges, and the tree activity polynomial. For every \(n\ge2\) we claim
\[
 T_n(q)\ne0\qquad (|q|\le1).
 \tag{1}
\]
As \(\operatorname{Rel}(K_n;p)=p^{\binom n2}C_n(1/p-1)\) for \(p\ne0\), this gives the assertion in the title. The case \(n=1\) is trivial.

The finite proof below handles \(2\le n\le79\). Fix \(n\ge80\) and use the [least-zero theorem](../README.md) to form
\[
 B_n(q)=-\frac{z_1(q)^n C_n(q-1)}{(n-1)!}.
\]
It is holomorphic in the open disk. On the closed disk except 1 the Hadamard formula (3) in the preliminary argument gives
\[
 B_n(q)=1+\sum_{j\ge2}\left(\frac{z_1}{z_j}\right)^n .
 \tag{2}
\]
It suffices to show that \(B_n\) avoids the closed negative real axis on \(|q|=1,\ q\ne1\). Indeed near \(q=1\) in the closed disk the Airy estimate and \(T_n(1)=n^{n-2}\) give
\[
 B_n(q)\sim\frac{e^{-n} n^{n-2}}{(n-1)!(1-q)} .
\]
Since \(\Re(1-q)>0\) there, this ensures avoidance also in a punctured neighborhood relative to the closed disk. Elsewhere continuity and compactness extend avoidance to an inner collar of the circle. The argument principle on each concentric circle in this collar shows that \(B_n\) has no interior zeros. This proves (1) including the boundary.

## 2. Away from \(q=1\)

By conjugation use the lower semicircle. Write \(q=(t-i)/(t+i)\) for \(0\le t\le32\). In the notation of [the exterior certificate](../exterior.md), let \(\Delta\) be the computed error bound in its Section 2. At the least zero \(|z_1|\le R(1+\Delta)/L\), and every other zero has modulus greater than \(R\), since the entire annulus from \(R(a)\) to \(R(b)=R\) is clear. Use even the weaker lower radius \(R(a)=rR\). Jensen at \(z=0\) gives \(\#\{j:|z_j|\le v\}\le ev\) for every \(v>0\), by using the outer radius \(ev\). Therefore
\[
 \sum_{j\ge2}|z_1/z_j|^n \le
 \frac{n}{n-1}e\,rR\,Y^n,\qquad Y=\frac{1+\Delta}{rL}.
\]
Indeed integrate the count against \(n |z_1|^n v^{-n-1}\) from \(rR\). On every accepted interval [segment.py](../segment.py) verifies \((80/79)3 R Y^{80}<1\), implying \(Y<1\) here and strict dominance in (2).

## 3. Near \(q=1\)

Put \(q=e^{-ih^3},\ 0<h\le13/32\). These arcs overlap since \(2\arctan(1/32)<1/16<(13/32)^3\). Use
\[
 u_j=-i e^{1+ih^3/2} h^3 z_j,\qquad m_j=h^{-2}\log |u_j|,\qquad x=nh^2.
\]
The [small-arc derivative certificate](../derivative.md), specifically (3) and (5) there, gives \(u_1=e^{h^2 s}\) with
\[
 0.9<m_1=\Re s<0.95,\qquad 1.5<\Im s<1.65 .
\]
If \(x\le4\), the [two exact moments and characteristic function bound](moments.md) place an argument of \(B_n\) strictly between \(-\pi\) and \(\pi\). In particular this calculation includes the phase of \(q\) in \((q-1)z_1=2q u_1\sin(h^3/2)/(e h^3)\).

Suppose now that \(x\ge4\). We have the following strict separations with multiplicities counted.

| Range | Number below cutoff | Cutoff in \(m_j\) |
|---|---:|---:|
| \(0<h\le13/32\) | 1 | \(5/4\) |
| \(0<h\le3/8\) | 2 | \(19/10\) |
| \(0<h\le1/4\) | 3 | \(5/2\) |

No \(m_j\) is equal to the corresponding cutoff. The first row is [the initial arc proof](../arc.md). For the other two rows, [the outer sectors](count.md) and [the central sectors](counts.md) cover each entire counting circle since \(6.4\cdot1.9<12.25\) and \(5\cdot2.5=12.5\). The count is constant by continuity. As \(h\downarrow0\), the first four values \(m_j\) tend to \(2^{-4/3}a_j\) by [the edge estimate](../edge.md). The first four \(a_j\) lie respectively in \((2.3,2.4),(4,4.1),(5.5,5.6),(6.7,6.8)\) by [DLMF Table 9.9.1](https://dlmf.nist.gov/9.9.v). This gives the counts.

For the absolute remainder in (2) we need to bound \(\sum_{j\ge2}e^{-x(m_j-m_1)}\). Put \(N(m)=\#\{j:m_j\le m\}\). For a tail beyond cutoff \(M\), an upper bound is
\[
 x\int_M^\infty N(m)e^{-x(m-0.95)}\,dm.
\]
By (3) of [the counting note](count.md) this is at most
\[
 \frac{n}{n-1}h^{-3}\exp\big(-(n(M-0.95)-M)h^2\big).
 \tag{3}
\]

* For \(3/8\le h\le13/32\), use (3) with \(M=1.25\) to bound the whole remainder by \(0.79\). The largest bound is at \(n=80,\ h=3/8\).
* For \(1/4\le h\le3/8\), pay \(e^{-0.30x}\) for the second zero and use (3) with \(M=1.90\) for the rest. The sum is less than \(0.86\) by setting \(n=80,\ h=1/4\).
* For \(0<h\le1/4\), pay \(e^{-0.30x}+e^{-0.95x}\) for the second and third zeros. Set \(M=5/2\). By (1) of the counting note, \(N(m)\le51m^{3/2}e^{mh^2}\) for \(m\ge M\). Using \(m^{3/2}\le M^{3/2}e^{3(m-M)/(2M)}\), the total remainder is at most
\[
 e^{-0.30x}+e^{-0.95x}
 +51 M^{3/2}\frac{x}{x-h^2-3/(2M)}
    \exp\big(-(M-0.95)x+Mh^2\big)<0.90.
\]
For the last comparison take \(x=4,\ h^2=1/16\) independently.

Thus \(\Re B_n>0\) for \(x\ge4\), completing the proof for every \(n\ge80\).

## 4. The finite range

Run `python3 -IB finite.py`. It computes \(C_n(q-1)\) successively by subtracting from \(q^{\binom n2}\) the sum
\[
 \sum_{k=1}^{n-1}\binom{n-1}{k-1}C_k(q-1)q^{\binom{n-k}2}
\]
over proper components of vertex 1. Exact synthetic division by \(q-1\) a total of \(n-1\) times gives the coefficients of \(P=T_n\), checked nonnegative with \(P(1)=n^{n-2}\).

Here is a short proof of the integer Schur test used to avoid rapid growth in coefficient size. Put \(d=\deg P,\ S=2^{3n+48}\). Let \(A_d\) be \(SP/P(0)\) with each coefficient floored. Descend from \(j=d\) to 1 with \(A_j(0)=S\) and \(\deg A_j\le j\). Let \(w=[q^j]A_j,\ v=w/S\), requiring \(|v|<1\). For \(w=0\) just drop the zero coefficient. Otherwise floor the coefficients of
\[
 B=\frac{A_j(q)-v q^j A_j(1/q)}{1-v^2}
\]
to form \(A_{j-1}\). The degree has dropped and the constant is still \(S\).

Now ascend, starting with \(A_0=S\) and a lower bound \(L=S\) for its modulus on the unit circle. If \(A_{j-1}\) is zero-free on the closed disk then by Rouché so is
\(A_{j-1}(q)+v q^j A_{j-1}(1/q)\), and its boundary modulus is at least \((1-|v|)L\). Replacing \(A_{j-1}\) by \(B\) gives exactly \(A_j\). The change costs at most \(2j\) on the boundary from rounding. Hence if \(\lfloor(1-|v|)L\rfloor-2j>0\), use this as the updated \(L\) and conclude zero exclusion for \(A_j\) by Rouché again. When \(w=0\) the step is exact and \(L\) unchanged. Finally \(L>d+1\) covers the initial flooring by the same argument. This proves (1) for every order checked. The replay also requires rejection of four polynomials with zeros in the closed disk.

## Scope of the check

The calculation needs `finite.py`, `angle.py` and `counts.cpp` from this directory as well as `segment.py`, `arc.cpp` and `derivative.cpp` from the parent. The latter three establish the boundary parameters, radii and angular information used here. The proof also needs the analytic lemmas, including the Airy estimate and the holomorphic least-zero construction. The reciprocal-coefficient sign theorem and the ineffective large-order theorem are independent cross-checks and are not needed for (1).
