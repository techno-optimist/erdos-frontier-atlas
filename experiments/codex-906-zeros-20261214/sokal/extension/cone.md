# A finite criterion for arbitrary real powers of both zero branches

Use the branches of [the two normalized zeros](../ratio/README.md) with
$$
    A=\log Z_1,\qquad B=\log(q Z_2/2),\qquad L=A-B=\log(2F/q)
$$
vanishing at zero. For arbitrary real $x,y$ put
$$
                W_{x,y}=Z_1^x(qZ_2/2)^y=\exp(xA+yB).
$$

**Proposed theorem.** All Taylor coefficients of $W_{x,y}$ are nonnegative if and only if
$$
         x+y\ge0,\qquad 3x+y\ge0,\qquad [q^6]W_{x,y}\ge0 .         \tag{1}
$$
The third inequality is a fixed polynomial test. To evaluate it put $s=x+y,\ t=-y$ and take the polynomials $U,V$ with coefficients in degrees 1 through 6
$$
 \begin{aligned}
 U&:\quad (1/2,3/8,1/4,41/192,13/80,85/576),\\
 V&:\quad (1/3,1/12,11/162,35/2592,47/1080,-407/116640).
 \end{aligned}
$$
The quantity to test is $[q^6]\sum_{j=1}^{6}(sU+tV)^j/j!$.

All coefficients of the logarithm are nonnegative if and only if the first two inequalities of (1) hold and $34425(x+y)+814y\ge0$. This also describes exactly the powers for which every further positive real power of $W_{x,y}$ has nonnegative coefficients, by differentiating at exponent zero and conversely exponentiating.

## 1. The missing endpoint of the logarithmic comparison

The input about $A$ is its strict positivity in positive degrees, which follows from the [first reciprocal sign](../inverse.md). The input about $L$ is the [single-exception theorem](../ratio/powers.md). We also claim
$$
    J=3B-A,\qquad [q]J=0,\qquad [q^n]J>0\quad(n\ge2).
$$
In particular the factor 3 comparing the two branch logarithms is optimal.

Use $D=q\partial_q=i\partial_\theta$ on $q=e^{-i\theta}$ and set $P=\sum_{j=1}^{12}c_j\cos(j\theta)$ with $10000c_j$ in order
$$
 (-42718,-7462,-28404,14977,-26389,32337,
                         -22695,20862,-2538,13131,-9609,20617).
$$
The check below proves $P-\Re D^2J>0$ on $0<\theta\le\pi$. Thus $T=\Re J-\sum c_j\cos(j\theta)/j^2$ is strictly convex there and $T'(\pi)=0$. Unlike the shifted ratio logarithm this function has a logarithmic singularity at zero. By the Airy expansions $J+2\log(1-q)$ extends continuously to the closed disk, using local logarithms of the corresponding nonzero extensions. In particular $T=-2\log\theta+O(1)$ at zero. The Fourier coefficients are obtained by taking radial limits as usual, since $\log|1-re^{-i\theta}|$ for $1/2\le r<1$ is dominated by a constant times $1+|\log\theta|$ on this arc.

For $n>12$ integrate by parts from a positive lower endpoint and let it decrease to zero. Since $T(\theta)\sin(n\theta)\to0$, the result is
$$
  0<\int_0^\pi -T'(\theta)\sin(n\theta)\,d\theta
      = n\int_0^\pi T(\theta)\cos(n\theta)\,d\theta
      = \frac{\pi n}{2}[q^n]J .
$$
The first integral exists by this identity and the integrability of $T$. Strict positivity follows by pairing successive half-waves with the positive strictly decreasing function $-T'$. No derivative of an asymptotic error is required.

### Checks

On $\theta=h^3$ for $0<h\le H=13/32$ use the logarithmic coordinates $s_1,s_2$ of [the derivative estimates](../ratio/estimates.md). Put $d=3s_2-s_1$. Up to a constant and a linear term in $\theta$, $J=-2\log(i\theta)+h^2d$. Therefore
$$
        -h^6 D^2J=2+\frac{h^2}{9}(-2d+2h d'+h^2d'')
$$
using $h$ derivatives. Its real part exceeds 1 on the 2,048 equal intervals in [cone.cpp](cone.cpp), with a minimum lower bound above 1.82. Since $H^6\sum |c_j|<1$, this proves the corrected inequality on this arc.

On the rest of the circle use the two validated models $Z_1=U_0 e^{X+\xi}$, $Z_2=V_0 e^{Y+\eta}$ at $q=q_0 e^{idv}$, with $v\in[-1,1]$ and $d$ now the angular scale. With $v$ derivatives we have
$$
   -\Re D^2J =\Re(3Y''-X'')/d^2+\text{error},\qquad
      |\text{error}|\le(3u_2+r_2)/d^2
$$
using the existing certified bounds $u_2,r_2$ on $|\eta''|,|\xi''|$. Add the correction with the identical degree-seven expansion and eighth-order remainder used in the logarithmic check there. The script [cone.py](cone.py) verifies the combined polynomial inequality on 356 closed intervals by exact rational arithmetic, also checking the coefficients of $J$ through 12 by the [Lagrange inversion control](README.md).

## 2. Arbitrary powers

The necessity of $x+y\ge0$ follows by letting $q\uparrow1$, since otherwise $W_{x,y}(q)\to0$ by the Airy estimates although its constant term is one. Also $[q]W_{x,y}=(3x+y)/6$. These conditions are necessary for nonnegative logarithmic coefficients too, by exponentiation.

For $y\ge0$ the first two conditions give coefficientwise nonnegativity of
$$
                       xA+yB=(x+y/3)A+(y/3)J .
$$
For $y<0$ write $xA+yB=sA+tL$ with $s\ge0$ and $t>0$. Let $U_*,V_*$ be the polynomials of terms through degree 10 of $A,L$. Their terms through 6 are $U,V$ above. The tail of $sA+tL$ after degree 10 is nonnegative. Every product of two or three factors from $\{U_*,V_*\}$ is coefficientwise nonnegative by the exact multiplications in [cone.py](cone.py). Thus all powers of $sU_*+tV_*$ of orders at least two are nonnegative, by writing the order as a sum of twos and threes. Exponentiating this polynomial can give a negative coefficient only at degree 6. If that test passes, multiplying by the exponential of the tail preserves nonnegativity. This proves (1).

For the logarithm the degree-six inequality itself is $s(85/576)-t(407/116640)\ge0$, yielding the stated linear condition.

## Replay

Use the existing compiler and arithmetic assumptions of the two-branch estimates. The Python check requires the script **exterior.py** from the merged proof with the function **corrected**.

    c++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off cone.cpp -o recheck
    ./recheck
    python3 -IB cone.py
