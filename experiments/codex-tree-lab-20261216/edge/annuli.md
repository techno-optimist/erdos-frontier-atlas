# A chord bound for the periodic correction

The four rows of [period.py](period.py) give a little more than the
target in [the periodic argument](period.md). With exactly those rows
and $\lambda=9796/625$, we obtain
$$
                         \mu_\lambda\ge 0.841014\,\alpha
$$
for every forest. The test below also exhibits a point where the same
rows fail at $0.841015$. This upper obstruction concerns the tables only.

Use $q=\lambda/(1+\lambda)$ and all the notation of [period.md](period.md).
By its §§1–3 it suffices to check at each $X=iq/32$ and $b=0,1$ that
$$
 J(t)=x+C_{1-b}(H(t),x)-C_b(h(t),X)\ge 0.841014\,b,
 \qquad x=t(1-X),\qquad 0<t\le q .
$$
The [third checker](annuli.py) reads only the four rows from the earlier
calculation. It rechecks their order, concavity and signs at zero.

## A lower bound between two endpoints

On $[l,r]\subset(0,q]$ put $t=(1-\theta)l+\theta r$.
Write $f=F_b(X),g=G_b(X)$ and use $(A,C),(B,D)$ for the values of
$(F_{1-b}(x),G_{1-b}(x))$ at $l,r$ respectively. Let $dH=H(l)-H(r)$,
$dh=h(r)-h(l)$, $m=(1-r)^{-2}$, $M=\max(l^{-2},m)$ and
$K(u,v)=\max(|v|,|2u-v|)$. Then
$$
\begin{aligned}
 J(t)&\ge \min(J(l),J(r))\\
 &-\frac{(r-l)^2}8\big[mK(f,g)+M\max(K(A,C),K(B,D))\big]\\
 &-\frac{dH}{4}\big[|B-A|+|(D-B)-(C-A)|\big]\\
 &-\epsilon_H\frac{dH}2\max(C-A,D-B)
 -\epsilon_h\frac{dh}2(g-f).
\end{aligned}
$$
Use $\epsilon_H=0$ if $H$ stays between consecutive multiples of
$L_{1-b}$, and $\epsilon_h=0$ if $h$ stays between consecutive
half-integer multiples of $L_b$. Use one whenever unsure.

To see this, bound the incoming $C_{1-b}$ below by interpolating
in $x$ at the two endpoints, keeping $H(t)$ fixed. This uses
concavity in $x$. All coefficient pairs are now fixed. For $u\le v$,
$yu+(v-u)d_j(y)$ has Lipschitz constant at most $K(u,v)$.
Replace each log by its chord. The interpolation error is bounded by
$(r-l)^2/8$ times the largest absolute second derivative. This gives
the first subtraction since $|h''|\le m$ and
$|H''|=|1/t^2-1/(1-t)^2|\le M$.

Next interpolate the costs in the log arguments. The incoming
distance is concave between multiples, and the negative outgoing
distance is concave between half-integer multiples. Otherwise the
1-Lipschitz property bounds the shortfall of either signed distance
from its chord by $2\theta(1-\theta)$ times the argument range.
This gives the final two errors.

For the incoming cost the interpolations in $x$ and $H$ now give
four terms. Their sum minus the single interpolation of the two
matched endpoint costs is
$$
 \theta(1-\theta)\left[
 dH(B-A)+\big(d_{1-b}(H(l))-d_{1-b}(H(r))\big)((D-B)-(C-A))\right].
$$
Its absolute value is bounded by the second subtraction. The
remaining terms are affine interpolations, proving the bound.

On $(0,r]$ take $z=\min(F_{1-b}(0),B)$. When $z\ge0$ use
$J(t)\ge zH(r)-\max(g,0)h(r)$ by concavity and monotonicity
of the logs. If any test fails, require both halves to pass.

## Exact arithmetic and replay

For each log, factor out a power of $4/3$. On $1\le y\le4/3$
sum the first 32 terms of the alternating series for $\log(1+(y-1))$,
rounding each signed term down in units of $10^{-16}$. The remainder
is between zero and $3^{-33}/33<10^{-16}$. Add 33 units of error
per evaluation, including each copy of $\log(4/3)$.

Given an argument in $[u,v]$ and period in $[a,a']$, use the
distance at $u$ with period $a$, allowing absolute error
$$
                v-u+(\lfloor v/a\rfloor+1)(a'-a).
$$
This follows from the 1-Lipschitz bound and the maximum possible
nearest index. To omit a crossing error require the floors of
$u/a'+s$ and $v/a+s$ to agree, with $s=0$ for $H$ and $1/2$ for $h$.

Run `python3 -IB annuli.py`. It closes 1,006 and 836 intervals at
maximum depths 17 and 13 for gains zero and one, respectively.
At $b=1$, $X=20q/32$, $t=\lambda/(\lambda+(1+q)^4)$, both
corrections vanish since $H=4L_0$ and $F_1(X)=G_1(X)$. The checker
bounds $J(t)$ strictly below $0.841015$ there.

Finally [the variance interpolation and rank argument](local.md) §6
give $b_{\rm lc}\ge0.8410141$. Indeed the checker verifies
$$
 0.841014^2\,\frac{15.67367}{16.67367}\frac1q>0.8410141^2
 \quad\text{and}\quad \lambda_5>15.67367>\lambda .
$$
Thus strict log-concavity holds through
$\lfloor0.8410141\alpha\rfloor$ for all sufficiently large forests.
