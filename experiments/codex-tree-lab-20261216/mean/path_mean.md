# Which path minimizes the normalized mean?

For each activity $\lambda>0$, weight an independent set $I$ by $\lambda^{|I|}$. Divide the resulting mean size $\mu_\lambda$ by the independence number. We minimize this ratio on all finite nonempty forests of maximum degree at most two. This complements the [high-activity comparison](slots.md) at higher degrees.

Write $P_n$ for the path on $n$ vertices. Use the unique $x\in(0,1)$ with $\lambda=x/(1-x)^2$. Define $x_1=0$, and for $m\ge2$ let $x_m$ be the unique root in $(0,1)$ of
$$
 x-Bx^{2m-1}-(B-1)x^{2m}
     +(B-1)x^{2m+1}+Bx^{2m+2}-x^{4m}=0,
 \qquad B=m(2m-1).
$$
Put $\lambda_m=x_m/(1-x_m)^2$.

**Result.** The transitions $0=\lambda_1<\lambda_2=1<\lambda_3<\cdots$ tend to infinity. For $\lambda_m<\lambda<\lambda_{m+1}$ the unique minimizing path is $P_{2m-1}$. At $\lambda_m$, $m\ge2$, exactly $P_{2m-3}$ and $P_{2m-1}$ tie. Minimizing forests are arbitrary nonempty disjoint unions of minimizing paths.

An order bound simply truncates the list of candidate paths. For example, among paths of at most $2m$ vertices or at most $2m-1$ vertices, $P_{2m-1}$ is the unique winner for every $\lambda>\lambda_m$.

## The secant slopes

The independence polynomial $Z_n$ of $P_n$ satisfies $Z_0=1$, $Z_1=1+\lambda$ and $Z_n=Z_{n-1}+\lambda Z_{n-2}$. Its logarithmic derivative $\lambda\,d\log Z_n/d\lambda$ is the mean. The ratios $V_n=Z_n/Z_{n-1}$ satisfy $V_n=1+\lambda/V_{n-1}$ for $n\ge2$. Their logarithmic derivatives $d_n$ in $\log\lambda$ obey
$$
 d_1=\frac\lambda{1+\lambda},\qquad
 d_n=(1-1/V_n)(1-d_{n-1}),
$$
so $0<d_n<1$. Thus $P_{2m}$ has larger mean than $P_{2m-1}$ at the same independence number $m$.

Put
$$
 \rho=\frac{x}{1+x},\qquad d=\frac{1-x}{1+x}=\frac1{\sqrt{1+4\lambda}},
 \qquad F(t)=\frac{t x^t}{1+x^t}.
$$
The closed form
$$
 Z_n=\frac{1-(-x)^{n+2}}{(1+x)(1-x)^{n+1}}
$$
follows by substitution. Using $\lambda\,d/d\lambda=d\,x\,d/dx$ gives
$$
 M_m:=\frac{\mu_\lambda(P_{2m-1})}{m}
       =2\rho+\frac d m\big(F(2m+1)-F(1)\big).
$$
Thus we compare secant slopes of $F$ from $1$ to successive odd integers.

Let $a=-\log x$ and $q=(1+e^{at})^{-1}$. Then
$$
 F''(t)=a q(1-q)\big(at\tanh(at/2)-2\big).
$$
The bracket increases strictly for $t>0$. For $t>1$ the derivative of the secant slope has the sign of
$$
 J(t)=(t-1)F'(t)-F(t)+F(1).
$$
Here $J(1)=0$, $J'(t)=(t-1)F''(t)$ and $J(\infty)=F(1)>0$. Thus the slope is either strictly increasing, or strictly decreasing and then strictly increasing. A tie between successive samples can occur only across the minimum, with all other samples strictly larger.

## Each tie occurs once

For $m\ge2$, $M_m-M_{m-1}$ has the sign of
$$
 L_m(x)=(m-1)F(2m+1)-mF(2m-1)+F(1).
$$
Clearing the three positive denominators gives the displayed polynomial. Its coefficients have three sign changes. The function is positive near zero, has $L_m(1)=0$, and $L_m'(1)=m(m-1)>0$. It therefore has a root below one, and since $L_m(1/x)=-L_m(x)$ a corresponding root above one. Descartes' rule of signs permits no other positive roots. Directly comparing $P_1$ and $P_3$ gives $\lambda_2=1$.

At a tie $x=x_m$, $M_{m+1}>M_m$, so $x_m<x_{m+1}$. Their limit is one, since otherwise a fixed larger $x<1$ would give a strictly decreasing sequence of samples, contradicting eventual increase. This proves the path claim. Independence numbers and means both add on disjoint unions, which gives the forest claim.

## The scale of the transitions

With natural logarithms,
$$
                 \frac{2m}{\sqrt{\lambda_m}}
             =\log(4m)+\log\log(4m)+o(1).
$$
Indeed, at a tie there exists $t\in(2m-1,2m+1)$ with $J(t)=0$. Use $x=x_m$, put $u=at$ and rewrite this as
$$
                \rho=q+(t-1)u q(1-q).
$$
At the secant minimum $F''(t)>0$, so $u>2$. Bounded $u$ along a subsequence would force the right side to diverge. Thus $u\to\infty$ and $tu e^{-u}\to1/2$. It follows that $u=\log(2t)+\log u+o(1)$, first giving $u\sim\log(2t)$ and then the two terms above. The replacement of $u$ by $2m/\sqrt{\lambda_m}$ costs $O(a+ma^3)=o(1)$ since $\lambda_m^{-1/2}=2\sinh(a/2)$.

For the minimum over all finite paths, let $m$ be any minimizing index. As $\lambda\to\infty$, bracketing by the two successive transitions gives $m\sim\sqrt\lambda\log\lambda/4$. It also gives $a(2m+1)=\log(4m)+\log\log(4m)+o(1)$, hence $F(2m+1)=o(1)$. The mean formula yields
$$
  \min_{n\ge1}\frac{\mu_\lambda(P_n)}{\lceil n/2\rceil}
  =1-\frac1{\sqrt{1+4\lambda}}
       -\frac{1+o(1)}{\lambda\log\lambda}.
$$
Thus the finite minimum stays strictly below the infinite-path limit. For every fixed positive activity this strict inequality already follows by taking $m$ large enough that $F(2m+1)<F(1)$.

Run `python3 -IB slots.py` to [check](slots.py) the recurrence against the secant and polynomial identities at 55 rational samples through order 50. The last check brackets the first 24 positive ties by direct comparison of the recurring polynomials and verifies strict ordering of their brackets.
