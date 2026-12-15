# Exact moments and a small graph arc for every $n\ge80$

Use the labelled connected graph polynomial $C_n$, the tree activity polynomial $T_n(q)=C_n(q-1)/(q-1)^{n-1}$, and $Y_n=X/n^{3/2}$ of the reliability argument. Thus $T_n(q)/n^{n-2}=\mathbb E q^X$. Write $\mu=\mathbb E Y_n$ and $\sigma^2=\operatorname{Var}Y_n$.

## Two exact moments

Put $R_p=(n)_p/n^p$ with falling factorial, $Q=\sum_{p=1}^n R_p$ and $S_j=\sum_{p=1}^n p^jR_p$. For $n\ge2$,
$$
 \mu=\frac{Q-2+1/n}{2\sqrt n},\qquad
 \sigma^2=\frac5{12}-\frac{(Q+1/3)^2}{4n}
          +\frac1{36n}-\frac{n-1}{12n^3}.
 \tag{1}
$$
Indeed $pR_p=n(R_p-R_{p+1})$ telescopes to $S_1=n$, $S_2=nQ$, $S_3=n(2n-Q)$. The unicyclic generating function of the reliability argument gives $\mathbb E X=(n/2)\sum_{p\ge3}R_p$. Its bicyclic generating function simplifies to
$$
 B(T)=\frac{T^4(6-T)}{24(1-T)^3},
 \qquad [T^p]B(T)=\frac{(p-3)(5p-8)}{48}\quad(p\ge3).
$$
The same Lagrange inversion formula now gives
$$
 \mathbb E[X(X-1)]
 =\frac n{24}(5S_3-23S_2+24S_1-6+4R_2).
$$
The last two terms remove the spurious contributions at $p=1,2$ in the polynomial sum. Substituting and taking the variance proves (1).

We have the elementary bounds
$$
 \sqrt{\frac{\pi n}{2}}-\frac13 \le Q\le\sqrt{\frac{\pi n}{2}}.
 \tag{2}
$$
Indeed, by the finite binomial expansion followed by the increasing substitution $s=\sqrt{2(x-\log(1+x))}$,
$$
 Q=n\int_0^\infty e^{-nx}(1+x)^{n-1}\,dx
   =n\int_0^\infty e^{-ns^2/2}\frac{s}{x}\,ds .
$$
Here $1-s/3\le s/x\le1$. The upper bound follows by integrating $2x/(1+x)\le 2x$ from 0. For the lower bound note that
$$
 \frac{d}{dx}\left(s^2-\frac{9x^2}{(3+x)^2}\right)
 =\frac{2x^3(9+x)}{(1+x)(3+x)^3}\ge0.
$$
Thus $s\ge3x/(3+x)$, as required. Integrating gives (2).

Consequently for $n\ge80$ we have $\sigma^2<0.0244$ and
$0.626<\mu+7/(6\sqrt n)<0.647$. In particular
$$
 0.60<\mu+1/\sqrt n=\frac{Q+1/n}{2\sqrt n}<0.63,\qquad
 \sigma^2\le \frac5{12}-\frac\pi8+\frac1{36n}<0.0244.
 \tag{3}
$$

## Controlling the argument

Suppose $n\ge80$, $q=e^{-ih^3}$ and $0<x=nh^2\le4$. Then $h\le2/\sqrt n<1/4<13/32$. Write $s$ for the scaled least-zero parameter in the small-arc derivative certificate, so
$$
 u=-ih^3 e^{1+ih^3/2} z_1=e^{h^2s},
 \qquad 1.5<\Im s<1.65 .
$$
The centered characteristic function estimate
$$
 \left|e^{i\mu x^{3/2}}\,\frac{T_n(q)}{n^{n-2}}-1\right|
 \le \tfrac12 x^3\sigma^2\le32\cdot0.0244<\sin 1
$$
follows from $|e^{iy}-1-iy|\le y^2/2$ for real $y$. Thus $T_n$ is nonzero, and its argument has representative $-\mu x^{3/2}+\delta$ with $|\delta|<1$.

Since $q-1=-2i e^{-ih^3/2}\sin(h^3/2)$, we have $(q-1)z_1=2q u\sin(h^3/2)/(e h^3)$. Also $-1/(q-1)$ has argument $-\pi/2+h^3/2$. Thus the quantity
$$
 -\frac{z_1(q)^n C_n(q-1)}{(n-1)!}
$$
has argument represented by
$$
 x\Im s-(\mu+1/\sqrt n)x^{3/2}-\frac{\pi}{2}+\frac{h^3}{2}+\delta.
$$
The lower bound is $-\pi/2-1$, since $1.5-0.63\sqrt{x}>0$. For the upper bound maximize $1.65x-0.60 x^{3/2}$ at $x=(11/6)^2$, where its value is less than 1.85. Thus the argument is less than
$1.85-\pi/2+1/128+1<1.3$. This gives the slit-plane condition on both small arcs by conjugation.

For fixed $n$, near 1 in the closed disk the normalized quantity above is asymptotic to $e^{-n}n^{n-2}/((n-1)!(1-q))$. Thus it also avoids the closed negative real axis in a sufficiently small punctured neighborhood of 1. This permits a winding argument on a slightly smaller circle once the complementary arcs have been treated.

## Optional sharper bound for the mean

In the integral for $Q$, let $r(s)=s/x$. Then $s r'=r(1-r^2-sr)$ and $r\to1$ at zero. For $g=1-s/3+s^2/12$,
$$
 sg'-g(1-g^2-sg)=s^3(s^3-12s+128)/1728>0\quad(s>0).
$$
Since $g\ge2/3$, the function $y(1-y^2-sy)$ decreases in $y\ge g$. Thus $r-g$ is strictly decreasing wherever it is positive, impossible since it starts at zero. Integrating $r\le g$ gives $Q\le\sqrt{\pi n/2}(1+1/(12n))-1/3$, so $\mu+7/(6\sqrt n)<0.6281$ for $n\ge80$.
