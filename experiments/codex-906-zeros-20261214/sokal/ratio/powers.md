# An exact threshold for powers of the shifted ratio law

Let $F=z_1/z_2$ be the [ratio of the two zeros](README.md), and
let $G=F/q$, the generating function of the ratio law shifted
down by one. Use $L=\log(2G)$ with $L(0)=0$. The zero results
give $G(0)=1/2$ and $G(1)=1$. The function $G$ is holomorphic
in the open disk, continuous on the closure and nonzero there.
Thus $L$ is holomorphic inside and extends continuously to the
circle, by using a local logarithm near each boundary point.
Its Taylor coefficients are real by symmetry.

**Proposed theorem.** In every positive degree except 6 the
coefficient of $L$ is strictly positive. The exception is
$[q^6]L=-407/116640$. For $t>0$, choose $G^t=2^{-t}e^{tL}$.
Then $G^t$ is coefficientwise nonnegative exactly when $t\ge t_0$,
where $0.18886996<t_0<0.18886997$ is the unique positive root of
$$
 -\frac{407}{116640}+\frac{75317}{4199040}t+
 \frac{85}{31104}t^2+\frac{257}{419904}t^3+
 \frac1{23328}t^4+\frac1{524880}t^5=0 .
$$
Only degree 6 can have a nonpositive coefficient.

In particular the shifted ratio law is the sum of $m$ independent
identically distributed nonnegative integer variables exactly for
$m=1,2,3,4,5$. Any such summand has generating function $G^{1/m}$
by the positive value at zero. Conversely if that function has
nonnegative coefficients then they sum to one by continuity and
monotone convergence.

## 1. One exceptional logarithmic coefficient

This proof uses the same validated roots as the
[derivative estimates](estimates.md), with a further test in the
same replay. At $q=e^{-i\theta}$ put $D=i\,d/d\theta$.
Let $C=\sum_{j=1}^{20}c_j\cos(j\theta)$ with $1000c_j$ given
in order by the tuple LOG of [exterior.py](exterior.py).
We claim
$$
             C-\Re D^2L>0\qquad(0<\theta\le\pi).
             \tag{1}
$$
This suffices for the signs above degree 20. Indeed
$U=\Re L-\sum_j c_j\cos(j\theta)/j^2$ is continuous on $[0,\pi]$,
with $U'(\pi)=0$ and $U''>0$ on $(0,\pi]$. Therefore $-U'$ is
integrable, positive and strictly decreasing on $(0,\pi)$.
Pairing half-waves and integrating by parts as in the ratio
proof gives, for $n>20$,
$$
 0<\int_0^\pi -U'(\theta)\sin(n\theta)\,d\theta
      =\frac{\pi n}{2}[q^n]L .
$$

### Small arc

For $\theta=h^3$, $0<h\le H=13/32$, let $d=s_1-s_2$ as in
the derivative estimates. Since $F=e^{h^2d}$, locally
$L=h^2d+ih^3+\text{constant}$ and
$$
       -h^4D^2L=(-2d+2h d'+h^2d'')/9 .
$$
Here primes are $h$ derivatives. On every cell
[small.cpp](small.cpp) checks that the real part exceeds $3/32$.
By summing all coefficients and the positive second moments,
$$
 C(\theta)\ge -(2437+310067\theta^2/2)/1000.
$$
The script checks $H^4(2437+310067 H^6/2)/1000<3/32$,
which proves (1) on this arc.

### Exterior arc

Use the same two validated root models, $Z_1=Ue^{X+x}$ and
$Z_2=Ve^{Y+y}$, for $q=q_0e^{idv}$ with real $|v|\le1$.
Here $d$ is the angular scale, and primes now mean $v$ derivatives.
As the second derivative of $\log q$ vanishes,
$$
 -\Re D^2L=\Re(X''-Y'')/d^2+\text{error},\qquad
 |\text{error}|\le (r_2+u_2)/d^2
$$
with $r_2,u_2$ the bounds on $|x''|,|y''|$. Add to this
real polynomial the degree-seven Taylor polynomial
$$
 \sum_{j=1}^{20} c_j\Re\left(q_0^j\sum_{k=0}^7
                         \frac{(i j d v)^k}{k!}\right).
$$
The error for $C$ is at most $\sum_j |c_j|(jd)^8/8!$ by
Taylor's formula on the real line. The function **corrected**
checks by exact rational arithmetic that the constant coefficient
of the combined polynomial exceeds the sum of all other absolute
coefficients and both errors. This proves (1) on the rest of
the arc.

## 2. Finite calculation and real powers

The function **powers** in [exterior.py](exterior.py) computes
$[q^n]L$ for $1\le n\le104$ by $G'=G L'$ using the exact ratio
coefficients. Only degree 6 is nonpositive. Write $L=R+S$
where $R$ contains the terms in degrees 1 through 10 and $S$
is the remaining tail. The coefficients of $R$ in order are
$$
 \left(\frac13,\frac1{12},\frac{11}{162},\frac{35}{2592},
 \frac{47}{1080},-\frac{407}{116640},\frac{11677}{408240},
 \frac{4247}{3732480},\frac{1512487}{113374080},\frac{97913}{30233088}\right).
$$
Direct multiplication gives
$$
 [q^n]R^2>0\quad(2\le n\le20),\qquad
 [q^n]R^3>0\quad(3\le n\le30).
$$
Every integer $j\ge2$ is a sum of twos and threes, so every
$R^j$ for $j\ge2$ has nonnegative coefficients. For $t>0$,
$e^{tR}$ thus has strictly positive coefficients in all degrees
except possibly 6, since $[q^j]R^j=3^{-j}$.
Its degree-six coefficient is $t$ times the displayed quintic
by the same multiplication. The quintic increases strictly
on $t>0$ and its signs at the two rational endpoints are opposite.
Finally $e^{tS}$ has nonnegative coefficients, constant one
and no terms in degrees 1 through 10. Multiplying by this series
and $2^{-t}$ proves the theorem.

The [single replay](README.md) verifies the finite claims and
both parts of (1).
