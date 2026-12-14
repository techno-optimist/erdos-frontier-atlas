# A derivative estimate outside the centroid disk

Let $E$ be a continuum of logarithmic capacity one with equilibrium centroid zero. Write $\Phi(w)=w+O(1/w)$ for its exterior map and $\phi$ for the inverse. For $z$ in the unbounded complementary domain, $|z|\ge2$, put
$$
 g=\log|\phi(z)|,\qquad L=2\cosh g-2,\qquad
 \eta=1-\frac{|z|-2}{L}.
$$
Then $0\le\eta\le1$ and
$$
 0\le Q_z:=\log\frac{|\Phi'(\phi(z))|}{1-e^{-2g}}
 \le 2\log(1+\sqrt\eta)-\frac{2\sqrt\eta}{1+\sqrt\eta}
 \le\min\{\eta,2\log2-1\}.                                          \tag{1}
$$

## 1. The radial flow

Rotate so $z=x\ge2$. Choose a real point $z_0\in E$. Such a point exists by connectedness and the centroid assumption, and $z_0<x$ by the [centroid disk bound](gap.md). The function
$$
 f(\zeta)=\frac1{\Phi(1/\zeta)-z_0}=\zeta+z_0\zeta^2+O(\zeta^3)
$$
is univalent in the unit disk. We use the radial Loewner representation, as summarized in [Schleißinger, Theorem 2.3.3(a,b) and (2.3.1)](https://d-nb.info/1102824917/34#page=17). There are probabilities $\sigma_t$ on the unit circle such that
$$
 \dot w=-w P(w,t),\qquad
 P(w,t)=\int\frac{1+\kappa w}{1-\kappa w}\,d\sigma_t(\kappa),\qquad
 w(0,\zeta)=\zeta,\qquad f(\zeta)=\lim_{t\to\infty}e^t w(t,\zeta)
$$
locally uniformly. In particular the derivatives converge. Denote the second coefficient of $e^t w(t,\cdot)$ by $d(t)$. Comparing Taylor coefficients gives
$$
 d(0)=0,\qquad \dot d=-2e^{-t}\int\kappa\,d\sigma_t,\qquad d(\infty)=z_0 .
$$

Evaluate the flow at $\zeta=1/\phi(x)$, so $f(\zeta)=1/(x-z_0)>0$. Put $w=r e^{i\theta}$ with continuous angle tending to zero. This is possible since the flow never hits zero and $e^t w$ tends to a positive real. Define
$$
 \rho=e^{-t},\qquad a=\frac{(1-r)^2}{r},\qquad R=\rho a/L,\qquad
 c=1-\cos\theta.
$$
Here $a(0)=L$, $R(0)=1$ and $R(\infty)=(x-z_0)/L$ is finite.

At each time write $\kappa w=r e^{i\varphi}$ and $b=2(1-\cos\varphi)$, so $|1-\kappa w|^2=r(a+b)$. A subscript $\kappa$ on a time derivative means its contribution from this point of the driving measure. Integrating these expressions in $d\sigma_t$ gives the actual time derivatives almost everywhere. Direct differentiation gives
$$
 \dot\theta_\kappa=-\frac{2\sin\varphi}{a+b},\qquad
 \dot a_\kappa=\frac{a(a+4)}{a+b},\qquad
 \dot R_\kappa=R\frac{4-b}{a+b}\ge0 .                               \tag{2}
$$

In the same variables,
$$
 Q_x=\int_0^\infty\int q_\kappa\,d\sigma_t\,dt,
 \qquad q_\kappa=\frac{b(4-b)}{(a+b)^2}.                             \tag{3}
$$
Indeed the logarithmic derivatives of $e^t w$ and $w/(\zeta\partial_\zeta w)$ are $1-P$ and $wP_w$. Since
$$
 |\Phi'(1/\zeta)|=\frac{|\zeta|}{|f(\zeta)|\,|f(\zeta)/(\zeta f'(\zeta))|},
$$
and $\log(1-r^2)$ increases to zero, $Q_x$ is the time integral of
$$
 \frac{1+r^2}{1-r^2}\operatorname{Re}P-1-\operatorname{Re}(wP_w).
$$
For a driving point $\kappa$ the expression simplifies to $4r^2\sin^2\varphi/|1-\kappa w|^4=q_\kappa$. This proves (3).

## 2. Accounting for the centroid

Define
$$
 Y=d+\rho/w+\rho\bar w,\qquad H=\operatorname{Re}Y+2\rho c .
$$
From the flow equation,
$$
 \dot Y_\kappa=\frac{2\rho e^{-i\theta}}{a+b}(e^{2i\varphi}-1),\qquad
 C_\kappa:=-\frac{\dot H_\kappa}{L}
  =\frac{2R}{a(a+b)}\big[a c+b(1+\cos(\varphi-\theta))\big]\ge0.
$$
The initial and terminal values of $H$ are $2+L\cos\theta(0)$ and $x$. Thus
$$
 \int_0^\infty\int C_\kappa\,d\sigma_t\,dt=\eta-c(0).
                                                                    \tag{4}
$$
In particular $\eta\ge0$, and $\eta\le1$ follows from $x\ge2$.

## 3. A square completion

Fix $\Lambda\ge1$ and put
$$
 \lambda=\max(1,\sqrt{\Lambda/R}),\qquad
 p=\cos(\theta/2),\quad h=\sin(\theta/2),\qquad
 V=4\lambda(1-p)-c .
$$
We use the signed cosine, with the continuous angle fixed in Section 1. Thus $V$ is smooth in $\theta$, $V\ge0$ since $c=2(1-p^2)$, and $RV\to0$ at infinity.

We claim the pointwise inequality
$$
 C_\kappa+\left(\frac{d}{dt}(RV)\right)_\kappa
 \ge\Lambda q_\kappa-(\lambda-1)^2\dot R_\kappa .                     \tag{5}
$$
If $b=4$ then $\dot R_\kappa=\dot\theta_\kappa=q_\kappa=0$ and it follows immediately. Otherwise put
$$
 y=b/a,\qquad v=\frac{2\sin\varphi}{4-b},\qquad
 v^2=\frac b{4-b},\qquad \frac{q_\kappa}{\dot R_\kappa}=\frac{y}{R(1+y)}.
$$
By (2), $R\dot\theta_\kappa/\dot R_\kappa=-v$, and
$$
 \frac{C_\kappa}{\dot R_\kappa}=yp^2+h^2+(1+y)h^2v^2+2yphv .
$$
Since $V_\theta=2(\lambda-p)h$, the left side of (5) divided by $\dot R_\kappa$ equals
$$
 \begin{aligned}
 &yp^2-h^2+(1+y)h^2v^2+2((1+y)p-\lambda)hv
                   +4(\lambda+R\lambda')(1-p)\\
 &\quad=(1+y)\left(hv+p-\frac{\lambda}{1+y}\right)^2
    +\lambda^2\frac{y}{1+y}-(\lambda-1)^2
    +(2\lambda+4R\lambda')(1-p),
 \end{aligned}
$$
where the prime denotes the derivative with respect to $R$. The final term is nonnegative, and $\lambda^2\ge\Lambda/R$, proving (5). At $R=\Lambda$ one may use either one-sided derivative. The composition is locally absolutely continuous, and on any interval where $R=\Lambda$, (2) forces $b=4$ almost surely at almost every time.

Average (5) over $\kappa$ and integrate in time. The total derivative contributes $-V(0)$, with $V(0)$ evaluated at time zero. Using (3), (4) and monotonicity of $R$ gives
$$
 \Lambda Q_x\le\eta+\int_1^\Lambda (\sqrt{\Lambda/R}-1)^2\,dR
 =\eta+\Lambda\log\Lambda-3\Lambda+4\sqrt\Lambda-1.
$$
Take $\Lambda=(1+\sqrt\eta)^2$ to obtain (1). The displayed upper function of $\eta$ vanishes at zero, has derivative $1/(1+\sqrt\eta)^2$ and takes value $2\log2-1$ at one.
