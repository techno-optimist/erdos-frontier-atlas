# Corrected derivative inequalities on the circle

Use the notation of the [main argument](README.md). Let
$q=e^{-i\theta}$, $D=i\,d/d\theta$, $M=\eta_2-(10/9)\eta_1$,
$N=\lambda\eta_1-\eta_2$ and $\lambda=380459234/86506785$.
With the trigonometric polynomials specified there, this note
checks
$$
 \begin{gathered}
 P-\Re D^2F>0,\qquad T_M+\Re D^3 M>0,\qquad
 T_N+\Re D^3 N>0,\\
 \Re(q Z_2)>0,\qquad 0<\theta\le\pi .
 \end{gathered}
 \tag{1}
$$
We use the two [boundary counts](boundary.md) to identify local
roots. The tests concern only the circle. The same replay
checks the [logarithm of the shifted ratio](powers.md).

## 1. Estimates near 1

Put $q=e^{-ih^3}$, $0<h\le H=13/32$. The code
[small.cpp](small.cpp) places the first two zeros in coordinates
$$
 u=-ih^3 e^{1+ih^3/2}z=e^{h^2s}
$$
with
$$
\begin{array}{c|cc}
 &\Re s&\Im s\\\hline
 s_1&(0.9,0.95)&(1.5,1.65)\\
 s_2&(1.60,1.63)&(2.77,2.82).
\end{array}
$$
The two disjoint modulus ranges are inside $|u|<e^{15h^2/8}$,
so the roots are the desired ones. We have
$$
 q Z_2=\frac{\exp(-1+h^2s_2-3ih^3/2)}{i h^3}.
$$
Its argument $-\pi/2+h^2(\Im s_2-3h/2)$ lies in $(-\pi/2,0)$.

Write $d=s_1-s_2$, $f=h^2d$, $B_j=(j-1/2)ih^3-h^2s_j$ and use
primes for $h$ derivatives. Since $D=i(3h^2)^{-1}\partial_h$,
$F=e^f$, $\eta_j=jih^3e^{1+B_j}$ for $j=1,2$, we get
$$
\begin{aligned}
 -h^4D^2 F&=\frac{e^f}{9}
        \big(-2d+2h d'+h^2d''+(f')^2\big),\\
 h^4D^3\eta_j&=\frac{j e^{1+B_j}}{27}
 \left(10s_j-10h s_j'-9h^2s_j''-h^3s_j'''
 +3(B_j')^2+h(3B_j'B_j''+(B_j')^3)\right).
\end{aligned}
\tag{2}
$$
The code checks
$$
 -h^4\Re D^2F>9/128,\quad h^4\Re D^3 M>3/4,\quad
 h^4(\Re D^3 N+88)>0.
$$
Directly from the prescribed polynomials $|P|\le2.47$.
For $T_M=\sum_j t_j\cos(j\theta)$, set
$S_k=\sum_j j^k t_j$, $S_6^+=\sum_j j^6\max(t_j,0)$.
Cosine is bounded below by its degree-six Taylor polynomial
and above by its degree-four one, by integrating the elementary
bound $\cos x\le1$ repeatedly. Hence
$$
 T_M\ge -7.89-S_2\theta^2/2+S_4\theta^4/24-S_6^+\theta^6/720>-26.
$$
The last polynomial is decreasing for $0<\theta\le H^3$ since
$S_2/2>S_4 H^6/12>0$. The script **exterior.py** checks the
moments and endpoint bound exactly.

For $T_N=\sum_j a_j\cos(j\theta)$, the same script verifies
$T_N>88$ throughout $[0,H^3]$ by 1,024 equal intervals. At
each midpoint it sums the degree-37 Taylor polynomial at zero
including the zero odd terms. Subtract the uniform Taylor and
Lipschitz allowances
$$
 \sum_j |a_j|\frac{(jH^3)^{38}}{38!}
     +\frac{H^3}{2048}\sum_j j|a_j|.
$$
This is a rational lower bound throughout that interval.
Since $2.47 H^4<0.07$ and $26 H^4<3/4$, (1) follows on the
entire small arc.

### Locating roots and derivatives

Use the integral and coefficient procedure in the
[first-zero derivative proof](../derivative.md), with $s$ allowed
in either rectangle above. In detail, let
$$
 \mathcal I(h,s)=\int_\Gamma e^{A}\,dx,\quad
 A=\frac{i x^2}{2h}+\frac{x}{h^2}
       +\frac{iW}{h^3}(e^{ihx}-1),\qquad W=e^{h^2s}.
$$
The path runs from the negative real ray to zero then outward
along $1+i$. The regularized integrand of (2) in that proof
is used through $h=0$. For $h>0$, $\mathcal I=0$ is equivalent
to the zero equation in the displayed coordinates. All derivatives
through total order three are justified by the bounds below.

Divide $[0,H]$ into 2,048 equal closed intervals and bisect the
last 1,024. Denote a final center and half-width by $h_0,l$.
At each center the two polynomial
guesses in the code supply candidate complex values $s_0$.
Their actual computed values are used. For each candidate, with
$\rho=l/2$, check that the square of coordinate half-width $\rho$
lies in the required rectangle. On the product of that square
and the $h$ interval, enclose
$J_{ab}=(\partial_h^a\partial_s^b\mathcal I)/(a!b!)$,
$a+b\le3$, and separately enclose $\mathcal I(h_0,s_0)$.
With $L$ a midpoint of the enclosure of $J_{01}$, check
$$
 |\mathcal I(h_0,s_0)|+l\sup|J_{10}|+
 \rho\sup|J_{01}-L|<\rho |L|.
$$
This gives one simple zero inside $|s-s_0|<\rho$ by Rouché
against $L(s-s_0)$ for each real $h$ in the interval. Apply
the implicit derivative formulas of Section 2 there to the
enclosures, then evaluate (2) by interval arithmetic.

### Extending the integration bounds to the second rectangle

In the notation $p=\Re W$, $b=\Im W$, $v=ht$ we have
$$
 |W|\le1.31,\quad p\ge0.89,\quad |p-1|\le 2h^2,\quad
 0\le b\le4h^2,\quad b\le0.61 .
$$
Use $|W|\le e^{1.63h^2}\le1+2h^2$ by convexity on
$[0,H^2]$ in $h^2$, $p\ge\cos(2.82h^2)$ and
$b\le1.31\cdot2.82h^2$. For $h\le1/4$ we also have
$|W|+b\le e^{1.63/16}(1+2.82/16)<1.33$.

We claim $\Re A\le-3.5t$ for $t\ge12$ on both rays. At $x=-t$
the real part is
$$
 -t/h^2+\big(p\sin v+b(1-\cos v)\big)/h^3 .
$$
For $v\ge2$ the numerator in parentheses is at most $|W|+b$.
If $h\le1/4$ this gives $\Re A/t\le-0.335/h^2$. Otherwise
$\Re A/t\le-1/h^2+1.96/(12h^3)$, whose maximum on $[1/4,H]$
is at an endpoint and is below $-3.5$. For $v\le2$,
$\sin v\le v-2v^3/15$ and $1-\cos v\le v^2/2$ give
$2t-0.89(2/15)t^3+2ht^2$ as upper bound, which suffices.

At $x=(1+i)t$ the real part is
$$
 -t^2/h+t/h^2+\big(-p e^{-v}\sin v+
                    b(1-e^{-v}\cos v)\big)/h^3 .
$$
For $v\ge2$ an upper bound is
$(-1+1/2+(1.31e^{-2}+0.61)/4)t^2/h<-0.30t^2/h$.
For $v\le2$, $e^{-v}\sin v\ge v-v^2+v^3/5$ and
$1-e^{-v}\cos v\le\sqrt2 v$ give the upper bound
$2t+2ht^2-0.178t^3+4\sqrt2 t$, again sufficient.
At $h=0$ use continuity.

Take the nonnegative polynomials $C_{ab}$ of Section 3 of
[the derivative proof](../derivative.md), bounding each integrand
coefficient by $e^{\Re A} C_{ab}(|x|)$. They have degree at most
12 as before. Since $|x|\le\sqrt2 t$, each pair of tails costs
at most
$$
 \frac{(1+\sqrt2)e^{-42}}{3.5-1} C_{ab}(18)<10^{-18} C_{ab}(18),
$$
using $(t/12)^{12}\le e^{t-12}$. This is the enlarged tail
allowance in the code.

The node bounds and the four-point Gauss quadrature on 96 equal
panels per ray on $0\le t\le12$ are exactly as in Section 3 there,
including the Cauchy error on disks of radius $1/2$ in $x$.
The Cauchy bound on the truncation of $\varphi_1(h^2s)$ after
power 32 still applies on disks of radii $1/8$ about both parameters,
since $(H+1/8)^2(\sqrt{1.63^2+2.82^2}+1/8)<1$. The exponential
enclosures in (2) start at a midpoint of the exponent box and add
$|e^{z_0}|\delta e^\delta$ for the distance bound $\delta$ from
the midpoint $z_0$. This calculation uses the same binary64 and
outward expansion assumptions as [arc.md](../arc.md).

All 6,144 root tests and the simultaneous derivative inequalities passed.

## 2. Exterior estimates in exact rational arithmetic

The script [exterior.py](exterior.py) covers $q=(t-i)/(t+i)$
for $0\le t\le32$. As in [inverse.md, Section 3](../inverse.md),
on $[a,b]$ let $q_0$ correspond to the midpoint and put
$q=q_0e^{idv}$ where $d$ is $(b-a)/(1+a^2)$ rounded up to the
grid of spacing $1/S$, $S=2^{192}$. This covers the desired arc
with $|v|\le1$ real. For polynomials and constants the norm
$\|\cdot\|$ sums absolute real and imaginary parts of coefficients.
A proposal stage uses floating point. Every acceptance test uses
rational arithmetic.

### Local models

Use two instances of that section's root model, with proposals
$U,X$ and $V,Y$ and corresponding corrections $x,y$,
$$
 Z_1=Ue^{X(v)+x(v)},\qquad Z_2=Ve^{Y(v)+y(v)} .
$$
Here $X,Y$ have degree at most 10 and zero constant term. Their
coefficients and both centers have components on the grid of
spacing $1/S$. Apply the moment bounds and Rouché tests there,
respectively with $R=R_1(a)$ and $R=R_2(a)$ from the first and
second counts. In both applications $R\le8$. Specifically the
function **moments** retains summands through $k=64$ and powers
through $v^{30}$. For derivatives of orders $i$ in $v$ and $j$ in
the correction, $i\le3$, $i+j\le4$, it uses the identical floor
error, Cauchy bound at $|v|=8$ on each retained summand, and real
series tail. The function **branch** checks the correction disk,
with the same bound $2^{60}$ on the higher derivatives, and forms
implicit derivative bounds by the formulas there. Denote the
resulting bounds on $|x^{(j)}|$ by $r_j$, $0\le j\le3$, and
those on $|y^{(j)}|$ by $u_j$, $0\le j\le3$.

The radius checks give $|Z_i|<R_i(a)\le R_i(t)$.
The additional check $|V|(1-\|Y\|-u_0)>R_1(b)$ ensures that
$|Z_2|>R_1(t)$, so both roots are identified correctly by the
counts. This identification applies to the desired $t$ interval,
which is all we need even if $|v|\le1$ covers more of the circle.
Finally put $\tau=d+\|Y\|+u_0$. The code checks
$$
 \tau<1,\qquad \Re(q_0 V)>\|V\|\tau/(1-\tau).
$$
This gives $\Re(q Z_2)>0$ since $|e^z-1|\le |z|/(1-|z|)$
for $|z|<1$.

### Derivatives as polynomials with controlled errors

We give the full test in **projected** and **corrected**. It
retains cancellation between the derivatives and the trigonometric
polynomial. Use primes for $v$ derivatives. The quantities before
applying the trigonometric correction all take the form
$$
 H=K\exp(B+b).
$$
Here the model $B$ is a polynomial vanishing at zero, and $b$ is
an unknown function with derivative bounds $\rho_i\ge|b^{(i)}|$
including $i=0$. There are three cases.

| $H$ | $K$ | $B$ | $b$ | $\rho_i$ | derivative order $k$ |
|---|---|---|---|---|---|
| $F$ | $U/V$ | $X-Y$ | $x-y$ | $r_i+u_i$ | 2 |
| $\eta_1$ | $1/U$ | $-X$ | $-x$ | $r_i$ | 3 |
| $\eta_2$ | $2/(q_0 V)$ | $-Y-idv$ | $-y$ | $u_i$ | 3 |

In each case check $\nu=\|B\|+\rho_0<1$. Write
$p_i=\|B^{(i)}\|$ or use any upper bound such as
$p_1=\|Y'\|+d$ in the last case. Define
$$
 \begin{aligned}
 W_2(B)&=B''+(B')^2,\qquad
 W_3(B)=B^{(3)}+3B'B''+(B')^3,\\
 E_2&=\rho_2+\rho_1(2p_1+\rho_1),\\
 E_3&=\rho_3+3\rho_1 p_2+3(p_1+\rho_1)\rho_2
            +(p_1+\rho_1)^3-p_1^3 .
 \end{aligned}
$$
Thus $H^{(k)}=H W_k(B+b)$, and replacing $B+b$ by $B$ in $W_k$
costs at most $E_k$. The code computes $W_k(B)$ exactly, storing
coefficients at scale $S^k$. The third derivative helper takes
$-B$ as input and therefore uses a minus sign on its linear
and cubic terms.

The real polynomial used for $F$ is the real part of
$$
             K (1+B+B^2/2) W_k(B)/d^k,
$$
and for each $\eta_j$ the negative imaginary part of this expression
is used. These approximate $-\Re D^2 F$ and $\Re D^3\eta_j$,
respectively, since $D=(id)^{-1}\partial_v$. The error is at most
$$
       \frac{\|K\|}{d^k(1-\nu)}
             \left(E_k+(\rho_0+\nu^3/6)\|W_k(B)\|\right).
$$
Indeed $|e^{B+b}|\le1/(1-\nu)$ and
$|e^{B+b}-e^B|\le\rho_0/(1-\nu)$ by integration on a segment.
The remaining exponential Taylor tail is bounded by
$\nu^3/(6(1-\nu))$. For $M$ and $N$ combine the two reciprocal
polynomials linearly and add their errors weighted by absolute
coefficients.

### Adding the corrections

For any of the trigonometric corrections $C=\sum_j c_j\cos(j\theta)$
used in (1) or in [the power theorem](powers.md), add the polynomial
$$
 \sum_j c_j\Re\left(q_0^j\sum_{\ell=0}^{7}
                        \frac{(ijdv)^\ell}{\ell!}\right).
$$
The extra error is at most $\sum_j |c_j|(jd)^8/8!$ by Taylor's
formula on the real line. To see the integer calculation, write
$q_0=q_*/q_d$ with Gaussian integer $q_*$ and positive integer
$q_d$. At step $j$ the sum over indices up to $j$ in each power of
$v$ has common denominator $q_d^j$ before the table divisor and
$d^\ell/\ell!$ are applied. Multiply the previous numerator by
$q_d$ and add the integer coefficient times
$j^\ell \Re(i^\ell q_*^j)$.

For each of the four corrected inequalities, accept if the constant
term of the combined polynomial exceeds the sum of absolute values
of the other coefficients plus all errors. The tests pass on 356
closed intervals covering the exterior arc. Bisection always includes
both children, and the code checks the endpoints and every join
exactly. See the [replay instructions](README.md).
