# Airy profile bounds for the graph coefficient signs

This appendix supplies (K2) in [the coefficient argument](graph_sign.md). The only inputs from there are the pointwise formula, smooth convergence and moments in Sections 2–3, each established before using (K2). For $s=iu$, $u\ge0$, write
$$
 M(s)=\sqrt{2\pi}\,s\sum_{j\ge1}e^{-d_j s^{2/3}},\qquad
 r(u)=\sum_{j\ge2} e^{-(d_j-d_1)s^{2/3}},\qquad
 d_j=2^{-1/3}a_j,\quad \operatorname{Ai}(-a_j)=0,
$$
where $a_j$ increase from the first positive root and $M(0)=1$ by continuity. Put
$$
 L(u)=1+\Re\big[s^2(s\log M(s))'''\big]_{s=iu},\quad
 a_*=(5/2)^{3/2},\quad b_*=(9/2)^{3/2},\qquad L_-=\max(0,-L).
$$
We show
$$
\begin{gathered}
 M(iu)\ne0,\qquad L(u)>0\quad(u\notin[a_*,b_*]),\qquad
 L(u)>5/8\quad(0\le u\le2),\\
 \int_0^{a_*} L(u)\,du>9/4,\qquad
 \int_{a_*}^{b_*} L_-(u)\,du<23/16,\qquad
 \int_{a_*}^{b_*} L_-(u)u^{-2}\,du<3/64 .
\end{gathered}
\tag{K2}
$$
Here $M(iu)\ne0$ holds on the entire nonnegative axis.

## 1. Neighborhood of zero

For $0\le u\le1$ set $V(s)=e^{\mu s}M(s)$, $\mu=\sqrt{\pi/8}$. Take limits in the derivatives of the centered characteristic functions of $Y_n$. The limiting variance is $5/12-\pi/8<0.024$. Since $Y_n$ is nonnegative,
$$
 \limsup_n\mathbb E|Y_n-\mu_n|^3
 \le\limsup_n\mathbb E[(Y_n-\mu_n)^2(Y_n+\mu_n)]
 =\limsup_n\mathbb E Y_n^3-\mu\cdot5/12<0.055.
$$
Thus $|V'''|\le0.055$, $|V''|\le0.024$, $|V'|\le0.024u$, $|V-1|\le0.012u^2$. In particular $V\ne0$ and $|\log V|<0.013$. Since the centering term in $s\log V$ is quadratic,
$$
 |(s\log M)'''|=|3(\log V)''+s(\log V)'''|
 \le 3(d+d^2)+0.055/0.988+3d^2+2d^3 <35/256,\qquad d=0.024/0.988.
$$

In particular $L>55/64$ throughout this range.

## 2. Formula on the rest of the ray

For $x=u^{2/3}\ge1$, let $\zeta=(1+i\sqrt3)/2$, $y=s^{2/3}=\zeta x$, $g_j=d_j-d_1$ and
$$
 m_k=\sum_{j\ge2}(g_j y)^k e^{-g_j y}\quad (0\le k\le3),\quad
 r=m_0,\quad a=\frac{m_1}{1+r},\quad b=\frac{m_2}{1+r},\quad c=\frac{m_3}{1+r}.
$$
The sums and their fixed-order derivatives converge locally uniformly by the zero growth bound below. Put $h_1=-a,\ h_2=b-a^2,\ h_3=-c+3ab-2a^3$. These are $y^j(d/dy)^j\log(1+r)$ for $j=1,2,3$. The identity $s^2(sL)'''=((s\partial_s)^3-s\partial_s)L$ yields
$$
 T=s^2(s\log M)'''=-1+\frac{10d_1y-10h_1+24h_2+8h_3}{27}.
$$
Thus $L=1+\Re T$. On this interval we verify $|r|<0.8$, proving nonvanishing of $M$.

## 3. Airy zeros with explicit errors

Take $v=2a^{3/2}/3,\ f(v)=a^{1/4}\operatorname{Ai}(-a)$. Its equation is
$$
 f''+(1+\gamma/v^2)f=0,\qquad \gamma=5/36.
$$
Choose $(f,f')=R(\sin\psi,\cos\psi)$ with $R>0$ and $\psi=v+\pi/4+o(1)$ by [DLMF 9.7.9–10](https://dlmf.nist.gov/9.7#E9). Direct differentiation gives
$$
 \psi'=1+\gamma\sin^2\psi/v^2,\qquad
 v+\pi/4-\gamma/v\le\psi(v)\le v+\pi/4.
$$
At $v=1$ this angle lies in $(0,\pi)$. There are no earlier zeros. Indeed on $0\le a\le A=(3/2)^{2/3}$ the function $F(a)=\operatorname{Ai}(-a)$ has positive initial value and derivative by [DLMF 9.2.3–4](https://dlmf.nist.gov/9.2#E3). In $F''+A F=(A-a)F$ the right hand side is nonnegative up to any first zero. The homogeneous initial solution and sine convolution then keep $F$ positive since $\sqrt A\,A=3/2<\pi/2$.

It follows that at $v_j=2a_j^{3/2}/3$ we have $\psi(v_j)=j\pi$. With $\tau_j=(j-1/4)\pi$ this gives $\tau_j\le v_j\le\tau_j+\gamma/\tau_j$. More precisely,
$$
 \left|v_j-\tau_j-\frac{\gamma}{2\tau_j}\right|\le0.09\tau_j^{-3}.
$$
To see this, integrate the equation for $\psi'$ from $v_j$ to infinity. The difference $v_j-\tau_j$ equals $\gamma/(2v_j)-(\gamma/2)J$, with
$$
 J=\int_{v_j}^\infty\frac{\cos(2\psi(v))}{v^2}\,dv .
$$
Insert $\cos2\psi=(\sin2\psi)'/2-(\psi'-1)\cos2\psi$ and integrate by parts. The boundary vanishes and the error is at most $\gamma/(3v_j^3)$. In the remaining integral of $\sin2\psi/v^3$ insert $\sin2\psi=-(\cos2\psi)'/2-(\psi'-1)\sin2\psi$ and integrate by parts again. This gives
$$
 |J|\le(1+\gamma/3+\gamma/(4v_j))v_j^{-3}.
$$
Replacing $v_j$ by $\tau_j$ in $\gamma/(2v_j)$ costs at most $\gamma^2/(2\tau_j^3)$, proving the bound. The verifier uses radius $0.10\tau_j^{-3}$ and $d_j=(9v_j^2/8)^{1/3}$.

For $1\le j\le6$ the script [airy_starts.py](airy_starts.py) refines the brackets with rational arithmetic. It bounds $\pi$ by alternating sums in Machin's identity and computes $\Gamma(p/3)=3\int_0^\infty t^{p-1}e^{-t^3}dt$ for $p=1,2$ by integrating the Taylor polynomials of degrees 251 and 252 in $t^3$ up to $t=4$. The signs of the Lagrange remainders give the two bounds, even before the terms decrease. The omitted tail is at most $e^{-64}<10^{-26}$ by $e>8/3$. This also certifies $\Gamma(1/3)<2.7$.

By the same initial values,
$$
 \frac{F(a)}{F(0)}=A_0(a)+\beta a A_1(a),\qquad
 \beta=\frac{3^{1/3}\Gamma(2/3)}{\Gamma(1/3)},\quad
 A_b(a)=\sum_{m\ge0}\frac{(-a^3)^m}{\prod_{\ell=1}^m 3\ell(3\ell+2b-1)}.
$$
The alternating partial sums through 88 and 89 bracket each $A_b$ because subsequent terms decrease for $a<10$. The script checks opposite signs at the two endpoints of each listed decimal center plus or minus $10^{-10}$. Both endpoints have $|v-\tau_j|<0.1$, identifying the index by the disjoint angle bounds above. The C++ verifier uses these centers with wider radii $10^{-9}$. In particular $1.84<d_1<1.87$ and $g_j>1.30$ for $j\ge2$. For $j\ge257$ the lower bound $\tau_j\ge3.13j$ gives $g_j\ge2j^{2/3}$.

## 4. Tail estimates

For $x\ge1,\ j\ge257$ and $0\le k\le3$, the absolute summand of $m_k$ is at most $(2j^{2/3})^3e^{-j^{2/3}}$. Summing the decreasing bound by integration starting at 256, and using $256^{2/3}>40$, gives at most
$$
 12\int_{40}^\infty w^4 e^{-w}\,dw<2\cdot10^{-10}.
$$
Among the other 255 terms the code skips those with $xg_j>128$. Each costs at most $128^3 e^{-64}$. The total omitted error in each real and imaginary component is below $10^{-8}$.

On $x\ge32$ the sum of absolute summands of $m_3$ is bounded by $0.04 e^{-(x-32)/2}$. At $x=32$ the first 255 terms cost at most $255\cdot41^3 e^{-41/2}$, using $xg_j\ge41.6$, and the preceding tail estimate applies. The logarithmic derivative of each absolute summand is $3/x-g_j/2<-1/2$. This proves the bound, which applies to the lower moments too. In particular $|r|\le0.04\cdot40^{-3} e^{-(x-32)/2}<10^{-6}e^{-(x-32)/2}$. These bounds imply $|h_1|,|h_2|,|h_3|<0.05$. Therefore $L\ge(5d_1 x-42\cdot0.05)/27>0$ in this range.

## 5. Finite interval and replay

[sign.cpp](sign.cpp) uses IEEE 754 binary64 with round to nearest and separate products and sums. The arithmetic on real intervals expands each computed endpoint by a relative $2^{-49}$ and an absolute $10^{-100}$. The relative expansion exceeds four ulps after rounding at ordinary magnitudes, and the absolute term covers tiny values and underflow. Complex intervals are rectangles. The quick modulus bound uses $\max(A,B)+(27/64)\min(A,B)$ for the two component bounds $A,B$, valid by convexity and $27/64>\sqrt2-1$. The tighter bound on $|r|$ uses an upper square root checked by squaring. All square and cube root intervals are checked by raising both endpoints to the corresponding power. The code checks rounding mode and rejects invalid, divide-by-zero and overflow flags.

For each $p=0,\dots,4$, split $[2^p,2^{p+1}]$ into $32768/2^p$ equal dyadic intervals. For each active $j$ take a floating midpoint $m$ of the interval for $x g_j$ and enclose its distance from every point by $\delta<1/2$. Compute $e^{-\zeta m}$ by dividing the argument by 4096, using the Taylor polynomial through degree 24 with component error $10^{-23}$ at modulus at most 1, and squaring twelve times. Add the component error $2\delta|e^{-\zeta m}|$ to enclose $e^{-\zeta xg_j}$ since $e^\delta-1\le2\delta$. The code computes all four moments with the omitted-term bounds from Section 4. It checks $|r|<0.8$ on each interval. The endpoints $5/2$ and $9/2$ are mesh points. The lower bound up to
$u=2$ includes every cell for which the interval lower endpoint of
$x^3$ is at most 4. The integral sums use $du=(3/2)\sqrt{x}\,dx$,
and $u^{-2}=x^{-3}$ for the weighted sum. The positive integral
starts with $55/64$ from $[0,1]$. The resulting bounds are respectively
$>2.41$, $<1.305$ and $<0.036$. Run

~~~sh
python3 -IB airy_starts.py
c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off sign.cpp -o sign
./sign
~~~


## 6. An additional norm for the transition law

The same calculation gives
$$
 I_3=\frac1\pi\int_0^\infty |(s\log M(s))'''|_{s=iu}\,du<0.57.
$$
Use $35/256$ for the contribution before dividing by $\pi$ up to
$u=1$ as in Section 1. On the rest of the axis, the quantity to
integrate in the variable $x$ is $3 x^{-5/2}|T|/2$ by Section 2.
The same interval calculation gives upper sums out to $x=32$.
For the remaining tail, Section 4 gives $|T|\le 2+(10d_1/27)x$,
hence an allowance of
$$
 \frac{3}{2\sqrt{32}}\left(\frac4{96}+\frac{20d_1}{27}\right).
$$
With both ends included, the certified upper bound after normalization
is below $0.562$. The test uses the weaker threshold above.
