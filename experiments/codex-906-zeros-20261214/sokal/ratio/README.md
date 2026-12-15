# The second zero and the ratio of the first two

Write
$$
 E_q(z)=\sum_{k\ge0}q^{k(k-1)/2} z^k/k!,\qquad Z_j=-z_j
$$
for its zeros $z_j$ ordered by modulus, with multiplicity. This
note uses the [first-zero theorem](../README.md), including
$|z_1|<|q||z_2|$ for $0<|q|\le1$, $q\ne1$, and the
[uniform Airy estimate](../edge.md). It adds two computer-assisted
boundary comparisons. The claims are proposed results pending review.

**Claims.** At $0<|q|\le1$, $q\ne1$, the second zero is simple
and unique in modulus, with
$$
                         |z_2|<|q||z_j| \qquad(j\ge3).
$$
Here the inequality applies to every further zero that exists.
The function $qZ_2$ is nonvanishing and holomorphic on the open
disk with value 2 at zero. Define
$$
              F=\frac{z_1}{z_2},\qquad \eta_2=\frac{2}{qZ_2}.
$$
Both $F$ and $1-\eta_2$ have **strictly positive Taylor coefficients
in every positive degree** and constant term zero. For $\eta_1=1/Z_1$, set
$b_{j,n}=[q^n](1-\eta_j)$. Put
$\lambda=380459234/86506785$. We have the sharp bounds
$$
       \tfrac{10}{9} b_{1,n}\ \le\ b_{2,n}\ \le\ \lambda b_{1,n}
                         \qquad(n\ge2).
$$
Equality on the left occurs exactly at $n=2$ and on the right
exactly at $n=12$. The upper bound also holds at $n=1$.
The two laws thus differ by a redistribution of mass from degree
one alone.

The [power theorem](powers.md) determines all $t>0$ for which
$(F/q)^t$ has nonnegative coefficients. They form an interval
$[t_0,\infty)$ with $0.18886996<t_0<0.18886997$.
The degree-six coefficient determines the threshold.

The ratio assertion is [Sokal's Big Conjecture 7, p. 16](https://webspace.maths.qmul.ac.uk/p.j.cameron/csgnotes/sokal/talk1.pdf#page=16),
with strict positivity. He reports checks through degree 136 and
a negative coefficient for the next consecutive ratio in degree 13.
For the second zero these statements include the corresponding cases
of [Sokal's Big Conjectures 1, 2, 4 and 5](https://webspace.maths.qmul.ac.uk/p.j.cameron/csgnotes/sokal/talk1.pdf#page=7).
This is his index 1, or index 2 in [Kuznetsov, (7) and Conjectures
1–3](https://arxiv.org/pdf/2412.02462#page=3). In particular $qZ_2/2$
is the reciprocal of $1-(1-\eta_2)$ and has strictly positive
coefficients. This does not
settle the corresponding questions for all higher zeros.

## 1. Identifying the branch inside the disk

Here is what the [two boundary counts](boundary.md) and
[derivative estimates](estimates.md) establish. On $|q|=1$, $q\ne1$,
there are two simple zeros of strictly smaller modulus than every
other zero. The first and second have different moduli. In addition
$\Re(qZ_2)>0$. The proofs use local descriptions on the circle
and do not require interior continuation of the second zero.

For $0<|q|<1$ the second zero exists by Hadamard factorization
since the function is transcendental of order zero. Any second
zero is simple because $E'_q(z)=E_q(qz)$ and
$|z_1|<|qz_2|<|z_2|$. Near zero,
$$
                      qE_q(w/q)\longrightarrow w+w^2/2
$$
locally uniformly, by the power series. Thus $qZ_2$ near zero
is unique and extends holomorphically with value 2 by Rouché and
the implicit function theorem. The function $U=\log(|q||z_2|)$
is continuous and superharmonic on the open disk, as it is locally
a minimum of finitely many harmonic functions.

Repeat [the winding argument](../winding.md). In an inner annulus
near the boundary, the scaled second zero $q Z_2$ is unique and
misses the closed negative real axis. Away from 1 use the boundary
results and continuity. Near 1 use the uniform estimate for the
first three zeros with $\epsilon=-\log q$, giving
$\epsilon q Z_2\to 1/e$ in $\Re\epsilon>0$ as well as strict
separation. Thus the winding on each circle in this annulus is
zero. The mass of $-\Delta U$ inside that circle equals minus
$2\pi$ times the winding, so $U$ is harmonic throughout the disk.
If there is a tie, each minimizing branch remains minimizing locally
by the minimum principle applied to its harmonic difference from $U$.
Ties therefore form an open and closed set by simplicity and local
finiteness, and there is no tie near zero. The local branches glue
to the asserted holomorphic function.

For the stronger gap let $R_3$ be the minimum modulus after removing
these two zeros. The [local averaging argument](../README.md)
for the first gap applies again, so
$$
                  \log(|q| R_3/|z_2|)
$$
is superharmonic for $0<|q|<1$, even at collisions among the
remaining zeros. Since
$q^3 E_q(w/q^2)\to w^2/2+w^3/6$
locally uniformly, this expression tends to $\log(3/2)$ at zero.
Its boundary lower limits are nonnegative by the counts and
continuity, using just $R_3\ge |z_2|$ near 1. The strong minimum
principle yields strict positivity.

## 2. Finite Fourier corrections

Both $F,\eta_2$ extend continuously to the closed disk, including
$F(1)=1$, $\eta_2(1)=0$ by the Airy estimate. Their Taylor
coefficients at zero are real by conjugation. Use
$D=q\partial_q=i\,d/d\theta$ at $q=e^{-i\theta}$. Termwise
smoothness of the defining series on compact $z$-sets and
simplicity justify the angular derivatives away from 1.

To prove the comparisons directly, write
$$
            M=\eta_2-\tfrac{10}{9}\eta_1,\qquad N=\lambda\eta_1-\eta_2 .
$$
Use the following cosine polynomials with zero constant term.
In [exterior.py](exterior.py) the tuples start at degree one.
Divide all entries by the indicated integer to get the coefficients
of $\cos(j\theta)$ in order.

| Polynomial | Tuple | Divisor | Degree |
|---|---|---|---|
| $P$ | COS | 100 | 9 |
| $T_M$ | RECIP | 100 | 31 |
| $T_N$ | UPPER | 10,000 | 104 |

The [derivative estimates](estimates.md) give, for $0<\theta\le\pi$,
$$
  P(\theta)-\Re D^2F>0,\qquad T_A(\theta)+\Re D^3 A>0\quad(A=M,N).
  \tag{1}
$$

For the first sign write $P=\sum_j p_j\cos(j\theta)$ and put
$$
          U(\theta)=\Re F(e^{-i\theta})-
                              \sum_j p_j\cos(j\theta)/j^2 .
$$
Then $U''>0$ by (1) and $U'(\pi)=0$ by symmetry. Thus $-U'$ is
positive and strictly decreasing. It is integrable since $U(0)$
is finite. Pairing positive half-waves of $\sin(n\theta)$ with
the following negative half-waves, keeping the unpaired positive
one when $n$ is odd, shows that for $n>9$
$$
   0<\int_0^\pi -U'(\theta)\sin(n\theta)\,d\theta
     =n\int_0^\pi U(\theta)\cos(n\theta)\,d\theta
     =\frac{\pi n}{2}[q^n] F .
$$
The boundary Fourier coefficients follow by taking limits of
the interior ones using continuity.

For either $A=M,N$ write $T_A=\sum_j t_j\cos(j\theta)$ and set
$$
          V(\theta)=\Im A(e^{-i\theta})-
                              \sum_j t_j\sin(j\theta)/j^3 .
$$
Here $V'''>0$, $V''(\pi)=0$ and $V(0)=V(\pi)=0$. So $-V''$ is
positive and strictly decreasing. It is integrable since the
concave function $V$ has finite $V(\theta)/\theta$ limit at zero,
by $M(q)\sim(8e/9)(1-q)$ and
$N(q)\sim(\lambda-2)e(1-q)$. In particular $V'$ stays bounded.
As in [the first reciprocal sign argument](../inverse.md),
for $n>\deg T_A$ we now have
$$
  0<\int_0^\pi -V''(\theta)\sin(n\theta)\,d\theta
    = n^2\int_0^\pi V(\theta)\sin(n\theta)\,d\theta
    =-\frac{\pi n^2}{2}[q^n]A.
$$
Neither argument differentiates an asymptotic error at the
singular endpoint.

## 3. Finite coefficients

The function **finite** in [exterior.py](exterior.py) uses only
exact rational arithmetic to find the remaining signs. With
$b_k=k(k-1)/2$, $Z=Z_1$ and $W=qZ_2$ the equations are
$$
 Z=1+\sum_{k\ge2}(-1)^k q^{b_k}Z^k/k!,\quad
 0=q-W+W^2/2+\sum_{k\ge3}(-1)^k q^{b_{k-1}}W^k/k!.
$$
At $W(0)=2$ the derivative of the quadratic part is one. Hence
every step is triangular. Compute $F=qZ/W$ and $\eta_2=2/W$ by
ordinary division, and likewise $\eta_1=1/Z$. The code checks
strict positivity through degree 105 for $F$, and both comparisons
through degree 104 with exactly the stated equality cases.
This finishes the comparisons. Together with the
[first reciprocal sign theorem](../inverse.md), it gives the
desired strictly positive signs for $1-\eta_2$ from degree 2
onwards. At degree one the sign holds directly. We have
$$
 F=q/2+q^2/6+5q^3/72+\cdots,\qquad
 1-\eta_2=q/6+5q^2/18+\cdots .
$$

## 4. Consequences for probability laws

The two positive series have total mass one by monotone convergence.
For $0<r\le1$ and $|q|=r$, $q\ne r$, we have
$|F(q)|<F(r)$ by the strict triangle inequality on the first two
terms. For $0<r<1$,
$$
 D^2\log F(r)=\operatorname{Var}_r(J)>0,\qquad
       \Pr_r(J=j)=r^j [q^j]F(q)/F(r).
$$
This does not require positivity of the logarithm's own coefficients.

Writing $a_j>0$ for the Airy parameters of [the turning-point
estimate](../edge.md), set $c_j=2^{-1/3}a_j$. As $y=1-q\downarrow0$,
$$
  F=1-(c_2-c_1)y^{2/3}+O(y),\qquad
  \eta_2=2e y(1-c_2 y^{2/3}+O(y)).
$$
Consequently the unweighted ratio law has infinite mean. The law
$1-\eta_2$ has mean $2e$ and infinite second moment, since a finite
second moment would give a bounded quadratic remainder after the
linear term. The mean statements follow by taking the difference
quotient and applying monotone convergence to the geometric sums.

Let $X_j$ have probability generating function $1-\eta_j$.
The sharp bounds imply that for each integer $k\ge1$,
$$
                \tfrac{10}{9}\Pr(X_1>k)<\Pr(X_2>k)<\lambda\Pr(X_1>k).
$$
There is a coupling attaining the minimum possible probability of
disagreement. Sample $X_1$ and keep its value unless it is one.
In that case, with probability $2/3$ redraw from the law with masses
$3(b_{2,n}-b_{1,n})$ at $n\ge2$. Its total mass is one since
$b_{1,1}-b_{2,1}=1/3$, and its mean is $1+3e$. The output has
the law of $X_2$, with probability $1/3$ of change, necessary
already by the mass difference at one.

There is also a convolution identity,
$$
    \frac{\eta_2}{2e(1-q)}
          =\frac{F(q)}{q}\cdot\frac{\eta_1}{e(1-q)}.
$$
The two normalized quotients of $\eta_j$ by $1-q$ are the generating
functions of the laws with masses $\Pr(X_j>k)/\mathbb E X_j$ at
$k\ge0$. Thus the second such law is the convolution of the first
with the ratio law shifted down by one.

## Replay

Run the [parent verification](../README.md) for the dependencies
and then run the following here with Python 3.9 or later and a C++17
compiler named "c++".

    python3 -IB replay.py

The local replay covers 7,949 exterior contour cells and 90,112 small
arc cells, 3,072 derivative cells each with both roots and 356 rational
exterior intervals. It also checks the logarithmic derivative bound,
the finite coefficient signs and the power threshold, and
requires controls to fail on a box crossing a known zero, an incorrect
angular cutoff, a shifted second-root proposal and altered quadratic
terms. The same binary64 and rounding assumptions as in
[the small arc proof](../arc.md) apply. No downloads are needed.
These finite checks and the surrounding arguments have not undergone
external review or formal verification.
