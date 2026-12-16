# A common endpoint ratio above one threshold

At activity $\lambda_n\sim c(\log n)^3$, the [degree-three and degree-four laws](separation.md) differ in their own normalized units **at every** $0<c<\infty$. Do they give different extremes for the [ratio of support endpoints](ratios.md)?

**Only below a single threshold.** This is a consequence of the [support theorem](support.md), the [strict separation](separation.md) at one cost ratio and the [equality](asymmetric.md) at all sufficiently large cost ratios. The threshold has an implicit formula, with the explicit bounds
$$
                         \tfrac14<c_{\rm eq}<24 .
$$

For degree cap $j=3,4$, let $l\le u$ be the endpoints of the support of a weak limit of
$$
   \frac{(\alpha-X)\log\log n}{\Gamma_j n},\qquad \Gamma_j=h_{j-1}/6 .
$$
Here $X$ is the size of a random independent set in a forest on $n$ vertices, with weights $\lambda_n^X$, and $\alpha$ is the maximum size. Write $R_j(c)$ for the supremum of $u/l$ for nonconstant limits. By reflection the same supremum holds for $(1-l)/(1-u)$. Neither is attained. Write $U_j(l)$ for the largest feasible upper endpoint at fixed $l$, suppressing its dependence on $c$.

| Activity multiplier | Endpoint ratios | Upper endpoints for all sufficiently small $l>0$ |
|---|---|---|
| $c<c_{\rm eq}$ | $R_3<R_4$ | $U_3(l)<U_4(l)$ |
| $c=c_{\rm eq}$ | $R_3=R_4$ | $U_3(l)<U_4(l)$ |
| $c>c_{\rm eq}$ | $R_3=R_4$ | $U_3(l)=U_4(l)$ |

The middle row distinguishes equality of the limiting slopes from equality of the actual boundary curves. The same conclusions as for $j=4$ apply to every higher degree cap and to unrestricted degree after normalizing by the corresponding constant.

## 1. The first strict inequality

Let $f_j(t)=F_{j,1}(t)$ be the finite-pattern infimum of the expected alternating cost with prices $(t+1,t)$ divided by leaf entropy in bits. At a fork the product of the three labels must be one for $j=3$ and may be at least one for $j=4$. Set
$$
 \tau=\inf\{t>0:f_3(t)>f_4(t)\},\qquad
 I_j(T)=\int_0^T\frac{dt}{f_j(t)},\qquad C=\frac{1}{c^{1/3}\log2}.
$$
Both $f_j$ are positive, increasing and concave. They satisfy $f_3\ge f_4$. The [strongly asymmetric comparison](asymmetric.md) gives equality for $1+1/t\ge32$, and [separation](separation.md) gives strict inequality for $1+1/t=52/25$. By continuity,
$$
          \frac1{31}\le\tau<\frac{25}{27},\qquad
 I_4(T)-I_3(T)
 \begin{cases}
   =0& T\le\tau,\\
   >0& T>\tau .
 \end{cases}                                                       \tag{1}
$$
Indeed every interval $(\tau,T)$ with $T>\tau$ contains an open subinterval of strict inequality. No assumption is needed on whether the strict set has gaps.

By [the ratio formula](ratios.md), $R_j(c)=1+1/T_j$ with $I_j(T_j)=C$. Both integrals are continuous and strictly increasing from zero to infinity. Thus (1) gives the middle column of the table with
$$
                    c_{\rm eq}=\big((\log 2) I_4(\tau)\big)^{-3}.
$$

For the numerical bounds, the single-fork upper estimate $f_4(t)\le (3/4^{1/3})((t+1)t^2)^{1/3}$ gives, by substituting $t=v^3$ and applying Jensen to $(1+v^3)^{-1/3}$ as a convex function of $v^3$,
$$
 I_4(1/31)^3\ge\left.\frac{16T}{4+T}\right|_{T=1/31}
                       =\frac{16}{125}.
$$
In the other direction [the binary cost bound and integral check](ratios.md) give $f_4(t)\ge ((t+1)t^2)^{1/3}$ and $I_4(1/3)\le23/16$. On $[1/3,25/27]$ we therefore have $f_4(t)\ge (52/25)^{1/3}t>5t/4$. Hence
$$
               I_4(\tau)<\frac{23}{16}+\frac45\log(25/9).
$$
These imply the claimed bounds using $0.69<\log2<0.694$ from the [logarithm check](ratios.py) and $\log(25/9)<1.03$ by the exponential series through degree four.

## 2. Where the whole boundary agrees

Put $\theta_j=1/T_j$. For $\theta>0$ let
$$
          X_j(\theta)=\theta I_j^{-1}\big((I_j(1/\theta)-C)_+\big)
$$
and take $X_j(0)=e^{-C}$. These are the support values of $u-(1+\theta)l$. For small $l>0$, the [boundary formula](ratios.md) is
$$
      U_j(l)=\min_{0\le\theta\le\theta_j}
                   \{(1+\theta)l+X_j(\theta)\}.                    \tag{2}
$$
Every minimizing $\theta$ tends to $\theta_j$ from below as $l\downarrow0$. Indeed $X_j$ is nonincreasing and positive below $\theta_j$, and the endpoint $\theta_j$ would attain the forbidden ratio. In particular $U_j(l)/l\to R_j(c)$, giving the first row.

In the other two rows the two $\theta_j$ have a common value $\theta_*$. For $c>c_{\rm eq}$ we have $1/\theta_*<\tau$. Just below $\theta_*$, both integrals in the formula for $X_j$ agree by (1), and the inverse arguments are near zero, so $X_3=X_4$. Hence the minima agree. For $c=c_{\rm eq}$ we have $1/\theta_*=\tau$. Just below $\theta_*$, the inverse functions still agree at both arguments but $I_4(1/\theta)>I_3(1/\theta)$, so $X_4>X_3$. Evaluating both objectives at a degree-four minimizer proves the strict inequality in the middle row.

## 3. A second-order test at the threshold

The [strongly unequal cost expansion](asymmetric.md) gives
$$
 f_j(t)=\frac{3}{4^{1/3}} t^{2/3}(1+t)^{1/3}
                   (1+O(e^{-b/t}))\qquad(t\downarrow0)
$$
for some $b>0$. Integrating the reciprocal gives
$$
 I_j(t)=4^{1/3}t^{1/3}\left(1-\frac{t}{12}+\frac{2t^2}{63}
                         +O(t^3)\right),\qquad
 I_j^{-1}(y)=y^3/4+O(y^6).                                       \tag{3}
$$

For fixed $c$, abbreviate $T=T_j$, $f=f_j(T)$, $d=f'_{j,+}(T)$, with a finite right derivative by concavity. Expanding at $z=\theta_j-\theta\downarrow0$ gives
$$
 I_j(1/\theta)-C=
      \frac{T^2}{f}z+\left(\frac{T^3}f-\frac{dT^4}{2f^2}\right)z^2
            +o(z^2).
$$
Thus $X_j(\theta_j-z)=K z^3+L z^4+o(z^4)$ with
$$
          K=\frac{T^5}{4f^3},\qquad
          L=K\left(2T-\frac{3dT^2}{2f}\right).
$$
In (2) a minimizing $z$ satisfies $z=O(\sqrt l)$ by comparison with zero. Dividing $-lz+Kz^3$ by $l^{3/2}$ gives a cubic in $z/\sqrt l$ with unique minimum at $1/\sqrt{3K}$ on the nonnegative axis. The remaining terms tend to zero uniformly on bounded scaled intervals, so $z/\sqrt l\to1/\sqrt{3K}$. Evaluating the quartic at this minimizing sequence for a lower bound and the full objective at $z=\sqrt{l/(3K)}$ for an upper bound yields
$$
 U_j(l)=R_j(c)l-\frac{2l^{3/2}}{3\sqrt{3K}}
                         +\frac{L}{9K^2}l^2+o(l^2).
$$

At $c=c_{\rm eq}$ the first two terms coincide. With $f=f_3(\tau)=f_4(\tau)$ the difference is
$$
 U_4(l)-U_3(l)=
          \frac{2f^2}{3\tau^3}
              \big(f'_{3,+}(\tau)-f'_{4,+}(\tau)\big)l^2+o(l^2).
$$
The coefficient is nonnegative. Strict separation for small positive $l$ was proved above even if this coefficient vanishes.

## 4. The two extremes of the activity scale

For $c\to\infty$ write $D=4c(\log2)^3$. Cubing (3) gives $D^{-1}=T_j-T_j^2/4+13T_j^3/112+O(T_j^4)$, so the common ratio has expansion
$$
             R_3(c)=R_4(c)=D+\tfrac34+\frac{3}{56D}+O(D^{-2}).
$$

At the opposite extreme the [small-perturbation argument](support.md) gives $f_j(t)=t+1/2$ for all sufficiently large $t$. Therefore
$$
        I_j(t)=\log(t+1/2)+q_j
$$
there, with $q_4>q_3$ by (1). For all sufficiently small $c$ we get exactly
$$
             R_j(c)-1=\frac{1}{e^{C-q_j}-1/2}.
$$
Thus as $c\downarrow0$ both suprema tend to one, while $(R_4-1)/(R_3-1)$ tends to the constant $e^{q_4-q_3}>1$.
