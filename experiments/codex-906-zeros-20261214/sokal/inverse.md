# The stronger reciprocal sign for the first zero

Use $Z(q)=-z_1(q)$ for the negative of the leading zero of
$$
 E_q(z)=\sum_{k\ge0} q^{b_k}z^k/k!,\qquad b_k=k(k-1)/2,
 \qquad \eta(q)=1/Z(q),\qquad D=q\partial_q.
$$

**Claim.** Every coefficient of $1-\eta$ of positive degree is strictly positive.

This is the $k=1$ case of the stronger coefficient conjecture in [the numbering of *On series expansions of zeros of the deformed exponential function*, p. 3, Conjecture 3](https://arxiv.org/pdf/2412.02462#page=3). That source reports prior numerical checks through degree 65,535 at $k=1$. Its Conjecture 2 for this first zero follows too, since $Z=1/(1-(1-\eta))$. In fact all positive-degree coefficients of $\log Z$ and $Z^a$ for real $a>0$ are strictly positive by the elementary series for $-\log(1-x)$ and exponentiation. This note makes no assertion about the signs for higher zeros.

We use the preceding least-zero theorem and the two arc certificates, including the separate small-arc third-derivative estimate. Thus $Z(0)=1$, $Z$ is holomorphic and nonzero on $|q|<1$ and the least zero is simple and unique also on $|q|=1$ except at 1. Away from 1 the boundary branch is smooth, by termwise differentiation of the entire series on compact $z$-sets and the implicit function theorem along the circle. The boundary operator $D$ is interpreted by $D=i\,d/d\theta$ on $q=e^{-i\theta}$. The Airy estimate gives $\eta(q)\sim e(1-q)$ at 1 throughout the closed disk, so $\eta$ extends continuously there. Its Taylor coefficients are real by conjugation and uniqueness of the least zero.

## 1. A Fourier test requiring only a one-sided third derivative bound

Choose $m=256$. Define the Fejér kernel and a correction of mean zero by
$$
 G_m(\theta)=\frac{\sin^2(m\theta/2)}{m\sin^2(\theta/2)},\qquad
 P(\theta)=1-G_m(\theta)-\frac72\cos\theta
          =\sum_{j=1}^{m-1}p_j\cos(j\theta).
$$
We prove the strict inequality
$$
 \Re D^3\eta(e^{-i\theta})+P(\theta)>0
 \qquad (0<\theta\le\pi).
 \tag{1}
$$

To see why it suffices, put
$$
 V(\theta)=\Im\eta(e^{-i\theta})
              -\sum_{j=1}^{m-1}\frac{p_j}{j^3}\sin(j\theta).
$$
Then $V'''$ is exactly the left side of (1). Also $V(0)=V(\pi)=V''(\pi)=0$, the last equality by conjugation symmetry at $-1$. So $-V''$ is positive and strictly decreasing on $(0,\pi)$. It is integrable. Indeed concavity and the finite limit of $V(\theta)/\theta$ at 0 give a finite right derivative there, and $V'$ is monotone. In particular we need no differentiation of an asymptotic remainder at the singular endpoint.

For every integer $n\ge1$ the integral of $-V''(\theta)\sin(n\theta)$ from 0 to $\pi$ is positive. Pair each positive half-wave with the next negative one, using strict decrease, and keep the remaining positive half-wave if $n$ is odd. For $n\ge m$ integration by parts twice gives
$$
 0<\int_0^\pi -V''(\theta)\sin(n\theta)\,d\theta
 =n^2\int_0^\pi V(\theta)\sin(n\theta)\,d\theta
 =-\frac{\pi n^2}{2}[q^n]\eta(q).
$$
In the last step one can first take Fourier coefficients on circles of radius less than 1 and then pass to the continuous boundary values. This proves the claim from degree 256 onward.

On $0<\theta=h^3\le(13/32)^3$, the small-arc estimate gives $h^4\Re D^3\eta(e^{-ih^3})>3/4$. Here $G_m(\theta)\le\min(m,5/(m\theta^2))$ by the geometric sum and the Taylor lower bound for sine. Therefore
$$
 -h^4 P(\theta)\le 5^{2/3}m^{-1/3}+\frac52(13/32)^4<3/4.
$$
On the remaining arc write $q=(t-i)/(t+i)$, $0\le t\le32$. Then $\cos\theta=(t^2-1)/(t^2+1)$ and $G_m\le(1+t^2)/m$. We verify
$$
 \Re D^3\eta(q)+1-\frac{1+t^2}{m}-\frac72\frac{t^2-1}{t^2+1}>0.
 \tag{2}
$$
The arcs overlap since $2\arctan(1/32)<1/16<(13/32)^3$.

## 2. The finite coefficients

Put $B=1-\eta$. Dividing $E_q(-Z)=0$ by $Z$ gives
$$
 B=\sum_{k\ge2}\frac{(-1)^k}{k!}q^{b_k}Z^{k-1},\qquad
 Z^j=Z^{j-1}+B Z^j\quad(j\ge1).
$$
This is triangular at degree $n$, since $b_k\ge1$ and $B(0)=0$. The function **finite** in [inverse.py](inverse.py) computes $B$ through degree 255 exactly. To use integers only, each degree $n$ is scaled by
$s_n=\prod_{k\ge2,\ b_k\le n} k^{\lfloor n/b_k\rfloor}$.
All divisions are checked for zero remainder. The $B$ coefficients at degrees 1 through 255 are positive, beginning $1/2,1/4,1/12$.

## 3. A local analytic model for the exterior arc

The verification of (2) uses only rational inequalities after a proposal stage. In particular it does not assume accuracy of a numerical root or its derivatives. We explain the bounds implemented in **test**.

For a closed interval $[a,b]$ of $t$ let $q_0$ correspond to its midpoint. Use $q=q_0 e^{idv}$, $-1\le v\le1$, where $d$ is $(b-a)/(1+a^2)$ rounded up to the next multiple of $1/S$, $S=2^{192}$. This covers the interval since the argument has derivative $2/(1+t^2)$. Let $R$ denote the piecewise-linear radius of the exterior least-zero certificate at $a$. Throughout the interval, any zero of modulus below $R$ is the least one by that certificate and monotonicity of its radius.

The proposal gives a complex number $Z_0$ and a polynomial $Y(v)$ of degree at most $L=10$ with constant term 0, all components multiples of $1/S$. Put
$$
 \begin{aligned}
 A_k&=q_0^{b_k}(-Z_0)^k/k!,\qquad y_k(v)=ib_k d v+kY(v),\\
 F(v,x)&=E_{q_0 e^{idv}}(-Z_0e^{Y(v)+x})
       =\sum_{k\ge0} A_k e^{y_k(v)+kx}.
 \end{aligned}
$$
We seek a small correction $x=x(v)$ with $F(v,x)=0$. The use of the same angular coordinate $v$ in the parameter and root model preserves cancellations needed to bound the derivatives.

We use $\|g\|$ for the sum of absolute real and imaginary parts of all coefficients of a polynomial $g$. Let $p_j=\|Y^{(j)}\|$ for $0\le j\le3$ in this section, independently of the Fourier coefficients in Section 1. The code checks $0<|Z_0|<R\le8$, $d\le1/64$, $p_j<1$.

### Moment bounds

The code computes upper bounds $A_{ij}$ for $|\partial_v^i\partial_x^j F(v,0)|$ when $i+j\le4$, $i\le3$. For $0\le k\le K=64$ approximate
$$
 A_k e^{y_k(v)}=\sum_{h\ge0}e_{kh}v^h
$$
through degree $J=30$. The constant is obtained by flooring the exact components of $A_k$ at scale $S$. In **moments**, the integer ratio for the factor passed from $A_k$ to $A_{k+1}$ is $-Z_0q_0^k/(k+1)$. For $h\ge1$, the recurrence
$$
 e_{kh}=\frac1h\sum_{\ell=1}^{\min(h,L)}
          \ell [v^\ell]y_k\ e_{k,h-\ell}
$$
is applied to the rounded coefficients and the result floored at the same scale.

The code checks $b_Kd+Kp_1\le32$, so the coefficient error through index $h$ is bounded by
$$
 \frac2S\prod_{\ell=1}^h(1+32/\ell)
 =\frac2S\binom{h+32}{32}\le2^{J+33}/S.
$$
Indeed the error at step $h$ is at most $2/S$ plus $32/h$ times the previous maximum. Form the polynomial $M_j$ by summing the rounded polynomials with weights $k^j$. The bound $A_{ij}$ starts with $\|M_j^{(i)}\|$, then adds three errors.

1. The rounding allowance is $(K+1)K^j(J+1)J^i 2^{J+33}/S$.
2. Set $p_*=\sum_\ell 8^\ell\|[v^\ell]Y\|$. For the polynomial tail, Cauchy's inequality applied separately at $|v|=8$ to each of the first $K+1$ summands gives an allowance
$$
 \frac{2(J+1)^i}{8^{J+1}}
 \sum_{k=0}^K k^j\frac{R^k}{k!}
     2^{\lceil3(8b_k d+kp_*)/2\rceil}.
$$
Here $e^x\le2^{\lceil3x/2\rceil}$ for $x\ge0$, and the ratio of successive bounds $h^i8^{-h}$ past the cutoff is less than $1/2$. This application of Cauchy's inequality is only to individual entire summands.
3. On the real interval, when $|x|\le u$ and $|Z_0|e^{p_0+u}<R$, the absolute summands of $\partial_v^i\partial_x^j F$ are at most $5 k^{2i+j}8^k/k!$ for $k\ge1$, $i\le3$. This follows by differentiating the exponential, since $|y'_k|\le k^2$, $|y''_k|,|y'''_k|\le k$. Thus the series tail contributes at most $10(K+1)^{2i+j}8^{K+1}/(K+1)!$ by a geometric bound. The needed radius test is checked below.

### Validating the correction and its derivatives

If $c$ is the constant term of $M_1$, then
$$
 \lambda=\max(|\Re c|,|\Im c|)+\|c\|-A_{01}
$$
is a lower bound for $|F_x(v,0)|$ because $A_{01}$ includes $\|c\|$. Set $u=3A_{00}/\lambda$, $B_*=2^{60}$. The code requires
$$
 \lambda>0,\qquad p_0+u<1,\qquad |Z_0|<R(1-p_0-u),\qquad
 u B_*<\lambda/2.
$$
These numerical tests on the computed bounds justify a posteriori the radius condition in item 3 using $e^x\le(1-x)^{-1}$. In particular the construction of the numerical bounds did not need an assumed zero. On $|x|\le u$ all the derivatives with $0\le i\le3$ and $1\le 2i+j\le8$ are bounded by $B_*$, since $5\sum k^8 8^k/k!\le5\cdot8! e^{8e}<2^{60}$.

On $|x|=u$ the difference from $x F_x(v,0)$ is at most $A_{00}+u^2 B_*/2<u\lambda$. Hence a unique simple correction exists by Rouché. For those parameters corresponding to the target interval in $t$, it gives the desired zero by the radius bound, with agreement of the derivatives by simplicity and local uniqueness. Identification on the possibly larger angular interval is unnecessary. We have $|F_x(v,x(v))|\ge\lambda/2=\delta$. Define
$$
 C_{ij}=A_{ij}+u A_{i,j+1}+u^2 B_* \quad (i+j\le3).
$$
By Taylor's formula these bound the derivatives at the corrected point. The following bounds for $|x^{(j)}(v)|$ result by differentiating $F(v,x(v))=0$ three times,
$$
 \begin{aligned}
 u_1&= C_{10}/\delta,\\
 u_2&=(C_{20}+2C_{11}u_1+C_{02}u_1^2)/\delta,\\
 u_3&=(C_{30}+3C_{21}u_1+3C_{12}u_1^2+C_{03}u_1^3
                  +3(C_{11}+C_{02}u_1)u_2)/\delta .
 \end{aligned}
$$

### Final inequality

Write $W(Y)=-Y'''+3Y'Y''-(Y')^3$. The code computes this polynomial exactly at scale $S^3$. Replacing $Y$ by $Y+x$ changes its values by at most
$$
 E=u_3+3u_1p_2+3(p_1+u_1)u_2+(p_1+u_1)^3-p_1^3 .
$$
Denote the constant coefficient of $W(Y)$ by $w_0$. Since $\eta=Z_0^{-1}e^{-Y-x}$ on the arc,
$$
 \left|\frac{d^3\eta}{dv^3}-\frac{w_0}{Z_0}\right|
 \le \frac{\|W(Y)-w_0\|+E+(p_0+u)\|w_0\|}
 {(1-p_0-u)\max(|\Re Z_0|,|\Im Z_0|)}.
$$
Indeed use $|e^{-Y-x}-1|\le(p_0+u)/(1-p_0-u)$ on the constant term. Now $D^3=i d^{-3}d^3/dv^3$. Thus subtract the last error bound from $-\Im(w_0/Z_0)$ and divide by $d^3$ to get a lower bound for $\Re D^3\eta$. The other terms of (2) decrease with $t$, so it suffices to use their values at $b$.

## Replay and limits

Run the local command below with standard Python 3.9 or newer.

    python3 -IB inverse.py

The observed run verified the finite coefficients and covered $0\le t\le32$ by 249 closed intervals. The code checks coverage without gaps and rejects deliberate removal of the third term in several proposals. The finite certifier is only one component of this argument. It depends on the separate proof that the moving radius contains only the least zero, on the small-arc third-derivative certificate and on the analytic first-zero construction.
