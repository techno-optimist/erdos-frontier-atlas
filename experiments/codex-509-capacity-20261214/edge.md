# Comparing with a diameter through the endpoint

This handles $s>0.96$, $z>0.20$ in the [two-contact proof](twin.md)
at $c=Rx/2$. When $s=1$ and $z=1/2$ the desired inequality is an equality.

Write $m=Rx/2=z(1+s)$, $v=y/x$. Here
$$
    39/100\le m\le1,\qquad 0\le v\le21/1000.
$$
Compare $I$ of (2) there with $I_*$, formed by setting $y=0$ while
**holding $x,R,c$ fixed**. Thus the second contact is at 1. In $U$
replace $B$ by $h^2$ and $(x-y)^2$ by $x^2$. Replace the radial term
$1/[h(h+2)]$ by $1/[h(h+x)]$. This gives $I_*\le0$ by the through-1
case in Section 3 of [the ray test](endpoint.md), since $|1-a|=Rx$
and one can take $|a|=1$. At $v=0$ this suffices.

Assume $v>0$. Set $u=h/y$, $F^2=1+2mvu+v^2u^2$,
$G^2=1+2mvu+u^2$ and $H=1+vu$, using positive square roots.
After subtraction,
$$
 \frac{x(I-I_*)}{\sqrt{2y}}=\int_0^\infty
 \frac{\sqrt{1+mvu}}{\sqrt u}
 \left[
 \frac{u/G-1}{2F}
 +\frac{(2-v)u-(2m+vu)(1+2mvu)}{4F^2G^2}
 +\frac v{H(H+v)}
 \right]du .
$$
Indeed $A=x^2F^2$ and $B=y^2G^2$. In the rational part of $U$
the $1/(4A)$ terms cancel, and
$(F^2-1)/u=v(2m+vu)$ gives the displayed numerator.

The positive last term contributes at most $2\sqrt v$, since
$\sqrt{1+mvu}\le\sqrt H$ and $\int_0^\infty
 u^{-1/2}(1+vu)^{-3/2}\,du=2/\sqrt v$.

## A rational upper sum

Set $p=t^2$, $q=(1-t)^2$, $u=p/q$ for $0<t<1$. Write
$g=qG=\sqrt{p^2+q^2+2mvpq}$, $W=\sqrt{1+mvu}/F$. Then
$du/\sqrt u=2\,dt/q$. Rationalizing $u/G-1$ and dropping the
nonpositive term $-2mv^2p^2/q$ in the other numerator gives
the following upper integrand for the first two terms with respect
to $dt$,
$$
 -W\,\frac{q+2mvp}{g(g+p)}
  +\frac WF\,\frac{(2-(2+4m^2)v)p-2mq}{2g^2}.
$$
For the multipliers use
$$
 W\ge\frac q{q+vp},\qquad
 \left(\frac q{q+vp}\right)^2\le\frac WF
 \le\left(\frac q{q+mvp}\right)^{3/2},
$$
which follow from $1+mvu\le F\le H$.

The check [edge.py](edge.py) uses 21 equal intervals in $v$ and
256 in $t$, keeping the whole range of $m$. In each rectangle
use ordinary endpoint bounds for $p,q,g$. Bound the second numerator
above term by term. If positive, use the upper bound on $W/F$ and
a lower bound on $g^2$. Otherwise use the opposite choices. All
square roots that require rounding are bounded above on the grid
$10^{-8}$ by integer square root plus one grid step. Each rectangle
upper value is rounded up on the same grid. Even after adding
$2\sqrt v$ at the right endpoint of each $v$ interval the resulting
upper sum is less than $-0.018$. This proves $I<I_*$ in the stated
range with $v>0$.
