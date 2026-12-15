# Signed arithmetic and geometric means of graph roots

Use $A_n$ from [the graph theorem](../../graph_sign.md). Fix real
weights, including signed weights, on finitely many consecutive
orders. Encode them by $a(X)=\sum_j a_j X^j$, $a(1)=1$. Consider
two functions
$$
 U_n^{\rm ar}(a)=\sum_j a_j A_{n+j},\qquad
 U_n^{\rm ge}(a)=\prod_j A_{n+j}^{a_j}.
$$
The question is whether $1-U_n(a)$ generates a probability law on
the positive integers. All powers are taken at zero. All assertions
here are eventual in $n$, depending on the fixed polynomials.

**Proposed results.**

* Geometric means always give probability laws. Arithmetic means
  do so if and only if $a(x)\ge0$ for all $0\le x\le1$.
  In both affirmative cases every positive degree has strictly
  positive mass.
* For either family take distinct $a,b$ that give laws. Then the
  law for $a$ stochastically dominates the law for $b$ if and only if
  $h=a-b$ is strictly positive on $(0,1)$ and the multiplicity
  $k$ of its zero at 1 is one or two. All upper tails $>m$ are
  then strictly ordered for $m\ge n+\operatorname{ord}_0 h$ and
  equal at earlier cuts.
* For the geometric family the maximal exponent $\tau_n(a)$
  making $1-U_n^{\rm ge}(a)^\gamma$ a probability generating
  function satisfies $n(\tau_n(a)-1)\to\beta_0$ from
  [the power theorem](powers.md). The endpoints are strictly
  ordered under the same stochastic dominance, with asymptotic
  formula (4) below. For any common admissible positive exponent
  the dominance continues to hold.

For example the signed weight polynomial $(1-2X)^2$ still gives
an arithmetic probability law even with an interior zero. Its
geometric counterpart does too. The two arithmetic
laws for
$$
        a=(1+X^2)/2,\qquad b=X
$$
are strictly ordered from the first differing cut, giving eventual
strict convexity of every affected upper tail in graph order.
In the arithmetic family, comparison of the two mixtures of graph
laws is equivalent to coefficientwise comparison of the corresponding
weighted sums of $\log A_{n+j}$, by [the product classification](convex.md).

## 1. Existence of the laws

Write $N=n^{3/2}$, $m$ for degree, $t=m/N$, $s=iu$, $q=e^{-s/N}$,
$w=N(1-q)$. Use
$$
 y_j=\frac1{n+j},\quad L_{n+j}=\log(\widehat C_{n+j}/\eta^{n+j}),
 \quad B_{n+j}=\kappa_{n,n+j}M_{n+j}(s(1+j/n)^{3/2})
$$
as in [the adjacent-order argument](neighbors.md). Thus
$$
 A_{n+j}=\eta \exp(y_j L_{n+j})
        =(e/N)w^{1-y_j} B_{n+j}^{y_j}.                             \tag{1}
$$
The branches are those of the cited argument and the factors are
nonzero on $|q|\le1$ except for the indicated singularity at $1$,
for all large $n$. In particular both means vanish at $1$ by
continuity. The geometric mean takes the exact form
$$
 U_n^{\rm ge}(a)=\eta\exp\left(\sum a_j y_j L_{n+j}\right)
   =(e/N)w^{1-y}\exp\left(\sum a_j y_j\log B_{n+j}\right),
 \qquad y=\sum a_j y_j=1/n+O(n^{-2}).
$$

The proof of §§1–3 of [the power theorem](powers.md) applies to
this last function. Here are the changes. The scaled sum
$n\sum a_j y_j L_{n+j}$ has limit $\log R(iu)$ for fixed $u\ne0$,
with the same integrable majorant at zero and exponential decay
outside a compact interval. Hence for $\gamma=1+\beta/n$,
$\beta$ in a bounded complex set, the difference from $\eta^\gamma$
has the same scaled limit and derivative convergence in the inverse
transform as in §1 there. For the far range of §2 with real bounded
$\beta$ bounded away from 1 on the low side, take
$p=\gamma(1-y)$ and retain the exact $a_*=n(1-p)=1-\beta+O(1/n)$
in the exponent of $t$. Each $\log B_{n+j}$ has uniformly bounded
derivatives through order three on compact intervals, and its value
at zero is bounded. Thus the same regular factor argument and
kernel give the equivalent $a_* t^{-2+a_*/n}$ for the masses
multiplied by $n^4/e$. Indeed on the outer arcs the difference
from $\eta^\gamma$ in the scaled integrand has the same first
three derivative bounds by (1) and exponential decay with
derivatives of each $L_{n+j}$. In fixed degree the initial
agreement with $\eta$ persists because $\sum a_j=1$.

This proves the geometric assertion at $\gamma=1$, and existence
and location of $\tau_n(a)$ by §3 of the power proof, with the
fixed-order singular exponent now $\gamma(1-y)$. At this endpoint
one or two consecutive coefficients vanish, all at degrees satisfying
$m/N\to t_0$. The derivative with respect to $\beta$ in (1)
of the power proof still tends to $-1$.

For arithmetic means the positive signs hold for $t$ bounded by
the same local asymptotics in [the transition theorem](../../transition.md).
Indeed each fixed shift has the same strictly positive leading
term at any positive finite limit of $t$, or as $t\to0$ and
$m\to\infty$, and there is exact agreement in bounded degree.
At $t\to\infty$ the varying exponent $y_j$ matters. The arithmetic
positivity criterion, including the case of zeros inside $(0,1)$,
is proved in [the tail calculation](mixtail.md), §§1–2.

## 2. Differences of means

Let $h=a-b=(1-X)^k g$, $k\ge1$, $g(1)\ne0$. Write $D$ for the
alternating difference in order $D f_n=f_n-f_{n+1}$. We record
the asymptotics for
$$
 T_m=[q^m]\frac{U_n(a)-U_n(b)}{1-q},
$$
the difference of upper-tail probabilities. These also apply to
the geometric means with both raised to $\gamma=1+O(1/n)$ real.
For $0<t<\infty$ on compact subintervals we claim
$$
 \begin{aligned}
 \frac{n^{k+1}N}{e}\,T_m
      &= k!\,g(1)K_k(t)+o(1),\\
 \frac{n^{k+1}N^2}{e}\,[q^m](U_n(b)-U_n(a))
      &=-k!\,g(1)K'_k(t)+o(1).
 \end{aligned}                                                     \tag{2}
$$
Here $K_k$ are the profiles in [the product argument](convex.md).
For the geometric means factor out $U_n(b)$, using
$$
 U_n(a)-U_n(b)= U_n(b)\big(\exp G_n-1\big),\qquad
 G_n=\sum h_j \log A_{n+j}.
$$
With powers $\gamma$ replace $U_n(b)$ by its power and $G_n$
by $\gamma G_n$. By §§2 and 4 of the product argument,
$n^{k+1}G_n\to k!g(1)Q_k(iu)$ at fixed $u\ne0$, with majorants
$C(1+|\log|u||)$ near zero and exponential decay at infinity.
The factor $U_n(b)^\gamma/(1-q)$ tends to $e$ and is bounded
by $C|u|^{-C/n}$ near zero and $O(1)$ off that interval by §1.
This gives (2) by dominated convergence in both inverse integrals,
the second containing the extra factor $-w\to-iu$. The singularity
in the tail function permits boundary coefficient extraction as in
§2 of the adjacent-order argument.

For the arithmetic case write $V_j=y_j L_{n+j}$. Then
$$
 \frac{U_n(a)-U_n(b)}{\eta}=\sum h_j(e^{V_j}-1)
                              =G_n+\sum h_j(e^{V_j}-1-V_j).
                                                                  \tag{3}
$$
We justify that the remainder disappears in the scaled inverse
integrals. For the differences at fixed $j$, (2) of the product
proof gives $D^l V_j=O(n^{-l-1}Z(u))$ for every fixed $l\ge0$,
where $Z(u)=1+|\log|u||$ for $|u|\le1$ and
$Z(u)=C e^{-c|u|^{2/3}}$ elsewhere. The bounds up to fixed
derivative orders $d$ are the same with a factor $|u|^{-d}$
near zero, and possibly decreased $c$ in the outer range.
For $l=0$ near zero this follows directly from (1) and the
$H_0$ derivative estimates of the graph proof.

In a product, unit differences distribute among the factors, with
possible bounded shifts, by $D(f_j b_j)=b_j D f_j+f_{j+1}D b_j$.
Consequently applying $D^k$ to $e^{V_j}-1-V_j$ gives
$$
 O\left(n^{-k-2}Z(u)^2 \exp(C Z(u)/n)\right).
$$
Indeed expand the exponential. In the term of degree $d\ge2$
there are at most $d^k$ choices of factors to difference, and
the remaining factorial sum is absorbed by enlarging $C$.
Since $h=(1-X)^k g$, this bounds the remainder in (3), proving
(2) also for arithmetic means by (1) and the same majorants.

## 3. Stochastic order

If $T_m\ge0$ for all $m$ then $h(x)>0$ on $0<x<1$ is necessary.
In fact the fixed-radius test (1) in [the product proof](convex.md)
holds for the tail difference after multiplying its right side
by $\eta(q)/(1-q)$ for either family, with the same type of
exponential error inside the bracket. This follows by expanding
the exponentials in (1), since all shifted $L_{n+j}$ are
$F^{n+j}(1+O(e^{-c_r n}))$ on that circle. As the extra
factor is positive at the real point $r$ and continuous nearby,
the same sign and modulus tests exclude negative values and
interior zeros of $h$. In particular $g(1)>0$ is then necessary,
and (2) rules out $k\ge3$ since each corresponding $K_k$ takes
negative values.

For the converse, let $h>0$ on $(0,1)$ and $k=1,2$. For the
geometric means the quotient $U_n(a)/U_n(b)$ has nonnegative
coefficients, strict in positive degrees from
$n+\operatorname{ord}_0 h$ onward, and this persists for every
positive power by the product proof. Multiply the quotient minus
one by the tail function for $b$, whose constant coefficient is
one. This gives the claimed stochastic order also for every
common admissible power.

For arithmetic means we may absorb $X^{\operatorname{ord}_0 h}$
by increasing $n$ when taking the difference, so assume $h(0)>0$.
The signs at fixed positive limits of $t$ follow from (2).
For $m\ge n$, $m=o(N)$ and $m-n\to\infty$ the saddle estimate
(6) of the product proof holds for $T_m$ after multiplying the
right side by $\eta(r)/(1-r)>0$. Here is the required error check.
On the contributing arcs of that proof
$$
        |D^l V_j|\ll n^{-1}|1-F|^l |F|^{n+j},\qquad 0\le l\le k,
$$
by its estimates and $n|1-F|\to\infty$. The exponential remainder
in (3), using exactly the product rule just given, is
$O(n^{-2}|1-F|^k |F|^{2n})$, so is absorbed in the saddle
calculation. The extra factor $\eta/(1-q)$ is bounded throughout
and varies negligibly on the central scale, including near 1
where it tends to $e$. The discarded arc away from 1 when $r\to1$
still has exponentially small absolute errors before insertion
of $r^{-m}$. At bounded $j=m-n\ge0$ the leading term is
$h(0)2^{-n}(n/3)^j/(n j!)$ by the same expansion as for the
product. Earlier differences vanish exactly. Finally
[the far-tail estimate](mixtail.md), §3, proves strict positivity
when $t\to\infty$. Subsequence exhaustion proves the result.

## 4. Drift of the geometric threshold

For any fixed unequal $a,b$ as above, whether ordered or otherwise,
$$
 n^{k+1}\left(\tau_n(a)-\tau_n(b)\right)
              \longrightarrow -k!\,g(1)t_0^2 K'_k(t_0).             \tag{4}
$$
Indeed use any vanishing degree for either law at its own
maximal exponent. For those degrees $t\to t_0$, and the difference
of masses at a common exponent between the two thresholds, after
multiplication by $t^2 n^4/e$, is
$(-k!\,g(1)t_0^2 K'_k(t_0)+o(1))/n^k$ by (2).
The derivative of either scaled mass in $\gamma$ is
$-n(1+o(1))$ by §1. At a tie for $a$, nonnegativity of $b$ at
its own threshold bounds $\tau_n(a)-\tau_n(b)$ from below by
this scaled difference divided by $n(1+o(1))$. At a tie for $b$
the inequality reverses. This proves (4).

For $k=1,2$ the constants $-t_0^2 K_k'(t_0)$ are strictly positive.
Indeed $-t^2 K_1'=B+\tfrac32 t B'$ in [the profile notation](profile.md),
so they equal respectively
$$
              \beta_0,\qquad \beta_0+\tfrac98 t_0^2 B''(t_0)
$$
by (3) of the product proof and $B'(t_0)=0$. This proves the strict
ordering of thresholds under the stated dominance.
