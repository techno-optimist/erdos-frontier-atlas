# The arithmetic means at very large degrees

This supplies the far-range estimates for [the mean theorem](mixtures.md).
Keep its notation $N=n^{3/2}$, $q=e^{-iu/N}$, $w=N(1-q)$,
$t=m/N$, $y_j=1/(n+j)$, and write
$$
 \kappa_j^*=\kappa_{n,n+j}=\frac{N(n+j)^{n+j-2}e^{-n-j}}{(n+j-1)!},
 \qquad c_j=(\kappa_j^*)^{y_j}.
$$
The index $j$ and the number of shifts are bounded.
Here $n\to\infty$ and $t\to\infty$, at arbitrary relative rates.
The additional scale for the signed means is
$$
                         x=\frac{\log t}{n^2}.
$$

## 1. A transfer estimate with extra precision

For each individual mass we will use
$$
 \frac{m^2}e [q^m](1-A_{n+j})
   =\frac{c_j y_j(1-y_j)}{\Gamma(1+y_j)}
                       t^{y_j}(1+O(1/m))
                  +O(n^{-1}t^{-1/2}).                             \tag{1}
$$
To see this, subtract $(e/N)c_j w^{1-y_j}$ from $A_{n+j}$.
The singular term contributes the displayed main term by the
binomial formula and the gamma ratio
$\Gamma(m-1+y_j)/\Gamma(m+1)=m^{y_j-2}(1+O(1/m))$ uniformly
for small $y_j$.

Call the remainder multiplied by $N/e$ the function $E_j(u)$.
From (1) of the mean theorem,
$$
                 E_j=w^{1-y_j}(B_{n+j}^{y_j}-c_j).
$$
On $0<|u|\le1$, its derivatives of orders $d\le3$ are bounded
by $C n^{-1}|u|^{3/2-d}$. In fact the second factor and derivatives
through order three are $O(1/n)$, the factor itself vanishing at
zero, and $1-y_j>1/2$. Also
$$
                \int_{1\le |u|\le\pi N}|E_j'''(u)|\,du\ll n^{-1}.
$$
For bounded intervals away from zero use the same derivative bounds.
For large $|u|$ the contribution of $(N/e)A_{n+j}$ satisfies this
by replacing the root by $\eta$ as in §2 of [the power theorem](powers.md).
The third derivative of $(N/e)\eta$ is $O(n^{-1}|u|^{-4/3})$
and the error with derivatives is $O(n^{-1}|u| e^{-c|u|^{2/3}})$
by the bounds on $L_{n+j}$ there. For $w^{1-y_j}$ itself, use
$|w|\asymp |u|$ and $|w^{(d)}|\le N^{1-d}$ for $d\ge1$.
The third derivative costs
$O(n^{-1}|u|^{-2}+n^{-1}N^{-1}|u|^{-1}+N^{-2})$ in this range.

Integrate the Fourier integral of $E_j$ by parts twice. For
the second derivative use the absolute bound on $|u|\le1/t$
and integrate by parts once more on its complement. Both estimates,
including the new endpoint terms, give $O(n^{-1}t^{-5/2})$ for
the integral before the coefficient factor $1/(2\pi N)$.
The outer endpoints match by periodicity at integer degree, and
$E_j,E_j'$ extend through zero. This proves (1) after restoring
the scales.

## 2. Signed arithmetic masses

Let $a(1)=1$ and $a(X)=\sum a_j X^j$. If needed shift $n$ to
absorb the first power of $X$ so that $a_0\ne0$. At $x\to x_0$
finite and nonnegative, (1) yields
$$
 \frac{n m^2}{e t^{1/n}}[q^m](1-U_n^{\rm ar}(a))
                          \longrightarrow a(e^{-x_0}).
                                                                  \tag{2}
$$
This also holds at $x\to\infty$ with limiting value $a_0$,
since $t^{y_j-1/n}=\exp(-jx/(1+j/n))$. Thus a negative value of
$a$ on the interval rules out a law for each sufficiently large
$n$. Indeed choose an interior $e^{-x_0}$ with negative value
and $m$ nearest to $N\exp(n^2 x_0)$.

Now suppose $a\ge0$ on $[0,1]$. The signs follow except possibly
when $x\to x_0\in(0,\infty)$ and $a(e^{-x_0})=0$.
Let $2r$ be the multiplicity, and $f(x)=a(e^{-x})$.
Uniformly on a compact interval around $x_0$ the left side of
(2) equals
$$
 \sum_j a_j e^{-jx}
 \frac{c_j(1-y_j)}{(1+j/n)\Gamma(1+y_j)}
   \exp\left(\frac{j^2x}{n+j}\right)
       +O(e^{-c n^2})                                             \tag{3}
$$
by (1). The expansion of the multiplier after $e^{-jx}$ through
order $r$ in $1/n$ has coefficient at order $l$ a polynomial in
$j$ of degree at most $2l$, with leading term $x^l j^{2l}/l!$.
Indeed Stirling gives
$$
 \log\kappa_j^*=-\tfrac12\log(2\pi)-\tfrac32\log(1+j/n)
     +\sum_{v=1}^r d_v(n+j)^{-v}+O(n^{-r-1})
$$
with fixed constants. In the prefactor before the exponential
each order $l$ has degree at most $l$ and the constant term is 1.
In the exponent the degree at order $l\ge1$ is at most $l+1$,
reaching $2l$ only at $l=1$. The remainder after expansion is
uniformly $O(n^{-r-1})$ since only finitely many $j$ are used.

Summing over $j$, the top-degree contributions are
$$
                \sum_{l=0}^r\frac{x^l}{n^l l!} f^{(2l)}(x).
$$
These are nonnegative near $x_0$ and together bounded below by
a positive constant times $\delta^{2r}$ with
$\delta=|x-x_0|+n^{-1/2}$. This follows from the positive first
nonzero Taylor term of $f$, using just $l=0,r$ for the lower bound.
Every lower-degree contribution is $O(\delta^{2r+1})$, since
$n^{-l} f^{(d)}(x)=O(\delta^{2l+2r-d})$ for $d<2l\le2r$.
This proves strict positivity also at all such sequences of zeros.

## 3. Signed arithmetic tails

Suppose $h(X)=\sum h_j X^j=(1-X)^k g(X)$, $k\ge1$, and $g>0$
on $[0,1]$. We prove
$$
         \sum_j h_j [q^m]\frac{A_{n+j}}{1-q}>0
                         \qquad(n,t\to\infty).                    \tag{4}
$$
The order $k$ here is any fixed positive integer.
We will need the cancellation-preserving remainder
$$
 \frac{m}{e}\sum_j h_j [q^m]\frac{A_{n+j}}{1-q}
   =\sum_j h_j C_j y_j t^{y_j}+O(n^{-k-1} t^{-1/2}),
 \quad
 C_j=c_j\,\frac{\Gamma(m+y_j)}
                  {m^{y_j-1}\Gamma(m+1)\Gamma(1+y_j)}.             \tag{5}
$$
We retain the exact gamma ratio in this equation.

Subtract $e c_j w^{-y_j}$ from each tail function. Its
coefficients give exactly the leading terms of (5).
After division by $e$, the remaining combination on the circle is
$$
           E=\sum_j h_j w^{-y_j}(B_{n+j}^{y_j}-c_j).
$$
Write $D$ for unit alternating difference in $j$.
We give details of the needed difference bounds to account for
very slow growth of $t$.

On $|u|\le1$ put $X_j=y_j\log B_{n+j}$. The difference bounds
of §2 in [the product argument](convex.md) and
$D^l y_j=O(n^{-l-1})$ give
$D^l X_j=O(n^{-l-1})$ with derivatives through order two, for
$l\le k$. Thus $D^l(e^{X_j}-c_j)=O(n^{-l-1})$ with these
derivatives, including $l=0$, by expanding the exponential and
distributing the differences as in (3) of the mean proof. The
undifferentiated bound gains a factor $|u|$ by vanishing at zero.
For $w^{-y_j}$ the corresponding bounds at orders $l,d$ in
difference and derivative are
$$
        O\left(n^{-l}|u|^{-d-C/n}(1+|\log|u||)^{l+2}\right).
$$
For example differentiate $\exp(-y_j\log w)$ first in a real
shift variable $j$, then in $u$, and integrate each shift
derivative over a unit interval. Here derivatives of $\log w$
in $u$ of orders $d\ge1$ are $O_d(|u|^{-d})$. Applying
$D^k$ to the product and absorbing the fixed logarithmic powers
now gives
$$
           |E^{(d)}(u)|\ll n^{-k-1}|u|^{1/2-d}
                         \quad(0<|u|\le1,\quad d=0,1,2).
$$

On $1\le|u|\le\pi N$ the original sum of tail functions has
second derivative with integral norm $O(n^{-k-1})$.
Indeed factor out $\eta/(1-q)$, which has bounded derivatives
in $u$ of orders up to two there by the graph estimate.
The remaining order $k$ differences of $\exp(y_j L_{n+j})$
and their first two derivatives are $O(n^{-k-1}e^{-c|u|^{2/3}})$
by the bounds in §2 of the mean proof. For the subtracted part,
the second derivative of $w^{-y_j}$ has differences of order $l$
bounded by
$$
 C_l n^{-l-1}|u|^{-2}(1+\log |u|)^{l+2}.
$$
Use the real shift derivatives as above and the fact that a
positive number of $u$ derivatives always supplies at least one
factor $y_j$, whose shift derivatives of order $a$ are
$O(n^{-a-1})$. Also $c_j=1+O(n^{-1})$,
$D^l c_j=O(n^{-l-1})$ for $l\ge1$ from the inner bounds.
Thus the second derivative of the combined remainder has integral
norm $O(n^{-k-1})$ on the outer interval.

Integrate once by parts and split the resulting first derivative
at $|u|=1/t$, integrating by parts again on the complement.
As for (1), this bounds the Fourier integral by
$O(n^{-k-1}t^{-3/2})$, proving (5).

To analyze (5) note that $C_j=1+O(n^{-1})$ and
$D^l C_j=O(n^{-l-1})$ for every fixed $l\ge1$.
Indeed $\Gamma(m+z)/(m^{z-1}\Gamma(m+1)\Gamma(1+z))$ equals
one at $z=0$ and is uniformly bounded on $|z|\le1/2$ by Stirling,
hence has uniformly bounded derivatives near zero. Use real
shift differentiation at $z=y_j$ and the bounds on $c_j$.
If $x$ tends to any limit in $(0,\infty]$, divide (5) by
$t^{1/n}/n$. The limit is $h(e^{-x})>0$ evaluated at that limit,
as in (2).

Finally suppose $x\to0$. Let $z=\log t$ and $F(v)=v^{-1}e^{z/v}$.
For fixed $l\ge0$ one has
$$
 (-1)^l F^{(l)}(v)=e^{z/v} v^{-l-1}p_l(z/v),\qquad
 p_{l+1}(y)=(l+1+y)p_l(y)+y p_l'(y),\qquad p_0=1.
$$
All coefficients through degree $l$ are positive, so on bounded
shifts from $n$ the expression is comparable to
$F(n)(n^{-1}+x)^l$ and its ratio to the value at $n$ tends
to one. Here $z/n^2=x\to0$ controls the exponential.
Integrating over unit intervals gives the same equivalent
$(-1)^l F^{(l)}(n)$ for $D^l F(n+j)$.
When taking $D^k$ of $C_j F(n+j)$, the terms with $l\ge1$
differences on $C_j$ therefore have relative size
$O(n^{-l-1}(n^{-1}+x)^{-l})=O(1/n)$.
The main sum in (5) is consequently asymptotic to
$g(1)(-1)^k F^{(k)}(n)\gg n^{-k-1}$, proving (4).
