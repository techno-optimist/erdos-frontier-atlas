# Which finite products of graph roots are coefficientwise positive?

Let $A_n=\widehat C_n^{1/n}$ as in [the graph theorem](../../graph_sign.md).
Fix a nonzero real polynomial $h(X)=\sum_{j=0}^d a_j X^j$. Take all
branches at zero, and put
$$
 W_n=\prod_{j=0}^d A_{n+j}^{a_j},\qquad
 G_n=\log W_n=\sum_{j=0}^d a_j\log A_{n+j}.
$$

**Proposed classification.** For every sufficiently large $n$,
depending on $h$, the following are equivalent.

1. $W_n$ has nonnegative Taylor coefficients.
2. $G_n$ has nonnegative Taylor coefficients.
3. Either $h(1)<0$, or $h$ is strictly positive on $(0,1)$ and
   has a zero of multiplicity **one or two** at 1.

In the affirmative cases every positive power of $W_n$ has
nonnegative coefficients. For both $G_n$ and these powers
positivity is strict in all positive degrees when $h(1)<0$.
Otherwise the positive degrees with strictly positive coefficients
are exactly $m\ge n+\operatorname{ord}_0 h$. Thus after exponential
tilting and normalization each affirmative product gives a
compound Poisson law.

In particular the first and second alternating differences in order of
$\log A_n$ are eventually coefficientwise nonnegative, including
$$
                  \log\frac{A_n A_{n+2}}{A_{n+1}^2}.
$$
Every higher fixed alternating difference fails. The third one has
a negative coefficient already at degree $\lfloor 0.49n^{3/2}\rfloor$
for all sufficiently large $n$. These results build on the estimates
for [adjacent orders](neighbors.md), [the saddle point](../../saddle.md)
and [the profile](profile.md). They involve no effective order threshold.

## 1. Reduction to the endpoint at 1

Write $N=n^{3/2}$,
$L_n=\log R_n^*=\log(\widehat C_n/\eta^n)$, $\eta=-1/z_1$.
Then
$$
 G_n=h(1)\log\eta+\sum_j \frac{a_j}{n+j}L_{n+j}.
$$
All series are holomorphic for $|q|<1$ once $n$ is sufficiently
large. We have $[q^m](-\log\eta)\gg 1/m$ for every $m\ge1$.
Indeed strict positivity follows from that of $1-\eta$ in positive
degrees, and the asymptotic is $1/m+O(m^{-5/3})$ by (1) of the
graph proof. To bound the error, integrate the remainder after removing
$-\log(1-q)$ by parts once. Integrate its first derivative directly
on $|\theta|\le1/m$ and by parts again elsewhere, using the bounds
$O(|\theta|^{2/3-j})$ for derivatives of orders $j=1,2$.
Also $[q^m] L_n=O(1/m)$ uniformly. On $m\le N$ use the boundary
integral $O(1/N)$ of $|L_n|$ in §2 of the saddle argument, and on
$m>N$ use $1/m+O(nm^{-5/3})$ from the same section.
This proves sufficiency when $h(1)<0$ by exponentiation. When
$h(1)>0$ the coefficient of degree one of both series is negative.

Suppose $h(1)=0$. We can absorb $X^{\operatorname{ord}_0 h}$ by
increasing $n$, so assume $h(0)\ne0$. For fixed $0<r<1$,
uniformly on $|q|=r$, §1 of the saddle proof gives
$$
 G_n(q)=\frac{F(q)^n}{n}
  \left(\sum_j\frac{a_j F(q)^j}{1+j/n}+O(e^{-c_r n})\right),
 \qquad F=z_1/z_2.                                           \tag{1}
$$
Here $c_r>0$. The values $x=F(r)$ increase from 0 to 1, and if
$h(x)<0$ then $G_n(r)<0$ and $W_n(r)<1$ for all large $n$.

Even a zero $x=F(r)$ of multiplicity $k\ge1$ in the open interval
rules out both positivity claims. At $q=r$ the bracket in (1)
is $O(n^{-k})$ by expansion of $(1+j/n)^{-1}$ in powers of $n^{-1}$
and vanishing of $(X\partial_X)^a h(x)$ for $a<k$. At
$q=r\exp(i/\sqrt n)$ the bracket is asymptotic to
$$
             \frac{h^{(k)}(x)}{k!}(irF'(r))^k n^{-k/2}.
$$
Indeed terms of orders $1\le a<k$ in the same expansion are
$O(n^{-a-(k-a)/2})$. The prefactor loses only a constant factor
in modulus relative to $q=r$, since $|F(q)/F(r)|^n\to e^{-V(r)/2}$
with $V(r)$ the tilted variance in the saddle proof. This violates
the modulus bound for nonnegative coefficients of $G_n$, and
equally of $W_n-1=G_n+O(G_n^2)$.

We may therefore write
$$
 h=(1-X)^k g,\qquad k\ge1,\qquad
 g(X)=\sum_j g_j^* X^j>0 \quad (0\le X\le1).
$$

## 2. Fixed differences at the transition and above

Let $D f_n=f_n-f_{n+1}$, with $q$ fixed, and
$n^{\overline a}=n(n+1)\cdots(n+a-1)$. For $k\ge1$ define
$$
 P_{n,k}=\frac{n^{\overline{k+1}}}{k!}D^k\log A_n
        =\sum_{a=0}^k \frac{n^{\overline a}}{a!}D^aL_n.           \tag{2}
$$
The identity follows by differencing $L_n/n$. Start with
$P_{n,0}=L_n$ and use
$P_{n,k+1}=P_{n,k}+nD P_{n,k}/(k+1)$ on both sides.

Set $K_0=H$ from [the transition law](../../transition.md),
so $H'=-\psi$, and define
$$
 K_{k+1}(t)=\frac{k+5/2}{k+1}K_k(t)+\frac{3t}{2(k+1)}K_k'(t).
                                                                  \tag{3}
$$
For every fixed $k\ge1$ we have
$$
 \begin{array}{ll}
 N[q^m]P_{n,k}=K_k(m/N)+o(1)
    &\text{on compact subintervals of }0<m/N<\infty,\\[2pt]
 [q^m]P_{n,k}=1/m+O_k(N/m^2)&\text{when }m/N\to\infty .
 \end{array}                                                       \tag{4}
$$

Here are details extending §§1–3 of the adjacent-order proof.
Keep its notation $q=e^{-s/N}$, $s=iu$, $w=N(1-q)$,
$B_j=w e^{-jH_0}R_j^*$ with the common $N$.
The value estimates (4), (5) there hold for every fixed difference
order $a$, since their proofs allow any fixed power of
$1-r_j$ or $1-\widetilde r_j$ in the zero sums.
Specifically with $f_j=B_j$, $X=0$ on the inner interval, or
$f_j=R_j^*-1$, $X=|u|^{2/3}$ on the outer interval,
$$
  |D^a f_j|\ll_a n^{-a} e^{-cX}\qquad (n\le j\le 2n-a).
$$

For clarity, to obtain the mixed bounds for $a\ge1$ let
$D_h f_j=f_j-f_{j+h}$, $E_h=(n/h)^a D_h^a f_n$.
For $2ah\le n$, $E_{2h}$ is the binomially weighted average of
the same expression as $E_h$ at shifts $jh$, $0\le j\le a$,
with weights $2^{-a}\binom aj$. Each difference from $E_h$
is $O_a((h/n)e^{-cX})$ by writing $D_{jh}D_h^a$ as a sum of
$jh^{a+1}$ shifted unit differences of order $a+1$.
The crude bound for its $l$th derivative in $u$ is
$O_l((n/h)^a e^{C_* X})$ with $C_*$ independent of $l$ as
in the adjacent-order proof. Interpolating on a one-sided interval
of length
$$
           (h/n)^{(a+1)/l} e^{-(C_*+c)X/l}
$$
gives a bound $O((h/n)^{1-(a+1)b/l} e^{-c_b X})$ for derivative
order $b$, with both exponents positive for sufficiently large $l$.
Summing dyadically as there proves
$|\partial_u^b n^a D^a f_n|\ll_{a,b} e^{-c_b X}$.

These mixed bounds pass to the logarithms of $B_j$ on the inner
range and $R_j^*$ on the outer range, for fixed differences at $n$.
Indeed these factors are bounded away from zero and close to one
another for bounded shifts, with the same branches as in the
adjacent-order argument. For such a factor $Y_j$ write
$$
 Y_{n+j}=Y_n+\sum_{a=1}^j(-1)^a\binom ja D^aY_n.
$$
Expand the logarithm around $Y_n$ through any fixed order $k$ for
$0\le j\le k$. The remainder in every fixed derivative norm is
$O(n^{-k-1})$ with extra exponential decay on the outer range.
Each product of differences of total order $d$ has bound $O(n^{-d})$
in the same norms and a polynomial multiplier in $j$ of degree
at most $d$. Thus an order $a$ difference kills all $d<a$.
The outer logarithm itself has exponential decay with derivatives.

In particular $P_{n,k}$ and its fixed derivatives decay as
$O(e^{-c_b X})$ in the outer range. In the inner range
$P_{n,k}+\log w$ is uniformly bounded with all fixed derivatives,
since $L_j=\log B_j-\log w+jH_0$ and (2) cancels the linear term
for $k\ge1$. Hence $P_{n,k}+\log(1-q)$ is smooth across zero angle
and its second angular derivative has integral norm $O_k(N)$ as
in the proof of (10) for adjacent orders. This proves the second
line of (4).

For fixed $s=iu\ne0$ the zero sums give
$$
 n^a D^a R_n^*
 \longrightarrow
 (-1)^a\left.\partial_x^a R(s x^{3/2})\right|_{x=1}.
$$
In fact $n(1-r_j)\to g_j s^{2/3}$ and
$r_j^n\to\exp(-g_j s^{2/3})$ for each fixed zero, where
$g_j=d_j-d_1$. The summable strip bound of the adjacent-order proof
permits these extra fixed powers. The same limit formula holds
with logarithms on both sides. To see this, use the finite expansion
above at this fixed $s$ (where $R(s)\ne0$). In the scaled difference
only terms of total order $a$ and degree $a$ in $j$ survive.
Taking the leading terms $j^b/b!$ of the binomials gives precisely
the Taylor expansion of $\log R(s(1+y)^{3/2})$ in $y=j/n$
through order $a$ for those terms.
It follows that
$$
 P_{n,k}\longrightarrow Q_k(s)
 =\sum_{a=0}^k\frac{(-1)^a}{a!}
              \left.\partial_x^a\log R(s x^{3/2})\right|_{x=1}.
$$
The scaling identity $\tfrac32s\partial_s=x\partial_x$ on
$\log R(s x^{3/2})$ gives by telescoping
$$
                    Q_{k+1}=Q_k-\frac{3s}{2(k+1)}Q_k'.
$$
Inverse Fourier transformation on $s=iu$ yields exactly (3),
starting from the inverse $H$ of $\log R$. The integrations by
parts are valid since $sQ_k$ vanishes at zero and infinity by
the preceding bounds. The limits are smooth in $t$ and vanish for
$t\le0$, since $H$ does. The majorants for $P_{n,k}$ just obtained,
$C_k+|\log|u||$ near zero and exponential decay at infinity, give
the first line of (4) by dominated convergence.

## 3. Exactly two positive differences

Write $K=K_1$, $\chi=-K'$. By [the profile tests](profile.md),
$K>0$ on $(0,\infty)$ and $\chi<0$ up to $t=0.438$.
We claim
$$
 \begin{aligned}
 K_2&=\tfrac74 K-\tfrac34t\chi>0\qquad (t>0),\\
 K_3&=\tfrac32 K_2-\tfrac54t\chi-\tfrac38t^2\chi',
       \qquad -1.12<t K_3(t)<-1.10\quad(t=0.49).
 \end{aligned}                                                     \tag{5}
$$
The formulas follow from (3). Positivity of $K_2$ is immediate
for $t\le0.438$. For $t\ge1.5$ use §1 of the profile tests with
$B=c t^{-2/3}+t^2\psi$, $a=35/(256\pi)$, $b=a+0.07$.
There $|B-1|\le a/t+b/t^2$ and $t^2\chi<1.76$.
Integrate $\psi$ from $t$ to infinity to get
$$
 |tH-1+\tfrac35 c t^{-2/3}|\le a/(2t)+b/(3t^2).
$$
Using $K=\tfrac52 H-\tfrac32 t\psi$ gives
$|tK-1|\le 11a/(4t)+7b/(3t^2)<0.20$, enough for $K_2>0$.

For $0.438\le t\le1.5$, [convex.py](convex.py) uses the exact
intervals of [profile.py](profile.py), adding the evaluation of
$tH$. In the notation of §3 of the profile tests,
$$
 tH=\sum_{\rm words} h e^{-2b/3} H_2,\qquad
 H_2=2(a^2\operatorname{Ai}(a^2)-a\operatorname{Ai}'(a^2)).
$$
Here $a,b,h$ are the word parameters. This is the same Airy
substitution at transform power zero in
[the crossing argument](../../crossing.md), §2.
At $b\ge32$, $0<H_2\le H_5$ by the displayed factors there.
Thus the $10^{-10}$ allowance for skipped terms of the normalized
$H_5$ sum also suffices for $H_2$. On the retained interval the
same decreasing Airy factors are used. Compute $tK$ from $tH$ and
$t^2\psi$, and $t^2\chi$, $t^3\chi'$ from $B,tB',t^2B''$ as in the
profile tests. After those tests, run `python3 -IB convex.py`.
It verifies $tK_2>0$ on 63 cells and the stated bound for $tK_3$
at $0.49$.

Consequently each $K_k$ for $k\ge3$ takes a negative value.
Indeed if $K_k(t)<0$, then $(v^\lambda K_k(v))'$ is negative
somewhere on $(0,t)$ since the product vanishes at 0, where
$\lambda=(2k+5)/3$. By (3) this derivative has the sign of $K_{k+1}$.

## 4. Applying the signs to a polynomial of shifts

Now
$$
 G_n=\sum_j \frac{g_j^* k!}{(n+j)^{\overline{k+1}}}P_{n+j,k}.
$$
For $m/N\to t>0$ finite, (4) implies
$$
 n^{k+1}N[q^m]G_n\longrightarrow k!g(1)K_k(t).
$$
The same holds for $W_n-1$. In fact the integral in angle of
$|e^{G_n}-1-G_n|$ on the unit circle is
$O(1/(Nn^{2k+2}))$ by §2. Use $|G_n|^2 e^{|G_n|}$ and
$|G_n|\le C n^{-k-1}(1+|\log|u||)$ near zero, with exponential
decay in $|u|^{2/3}$ at infinity after factoring out $n^{-k-1}$.
Here the scaled variables for each fixed shift differ by factors
tending to one. Boundary extraction is justified by the local
singularity at $q=1$ for each large $n$, since the coefficient
of $\log(1-q)$ in $G_n$ is $O(n^{-k-1})$ by (2) and the graph
factorization, with analytic remainder near 1. This proves failure
for $k\ge3$ at any fixed negative point of the corresponding profile,
taking $m=\lfloor tN\rfloor$.

For $k=1,2$ the compact limit for $G_n$ is positive. In the far
range $m/N\to\infty$ the second line of (4) gives
$[q^m]G_n\sim k!g(1)n^{-k-1}/m$, also positive.
To finish, let $n\le m=o(N)$ and first suppose $m-n\to\infty$.
At the common saddle radius $r$ with $rF'(r)/F(r)=m/n$ we have
$$
 [q^m]G_n\sim
 \frac{(1-F(r))^k g(F(r))}{n}
 \frac{F(r)^n r^{-m}}{\sqrt{2\pi n V(r)}}.                         \tag{6}
$$
Here are the needed changes to §4 of the adjacent-order argument.
On its contributing arcs all $R_{n+j}^*-1$ for bounded shifts
are small. For $0\le a\le k$,
$$
 D^a(R_{n+j}^*-1)=(1-F)^a F^{n+j}
              +o\big(|1-F|^a |F|^{n+j}\big)
$$
uniformly there. For $r$ bounded away from 1 this is the same
squared-sum estimate, including $r\to0$. For $r\to1$ let
$h_r=-\log r$, $q=r e^{i\theta}$ and
$\rho=|h_r-i\theta|^{2/3}$ on a fixed small arc.
Here $|1-F|\asymp\rho$, $n\rho\to\infty$, and with
$v_i=z_2/z_i$ the error after dividing by $|F|^{n+j}$ is at most
$$
 \sum_{i\ge3}|1-r_i|^a |v_i|^{n+j}
       \ll n^{-a} e^{-c n\rho}=o(\rho^a)
$$
by the same gap and strip bound. The replacements hold also
for $D^a L_{n+j}$. For the second difference, expand both shifted
logarithms around $R_{n+j}^*$, with quadratic remainders
$O(|1-F|^2|F|^{2(n+j)})$ by the first difference estimate.
For orders zero and one the assertion follows directly from the
small logarithm and the first-order integral formula.

In (2) the term $a=k$ dominates since $n|1-F|\to\infty$.
Thus the integrand $G_n$ equals
$$
 \frac{(1-F)^k F^n}{n}\left(g(F)+o(1)\right)
$$
on these arcs, with an absolute error inside parentheses.
On the central Gaussian scale $g(F(q))/g(F(r))\to1$ since $g$
has positive minimum on $[0,1]$. The extra factor
$((1-F(q))/(1-F(r)))^k$ tends to one there as in the adjacent-order
proof and costs at most $C(1+|\theta|/h_r)^{2k/3}$ on the small
arc when $r\to1$. This fixed power is absorbed by the exponential
bound in the cited proof. Outside that arc in this last regime
all contributions are exponentially small in $n$ even before
including $r^{-m}$, again negligible since $nh_r^{2/3}=o(n)$ and
$h_r\ge1/N$. The same Gaussian integral therefore gives (6).

Finally if $m=n+j$ with $j\ge0$ fixed, use
$L_{n+i}=F^{n+i}+O_n(q^{2n})$ and $2F/q=1+q/3+O(q^2)$
from the saddle argument. This gives
$$
        [q^{n+j}]G_n\sim a_0\,2^{-n}(n/3)^j/(n j!)
$$
with $a_0=g(0)>0$, and exact zero below degree $n$.
Passing to subsequences exhausts the degree ranges. Exponentiation
gives all the claimed coefficient signs for the products and their
positive powers.

## 5. A continuous transform version

There is a parallel statement directly for the shifted Airy sum.
At every fixed $v>0$, the function of $s>0$
$$
    (-1)^k\partial_v^k\left(\frac{\log R(sv^{3/2})}{v}\right)
$$
is completely monotone precisely for $k=0,1,2$. Indeed it is
$k!v^{-k-1}Q_k(sv^{3/2})$ by the product rule. The inverse
Laplace density for $Q_k$ is $K_k$, by shifting to any line of
positive abscissa as in §2 of [the quotient argument](renewal.md).
For $k\le2$ this density is strictly positive. For $k\ge3$ take
$t>0$ with $K_k(t)<0$. Then $(-1)^l Q_k^{(l)}(l/t)$ is negative
for all sufficiently large $l$. Indeed divide the Laplace integral
for this expression by the positive integral of $x^l e^{-lx/t}$.
The normalized weight concentrates at $t$ by its gamma mean
and variance, and $K_k$ is bounded and continuous.
