# A single crossing at the scale of the tree area

Consider the two distributions in [Sokal's programme, pp. 6–7](https://www.homepages.ucl.ac.uk/~ucahad0/sokal_EPSRC_research.pdf#page=6).
In the notation of [the graph coefficient argument](graph_sign.md) write
$$
 b_m=[q^m](1-\eta),\qquad p_{n,m}=[q^m](1-A_n),
 \qquad N=n^{3/2},\quad t=m/N.
$$
Throughout, $n$ is sufficiently large, so both are probability laws
on the positive integers by the proposed sign proofs. They agree
through $m=n-1$ as already indicated by Sokal. But the mean of the
first law is $e$, whereas each law in the second family has infinite
mean by the branch exponent $1-1/n$ at 1.

**Proposed transition theorem.** There is a smooth real function
$\psi$ vanishing for $t\le0$ such that, uniformly in $m\ge1$,
$$
               \frac{n^4}e(p_{n,m}-b_m)=\psi(t)+o(1).             \tag{1}
$$
It has **exactly one zero on the positive axis**, at a number
$t_*\in(0.675,0.676)$. It is negative below that zero, has positive
derivative there, and is positive above it. In particular for every
fixed $0<\delta<t_*$, as $m$ increases from $\lceil\delta N\rceil$
to infinity, the difference changes sign exactly once for all
sufficiently large $n$, allowing at most one tie. The change occurs at
$(t_*+o(1))N$. This assertion alone says nothing about the sign
throughout the range $n\le m=o(N)$.

For $c=d_1/\Gamma(-5/3)=0.76969\ldots$, the local asymptotics are
$$
 \frac{n^4}e p_{n,m}\sim
 \begin{cases}
 c t^{-8/3},& t\to0,\quad m\to\infty,\\
 c t^{-8/3}+\psi(t),& t\text{ in a compact subset of }(0,\infty),\\
 t^{-2+1/n},& t\to\infty .
 \end{cases}                                                     \tag{2}
$$
In particular the last exponent keeps its $1/n$ even for arbitrarily
large degrees. For any real $\alpha<1$,
$$
 \frac{n^{5/2}}e \sum_{m\ge1}(m/N)^\alpha |p_{n,m}-b_m|
        \longrightarrow \int_0^\infty t^\alpha |\psi(t)|\,dt.    \tag{3}
$$
This gives a sharp equivalent for total variation by setting $\alpha=0$
and dividing by two. The constant on the right then equals
$2\int_{t_*}^\infty\psi(t)\,dt$ before the division.

## 1. The transform and the exact initial agreement

Write $g_j=d_j-d_1$ and, in the closed right half-plane away from 0,
$$
 R(s)=\sum_{j\ge1}e^{-g_j s^{2/3}}
     =\frac{M(s)e^{d_1 s^{2/3}}}{\sqrt{2\pi}\,s}.
$$
We use the smooth compact convergence and bounds of Sections 1–4 of the
[graph argument](graph_sign.md), together with [nonvanishing on the
axis](sign_bounds.md). The identity for $M$ extends to the open
half-plane. Indeed the Laplace transforms $M_n$ and all their fixed
derivatives are uniformly bounded on the closed half-plane by the
moment estimates. Subsequential compact limits exist with every
fixed number of derivatives, and the values on the positive imaginary
axis identify the limit by Schwarz reflection applied to the
difference. The limit satisfies $M(0)=1$. By eventual zero exclusion
for $T_n$ and Hurwitz, $M$ has no zeros in the open right half-plane.
Use the logarithm of $R$ tending to zero at infinity. The absolute
decay of all terms beyond the first is uniform there since
$\Re s^{2/3}\ge |s|^{2/3}/2$.

Define
$$
 \psi(t)=-\frac1{2\pi}\int_{\mathbb R} e^{itu}\,iu\log R(iu)\,du .
                                                                    \tag{4}
$$
The integrand is conjugate symmetric and the transform smooth.
In fact set
$$
 D_n(u)=\frac{nN}e(\eta-A_n)(e^{-iu/N})\quad (|u|\le\pi N)
$$
and extend by zero elsewhere. For each $u\ne0$,
$D_n(u)\to-iu\log R(iu)$. To see the branch explicitly,
take the logarithm of $\widehat C_n/\eta^n$ with value zero at $q=0$.
At $q=-1$ it is real by nonvanishing on the real segment. It therefore
agrees with the small logarithm for $U\le u\le\pi N$ by (5) in the
graph argument. On compact subintervals of $u>0$ continuation gives
convergence to the stated branch. Near zero (3) there bounds this
logarithm by $C+|\log u|$ using $M_n(0)=1$ and a uniform first
derivative bound. Now use $A_n=\eta\exp((\log R_n)/n)$, with $R_n$
of that argument, and $N|\eta|\ll |u|$ to obtain
$$
 |D_n(u)|\le
 \begin{cases}
 C |u|^{1/2}(1+|\log |u||), &0<|u|\le1,\\
 C |u|e^{-c_0|u|^{2/3}}, & |u|\ge1 .
 \end{cases}                                                     \tag{5}
$$
Here and below positive constants are independent of large $n$.

Let $\psi_n$ be the inverse Fourier transform of $D_n$ with the
positive sign in the exponent as in (4). Dominated convergence
gives uniform convergence on the entire real line of $\psi_n$ and
each fixed derivative. On the mesh $t=m/N$ it gives (1) since
$nN^2=n^4$. In particular $\psi$ vanishes on $t\le0$ by analyticity
of the two generating functions in the disk, equality of their
constant terms and vanishing mesh size.

There is a useful strengthening for very small $t$. Uniformly at
the positive mesh points,
$$
                    |\psi_n(t)|\le C e^{-c_1/t^2}.                \tag{6}
$$
Indeed (5) gives $\|\psi_n^{(k)}\|_\infty/k!\le(C_1\sqrt k)^k$ for
every integer $k\ge1$ by a gamma integral and Stirling's formula.
If $m<n$ there is exact agreement. Otherwise $t\ge n^{-1/2}$.
Interpolate the real function $\psi_n$ on the first $k$ zero
values $0,1/N,\ldots,(k-1)/N$ for $k\le n$.
The Lagrange remainder is bounded by $(C_1t\sqrt k)^k$.
Take $k=\lfloor c_2/t^2\rfloor$ with $c_2$ sufficiently small for
small $t$, and enlarge the constant elsewhere.

## 2. The far tail

For $K(v)=(\sin(v/2)/(v/2))^2$ let $L_n$ be as in Sections 6–8
of the graph argument. Identity (K1) gives, for $m\ge256$,
$$
             \frac{n^4}e p_{n,m}
              =\frac1{\pi t}\int_0^{\pi N}L_n(u)K(tu)\,du .       \tag{7}
$$
For $u\ge1$ we have $|L_n(u)|\le C u^{2/3}$ by the third derivative
bound $O(\theta^{-4/3})$ for $\eta$, the exponentially decreasing
comparison there and boundedness of the correcting polynomial.
For $0<u\le1$ the same section gives
$$
         L_n(u)=u^{-1/n}(a_n+O(u)),\qquad a_n\to1.
$$
Letting $v=tu$, the integral of $v^{-1/n}K(v)$ up to $t$ tends to
$\pi$ as $n,t\to\infty$. Use dominated convergence and
$\int_0^\infty K(v)\,dv=\pi$ by Plancherel. The error term with
$O(v/t)$ has vanishing integral in these variables by the same
majorant. The contribution of $u\ge1$ to (7) is $O(t^{-3})$.
This proves the last line of (2), and gives an upper bound
$C t^{-2+1/n}$ for all $t\ge1$.

At bounded positive $t$ away from zero, the limit in (7) is
strictly positive. The same majorants apply on compact sets of
$t$, and the two lower bounds of Section 9 of the graph argument
apply to the limiting profile too. Using [the reciprocal
asymptotic](coefficients.md) in (1) now proves the middle line of
(2), as well as the first line for $m\to\infty$, $t\to0$.
The tail bound above and (6) give integrable bounds for the weighted
Riemann sums for every fixed $\alpha<1$ by taking $n$ sufficiently
large. This proves (3), and the same argument without absolute
values for $\alpha=0$ gives $\int_0^\infty\psi(t)\,dt=0$.

The [crossing estimate](crossing.md) proves the asserted signs and
simplicity of the zero of $\psi$. Uniform convergence of the first
derivative of $\psi_n$ gives strict increase on a fixed neighborhood
of $t_*$. Outside it the signs follow on compact subsets away from zero
by uniform convergence and, as $t\to\infty$, by the last line of (2)
and the faster decay of $b_m$. This proves the stated single change
of sign on $m\ge\delta N$.

## 3. A probabilistic consequence

The function $\log R$ is completely monotone on $(0,\infty)$.
In fact it is the Laplace transform of the strictly positive
unimodal function
$$
              H(t)=-\int_0^t\psi(v)\,dv,\qquad t>0 .
$$
Its mode is $t_*$. To check the transform, shift (4) to any
vertical line $\Re s=a>0$. The horizontal pieces have exponentially
small integrals at infinity, and $s\log R(s)$ tends to zero at 0.
Fourier inversion on this line applies since $\psi$ is supported
on the positive half-axis and integrable. This gives
$\int_0^\infty e^{-at}\psi(t)\,dt=-a\log R(a)$ as required.
Positivity follows from the single crossing and zero integral.
By [the large-$t$ formula](crossing.md) $H(t)\sim1/t$.
Thus the total variation distance between the graph law and the
limiting law is asymptotic to $eH(t_*)n^{-5/2}$.

For example, for any $a>0$ the ratio $R(a+s)/R(a)$ is the Laplace
transform of a compound Poisson law. Use jump intensity measure
$e^{-at}H(t)\,dt$, which is finite of mass $\log R(a)$.
This gives a probability interpretation for the limiting transform.
It does not identify a finite graph process for Sokal's coefficients.
