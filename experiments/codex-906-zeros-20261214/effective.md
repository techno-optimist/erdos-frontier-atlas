# An explicit improvement uniform in the growth order

This appendix to [the row construction](better.md) gives
$$
 \limsup_n n^{1/2-1/p}\rho_n(f)
             \le (1-1.7\cdot10^{-7})\sqrt\pi W_p
                   \qquad (2\le p<\infty).                       \tag{A}
$$
Each $p$ has its own function with $\log M_f(r)\sim r^p/p$.
The improvement is intentionally conservative.
Use the second table of that note, with $q_0=9,q_1=68,d\le41$.
Keep its notation and take
$$
              \epsilon=.003,\qquad \delta=.025,\qquad a=.49 .
$$
Instead of invoking the local inverse in §3 we construct the
coefficients explicitly by residues. The heat equation then
controls the increments throughout the range where the selected
event matters. The numerical bounds below can also be checked
with [effective.py](effective.py).

## 1. A uniform bound for the weight

For all admissible $\Delta$,
$$
                     W(u)/W_p\le 1/\cosh\Delta.                   \tag{B}
$$
Equality holds for $p=2$. For $p>2$, write $y=e^{2\Delta}$,
$b_*=b(u_*)$, $A=b_*/p<1$, $C=\beta b_*$. Then
$$
 \frac{W(u)}{W_p}
  =\sqrt y\left(\frac{1-Ay}{1-A}\right)^\gamma
                 \left(\frac{1+C}{1+Cy}\right)^{1+\gamma}.
$$
The arithmetic mean of $(1-Ay)/(1-A)$ and $(1+y)/2$ with
weights $\gamma,1$ is $(1+Cy)/(1+C)$. Indeed these affine
expressions agree at one, and equality of slopes follows by
stationarity of the displayed ratio at one. The weighted
geometric mean gives (B). In particular $\log\cosh\Delta\ge
.49\Delta^2$ for $|\Delta|\le.06$, by
$\log(1+\Delta^2/2)\ge\Delta^2/2-\Delta^4/8$.

## 2. Interpolation at the square

In an active range define
$$
 \xi=\epsilon(1+4i a t_0/h)\chi(t_0),\qquad |\xi|\le .003005.
$$
For $d=2$ let $Z=(0,1)$. For odd $d$ let $Z$ consist of
$(0,1,-1)$ followed by $(d-3)/2$ pairs $(0,1)$. Prescribe
the offsets at $\tau=i$ by $u_r=\xi(Z_r-\bar Z)$ where
$\bar Z$ denotes the arithmetic mean. This gives (9) with
$S_r=Z_{r+1}-Z_r$, so $1\le |S_r|\le2$. Put
$B_{r+1}-B_r=u_r$, centering this periodic primitive so the
largest and smallest real partial sums before multiplying by
$\xi$ are opposite. Direct summation gives
$$
 |u_r|\le1.5|\xi|,\qquad |B_r|\le|\xi|,\qquad
 \frac1d\sum_r|B_r-\bar B|^2\le|\xi|^2/4.
$$
For odd $d$, $\bar Z=(d-3)/(2d)$ and the normalized variance
of the partial sums of $Z_r-\bar Z$ is $(1-d^{-2})/4$.

Use the theta product $P$ of §3 and set
$$
 G(z)=e^{2\pi i B_0}
       \prod_{r=0}^{d-1}\frac{P(z-ri-u_r;di)}{P(z-ri;di)} .
$$
This function is elliptic with periods $1,di$ since $\sum u_r=0$.
The residues $R_r$ at $ri$ sum to zero. Let
$\widehat R_l=d^{-1}\sum_{r=0}^{d-1} R_r\omega^{-rl}$ and
$A_0=d^{-1}\sum_r G(ri+1/2)$. Then
$$
             G(z)= A_0+\sum_{l=1}^{d-1}
          \frac{\widehat R_l}{J_l(i)}\frac{P(z+s_l;i)}{P(z;i)}.
                                                                    \tag{C}
$$
Indeed the summands are elliptic with these periods, and the
residues agree by the theta multipliers. Thus the difference is
constant, determined by averaging at the indicated midpoints.
For $A_l=\widehat R_l/(A_0J_l(i))$ the corresponding section
$P(z;i)+\sum_l A_l P(z+s_l;i)=G(z)P(z;i)/A_0$ has exactly
the prescribed zeros. All coefficients are smooth functions of
$\xi$ as long as $A_0\ne0$.

Here are quantitative estimates for (C). Write $q=e^{-2\pi}$.
The product gives
$$
 \begin{aligned}
 R_r &=\frac{e^{2\pi i B_r}-e^{2\pi i B_{r+1}}}{2\pi i}
             \,E_{r,-},\\
 G(ri+1/2)&= e^{\pi i(B_r+B_{r+1})}\cos(\pi u_r)\, E_{r,+},\\
 E_{r,\pm}&=\prod_{m\in\mathbb Z\setminus\{0\}}
       \frac{1\pm q^{|m|}\exp(-2\pi i\operatorname{sgn}(m)u_{r-m})}
            {1\pm q^{|m|}} .
 \end{aligned}
$$
To see the prefactors, for $s\ne r$ extract
$\exp(i\pi\operatorname{sgn}(r-s)u_s)$ from the ratio of sine
factors at $ri$ or $ri+1/2$. Together with the initial exponential
this gives $\exp(i\pi(B_r+B_{r+1}))$. The term $s=r$ gives
$-\sin(\pi u_r)/\pi$ for the residue, or $\cos(\pi u_r)$ for
the midpoint. The other factors collect by $m\equiv r-s\bmod d$.
Thus
$$
 |E_{r,\pm}-1|\le \exp\left(
       \frac{6\pi|\xi| e^{3\pi|\xi|}q}{(1-q)^2}\right)-1
       \le .04|\xi|,
 \qquad |A_0-1|<.02 .
$$
For the last bound use $e^{2\pi|\xi|}\cosh(1.5\pi|\xi|)
(1+.04|\xi|)-1$.

Write $B'_r=(e^{2\pi i B_r}-1)/(2\pi i)$. Its standard deviation
is at most $e^{2\pi|\xi|}|\xi|/2$, by the Lipschitz bound and
the formula for variance by pairwise distances. Then
$R_r=B'_r-B'_{r+1}+D_r$, $|D_r|\le .062|\xi|^2$.
Since $|J_l(i)|\ge\sin(\pi s_l)/\pi$ by the product and
$|1-\omega^l|=2\sin(\pi s_l)$, Parseval and Cauchy–Schwarz give
$$
 \sum_{l=1}^{d-1}|A_l|
 \le\frac{\pi\sqrt{d-1} e^{2\pi|\xi|}|\xi|
         +(\pi d/\sqrt3)\,.062|\xi|^2}{.98}<.068.                \tag{D}
$$
Here $\sum_{l=1}^{d-1}\csc^2(\pi s_l)=(d^2-1)/3$ follows
by taking two logarithmic derivatives of the sine multiplication
formula and removing the pole at zero. This also completes the
coefficient definition of (5) with uniformly Lipschitz envelopes
and $|c_k-1|\le.068$.

## 3. Large prediction errors

Use (7) of the row construction. It suffices to work in the
limiting geometries as $n,m\to\infty$. First we give a displacement
bound independent of the selected event, valid also when that event
is far away.

Choose the nearest square in log width. Its distance is at most
$(\log\varphi)/2$. Take the shorter of its two evolving edges as
$U$ for this estimate only, orienting the basis as in §1.
Then $1\le Y_0=\Im\tau\le\sqrt5/2$. Indeed
$$
 D^2=\cosh(2t)-|\sinh(2t)|/\sqrt5
$$
for this choice. In the coordinate $z=w/U$, the weighted modulus
$e^{-(\Re w)^2/2}|T(w)|$ is a constant times
$$
                    e^{-\pi(\Im z)^2/Y_0}|P(z;\tau)|.
$$
This follows directly by taking absolute values in §3.
The displayed expression is periodic and bounded by $1.8$.
To check, take $|y|=|\Im z|\le Y_0/2$. The weighted sine
factor is at most $(e^{\pi Y_0/4}+1)/2$, by bounding its two
exponentials separately. The remaining product is at most
$\exp((e^{-\pi}+e^{-3\pi})/(1-e^{-2\pi}))$.
For $|z|\le.046$ the expression is at least $3|z|$, using
$|\sin\pi z|\ge\sin(\pi |z|)$ and the product lower bound
$1-2e^{2\pi |z|}e^{-2\pi}/(1-e^{-2\pi})$.

On circles of radius $.108$ in $w$ about each lattice point,
the corresponding $|z|$ measured from that point is at most
$.046$, and the lower bound is at least $3\cdot.108/\sqrt{2\pi}$.
This exceeds $.068\cdot1.8$, so (D) and Rouché give the required
one-for-one tracking everywhere, including uniform simplicity on
bounded strips. There are no other zeros, since the logarithm
of the unperturbed weighted modulus is superharmonic on the
complement of the disks and takes its minimum on their boundary
by periodicity. For the simplicity estimate, first use a slightly
smaller radius by the strict margin, then apply the minimum
modulus principle to the quotient by the linear zero factor on
each disk. The circles are disjoint by $Y_0\ge1$. The estimates
hold for sufficiently late finite geometries by their strict
margins. In particular the hypotheses for the chart argument
of (7) hold with these specific amplitudes.

The limiting covering radius is at most $\sqrt\pi+.108$. Thus
for $|\Delta|\ge.35$ the normalized upper bound in (7), divided
by $W_p\sqrt\pi$, is at most
$(1+.108/\sqrt\pi)/\cosh(.35)<.9995$ by (B).


## 4. The heat equation and motion of the rows

Now suppose an event is active, with $|t_0|\le.05$ and
$|\Delta|\le.35$. Return to the basis of this selected event,
so $|t|\le.4$. Work with the limiting geometry
$$
 D^2=\cosh(2t)\pm \sinh(2t)/\sqrt5,\qquad
 Y_0=\Im\tau=D^{-2},\qquad
 \Re\tau=(h/2)Y_0\sinh(2t),\qquad |\tau'|=2Y_0.
                                                                    \tag{E}
$$
Here $\tau'$ means derivative in real $t$.
One may pass to subsequences where $t,t_0$ converge and the
modulus, choice of edge and residues $J\bmod d,r_0\bmod d$
are fixed. The simple zeros we exhibit for the limiting section
then persist at converging positions by Rouché, giving the same
limiting strip bounds for the finite charts.

Hold $A_l$ fixed while following $\tau$ from $i$, and put
$$
        F(z;\tau)=P(z;\tau)+\sum_{l=1}^{d-1}A_lP(z+s_l;\tau).
$$
The extra row phase $\omega^{r_0 l}$ is harmless throughout, as
it is obtained by translating by $r_0\tau$ and multiplying by a
nowhere-zero factor. The equation
$$
               4\pi i F_\tau=F_{zz}+c(\tau)F
$$
follows first for $P$. Indeed $4\pi i P_\tau-P_{zz}$ has the same
multipliers under $1,\tau$ as $P$, by direct differentiation.
It vanishes at zero by oddness, so the quotient by $P$ is constant
in $z$. This proves the equation also for each real translate
and their linear combination.

Track the zeros $z_r=r\tau+u_r$, where offsets are periodic
in $r$ modulo $d$, starting at the offsets of §2 of this appendix.
They remain analytic in $\tau$ while simple. There are $d$ zeros
per parallelogram with sides $1,d\tau$, counted with multiplicity,
by the argument principle and the multipliers. The section cannot
vanish identically since the average of the ratios
$F(z+r\tau;\tau)/P(z+r\tau;\tau)$ over $r\bmod d$ is one.
The sum $\sum u_r$ remains zero. Indeed $F/P$ is elliptic for
these periods, so the sum of its zeros minus poles is a period,
by integrating $z(F/P)'/(F/P)$ on a translated period parallelogram.
This period is zero initially, hence stays zero by continuity.
Thus up to a nonzero constant in $z$ we have
$$
 F(z;\tau)=e^{-\pi i(d-1)z}\prod_{r=0}^{d-1}P(z-z_r;d\tau)
$$
by checking multipliers and zeros. The same formula applies to
$P$ with $z_r=r\tau$.

At a simple zero, $\partial_\tau z_r=-F_{zz}/(4\pi i F_z)$.
Substitute the product, using $P_{zz}(0;d\tau)=0$, and subtract
the corresponding equation for the unperturbed rows. With
$L(z)=\pi\cot(\pi z)$ this yields
$$
 \partial_\tau u_r=-\frac1{2\pi i}
       \sum_{m\ne0}\big[L(m\tau+u_r-u_{r-m})-L(m\tau)\big].       \tag{F}
$$
In detail, each $s\ne r$ contributes the difference of the two
logarithmic derivatives of $P(\cdot;d\tau)$ at
$(r-s)\tau+u_r-u_s$ and $(r-s)\tau$. Inserting the product for
$P$ gives the cotangent differences for $m\equiv r-s\bmod d$.
They are absolutely summable by exponential decay, and multiples
of $d$ give zero.

Put $M=\max_r|\delta_r|$, $\delta_r=u_{r+1}-u_r$. If
$M<Y_0$, subtract (F) for two consecutive indices. The arguments
for a given $m$ differ by at most $2M$, and the segment between
them stays at imaginary height at least $|m|(Y_0-M)$ in magnitude.
There $|L'|\le\pi^2/\sinh^2(\pi |m|(Y_0-M))$. Summing the
geometric bounds gives
$$
   \left|\frac{d}{dt}\delta_r\right|
      \le 16\pi Y_0\frac{x}{(1-x)^3}M,\qquad x=e^{-2\pi(Y_0-M)} .
                                                                    \tag{G}
$$
As long as $M\le.01$, the coefficient of $M$ is at most the
value obtained by setting $M=.01$ and using the lower bound for
$Y_0$ from (E), since the expression decreases in $Y_0$ here.
The following table uses $M(0)\le.00601$ and integrates (G)
by the exponential bound.
$$
\begin{array}{c|ccc}
 |t|\text{ at most} &Y_0\text{ at least}&
       \text{coefficient at most} & M\text{ at most}\\\hline
 .4&.576&.91&.009\\
 .025&.976&.115&.0061\\
 .009&.991&.106&.0061
\end{array}
$$
These bounds continue throughout the indicated intervals since
$M<.01$ prevents collisions of rows. More explicitly, the offsets
are bounded by periodicity and their zero sum, the zeros stay
separated modulo the periods and account for all $d$ zeros, so
each limiting zero is still simple. For $|t|\le.009$ the last
line gives
$$
     |\delta_r(t)-\delta_r(0)|\le .22\epsilon |t|.                \tag{H}
$$

## 5. Strips away from the square

Let $\mathcal R(v)=D |v||v-\operatorname{sgn}\Re v|/
(\sqrt2\Im v)$, as in §5 of the row construction, with either
sign at zero. This is the strip bound divided by $\sqrt\pi$.
For each fixed sign the gradient of its logarithm has norm
at most $1/\Im v$. Indeed $\nabla\log|v|-(0,1/(2\Im v))$
has norm $1/(2\Im v)$, and the same holds for the translated
term. Thus
$$
       \log\mathcal R(\tau+\delta_r)
       \le\log\mathcal R(\tau)+M/(Y_0-M).
$$
For $0\le |t|\le\log\varphi$ the unperturbed bound
$\log\mathcal R(\tau)$ is convex in $|t|$ and independent of the
choice of edge and signs. This is the same triangle between two
squares as in the constants note, or follows from the product
of the three edge lengths. Indeed its squared normalized radius is
$$
 (1+\tfrac45\sinh^2(2t))
       (\cosh(2t)-\tfrac2{\sqrt5}\sinh(2|t|)).
$$
At $|t|=.009,.025,.4$ the logarithms of the normalized radii
are less than $-.0078,-.021,-.06$, respectively.
Thus for $.025\le|t|\le.4$ the increase is at most $.009/.567$,
and for $.009\le|t|\le.025$ it is at most $.0061/.9699$.
In both cases the final logarithm is below $-.001$.

This also covers inactive charts with a minor simplification.
If there is no modulation and $|\Delta|\ge.025$, (B) already
suffices. If $|\Delta|<.025$, the nearest square must have
$|t|\ge.025$ since otherwise $|t_0|<.05$. It also has
$|t|\le(\log\varphi)/2<.4$. Use the unperturbed bound just proved.

## 6. The square neighborhood

Now $|t|\le.009$, $|t_0|\le.05$. Write
$E=\epsilon S_r\chi(t_0)$, $v=\tau+\delta_r=\sigma+iY$ and
$\eta=Y-Y_0$. Equations (E), (H) imply
$$
 \begin{aligned}
 |\sigma-ht-E| &\le 1.7 t^2+.22\epsilon |t|,\\
 |\eta-4a E t_0/h| &\le .22\epsilon |t|,\\
 |\sigma| &\le .023,\qquad .991\le Y,Y_0\le1.009.
 \end{aligned}
$$
For the first bound use $|D^2-1|\le.914|t|$ and
$|\sinh(2t)/(2t)-1|\le .67 t^2$. The derivative of
$\log\mathcal R(v)$ in $|\sigma|$ is at most
$.023/.991^2-.977/(1+1.009^2)<-.45$. At $\sigma=0$
its derivative in $Y$ differs from $1/2$ by at most $.00003$.
Also $|\log D|\le (1/\sqrt5+.009)|t|$ by (E) and
$|(\log D)''|\le2$. Thus the logarithm at $\sigma=0,Y=Y_0$
is $\tfrac12\log\cosh(2\log D)\le.209t^2$.

For $L=\log(W(u)\mathcal R(v)/W_p)$, use (B) and
$|\Delta|\le.059$ to get
$$
 \begin{aligned}
 L&\le .209t^2+\eta/2+.00003|\eta|-.45|\sigma|-.49(t-t_0)^2\\
  &\le -.281t^2-.49t_0^2-.45|\sigma|
      +.55 |t_0| (|\sigma|+1.7t^2+.22\epsilon |t|)\\
  &\hspace{14mm}{}+.1101\epsilon |t|+.0001\epsilon |t_0|.
 \end{aligned}
$$
Here the mixed terms combine to $(2a/h)(ht+E)t_0$.
If $\epsilon\le |t_0|\le.05$ the right side is at most
$-.234t^2-.49t_0^2+.117\epsilon|t|+.0001\epsilon|t_0|$,
which is below $-.02\epsilon^2$ by completing the square.
If $|t_0|\le\epsilon$, we have
$$
 L\le -.278t^2-.49t_0^2-.448|\sigma|
              +.111\epsilon|t|+.0001\epsilon|t_0|.
$$
For $|t|\ge .55\epsilon$ this is below $-.02\epsilon^2$
by the same argument, since the quadratic in $|t|$ is decreasing
there. If $|t|<.55\epsilon$, then $|E|\ge\epsilon$, hence
$$
 |\sigma|\ge\epsilon\left[1-.55|h|
                   -(1.7\cdot.55^2+.22\cdot.55)\epsilon\right]
                      >.014\epsilon .
$$
This again suffices. The resulting factor
$\exp(-.02\epsilon^2)$ implies (A).
