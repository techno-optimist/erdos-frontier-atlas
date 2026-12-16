# A second check using slopes

[slope.py](slope.py) reads the same two tables as [the main checker](edge.py) and sets the two claimed bounds separately. It reconstructs each concave interpolant as the **minimum** of the sixteen extended lines determined by successive knots. It verifies that both interpolants have absolute value at most one and absolute slope at most fourteen.

As in [the edge argument](README.md), concavity between successive parent knots in $X$ reduces the test to seventeen $X$ values. At one of these and one gain $b$, put

$$
 P(t)=f_{1-b}((1-X)t),\qquad e=f_b(X),\qquad
 J(t)=(1-X)t+H(t)P(t)-h(t)e .
$$

On any $[l,r]\subset(0,q]$ the ordinary second derivative away from knots satisfies

$$
 J''=H''P+2H'P'-h''e\le
 B=\frac1{l^2}+\frac2{(1-r)^2}+28\left(\frac1l+\frac1{1-r}\right).
$$

Indeed $H'=-1/t-1/(1-t)$, $H''=1/t^2-1/(1-t)^2$ and $h''=1/(1-t)^2$. At knots of $P$ the first derivative of $J$ can jump only downwards because $P$ is concave and $H$ is nonnegative. Hence $J(t)-Bt^2/2$ is concave on the full interval. Its chord gives

$$
 J(t)\ge\min(J(l),J(r))-\frac{B(r-l)^2}8 .
$$

On the first interval $(0,r]$, use the direct bound $H(r)u-h(r)\max(e,0)$ when $u=\min(P(0),P(r))\ge0$. Otherwise subdivide. Each test covers the whole interval or requires both halves to pass. This checker closes 5,113 intervals for activity one and 2,588 for activity twelve.

## Independent log bounds

Reduce the argument by repeated division by two. For $1\le y\le2$ put $z=1-1/y$, so $0\le z\le1/2$. Then

$$
 \log y=\sum_{k=1}^{48}\frac{z^k}k + R,\qquad
 0\le R\le 2^{-47}<10^{-13}.
$$

Rounding each term down to a multiple of $10^{-13}$ gives a lower bound with error less than $49\cdot10^{-13}<10^{-11}$. The checker includes the same error allowance for each copy of $\log 2$.

## A failure between grid points

An earlier trial at activity twelve used $f_0(0)=0.1543207$ and the $f_1$ values $-0.3686595,-0.5196473$ at knots thirteen and fourteen, numbering from zero. With $X=0$, $b=0$ and $t=0.787815$ the second checker gives $J(t)<-0.0000007$. This invalidates that trial. Only those three entries are needed for the rejection. The tables used for the proof differ from that trial and pass both continuous checks.
