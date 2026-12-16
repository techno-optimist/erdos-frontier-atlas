# Counting whole contributions on an edge

**Proposed bound.** Give each independent set $I$ of a forest probability proportional to $\lambda^{|I|}$. At the rational activity $\lambda=15.6736=9796/625$ its expected size satisfies
$$
                         \mu_\lambda\ge 0.841\,\alpha ,
$$
where $\alpha$ is the independence number. This holds at every order and with no restriction on degrees.

Consequently every sufficiently large forest has strictly log-concave independent-set counts at every integer rank from one through $\lfloor0.841\alpha\rfloor$. Indeed $\lambda<\lambda_5$ by [the threshold calculation](window.md). The [low-rank argument](small.md) covers all ranks through $0.8385\alpha$. Each additional rank is a mean at some activity in $[1/4,15.6736]$, since $\mu_{1/4}\le n/5\le 2\alpha/5$ and the mean varies continuously. The [subcritical argument](cutoff.md) gives the [strict inequality at integral means](martingale.md) uniformly on this compact interval. The [local limit at equality](local.md) gives a further window above the critical mean.

## 1. Why use a period?

Root each component and keep the notation of the [first edge inequality](README.md). Write $t_v$ for the probability of occupying $v$ in its descendant subtree, $x_v$ for its probability in the whole forest, $X_v$ for the occupation probability of its parent (zero at a root), and $q=\lambda/(1+\lambda)$. Put
$$
     h(t)=-\log(1-t),\qquad H(t)=\log\frac{\lambda(1-t)}{t}.
$$
Then $0<t_v\le q$, $x_v=t_v(1-X_v)$ and $H(t_v)=\sum_w h(t_w)$, summing over children. Let $b_v\in\{0,1\}$ be the gain in independence number from allowing $v$ in its subtree. It equals one precisely when every child has gain zero, and $\alpha=\sum_v b_v$.

A leaf has gain one and contributes $L_1=\log(1+\lambda)$ to the sum at its parent. A vertex whose only child is a leaf has gain zero, occupation odds $q$ and contribution $L_0=\log(1+q)$. Thus an entire group of children of either one of these types contributes an **integer multiple** of its corresponding $L_b$.

To use this fact even among arbitrary children, put
$$
     d_b(y)=\min_{j\in\mathbb Z}|y-jL_b|.
$$
For $y\ge0$ we have $0\le d_b(y)\le y$. Also $d_b(y+z)\le d_b(y)+d_b(z)$ by adding the nearest multiples. This lets us pass a correction from individual child contributions to their sum.

## 2. An inequality with four short tables

Use four concave functions $F_0,G_0,F_1,G_1$ on $[0,q]$, nonnegative at zero and ordered
$$
                   G_0\ge F_0\ge G_1\ge F_1 .
$$
They are the piecewise linear interpolants of the four rows of [period.py](period.py), in the listed order $F_0,G_0,F_1,G_1$, divided by $10^7$ at knots $X_i=iq/32$ for $0\le i\le32$. For $y\ge0$ set
$$
 C_b(y,X)=yF_b(X)+d_b(y)(G_b(X)-F_b(X)).
$$
Thus $C_0(y,X)\ge C_1(y,X)$, and $C_b$ is subadditive in $y$ and concave in $X$. The latter follows from writing it as $(y-d_b(y))F_b(X)+d_b(y)G_b(X)$.

The finite verification below establishes, for $0<t\le q$, $0\le X\le q$, $b=0,1$ and $x=t(1-X)$,
$$
    x+C_{1-b}(H(t),x)-C_b(h(t),X)\ge 0.841\,b .             \tag{1}
$$
Apply (1) at each vertex. If $b_v=1$ all children have gain zero. If $b_v=0$ any child contributes at least the value with gain one. Consequently
$$
 \sum_w C_{b_w}(h(t_w),x_v)
 \ge \sum_w C_{1-b_v}(h(t_w),x_v)
 \ge C_{1-b_v}(H(t_v),x_v).
$$
The sum here is zero for a leaf. Substituting the larger quantity in (1) and summing over vertices cancels the contributions on each edge. At a root the remaining term subtracted is nonnegative. This proves the mean bound.

## 3. Verifying a continuum of arguments

Both checkers verify the second differences, ordering and signs at zero of the four rows. For fixed $t,b$, the left side of (1) is concave on each interval between successive $X_i$. Indeed its first and last terms are affine there, while the middle term is concave in $x=t(1-X)$. Thus it suffices to verify (1) at the 33 knots in $X$.

Both proofs partition the range of $t$ by bisection starting from $[0,q]$, omitting zero. Use $[l,r]$ for a current interval. Since $h$ is increasing and $H$ decreasing, endpoint log bounds enclose their entire ranges. We describe the two methods of estimating the costs on these ranges. In each, $x\ge l(1-X)$ supplies the first term of (1). If the lower bound in (1) is insufficient, both halves must pass. Exceeding the depth cap is a failure.

**First method.** Suppose $u\le y\le v$ and $a\le L_b\le A$ with $a>0$. Set $j=\lfloor u/A\rfloor$. Then
$$
 \max(0,\min(u-jA,(j+1)a-v))\le d_b(y)
 \le \min_{k=j,j+1}\max(v-ka,kA-u).
$$
For the lower bound separate indices up to $j$ from those at least $j+1$. For the upper bound either displayed multiple suffices.

For the incoming term $C_{1-b}(H,x)$ take the smaller endpoint value $z$ of $F_{1-b}(x)$ and the smaller endpoint value $w$ of $G_{1-b}(x)$. Both are lower bounds by concavity, and $w\ge z$. Thus the incoming term is at least $Hz+d_{1-b}(H)(w-z)$. Use the lower endpoint of $H$ when $z\ge0$ and the upper endpoint otherwise. Use the distance lower bound for the second term. When $l=0$ accept only with $z\ge0$ and use zero for the distance lower bound. For the outgoing term $C_b(h,X)$ the two coefficients are fixed. Bound $hF_b(X)$ above according to the sign of $F_b(X)$ and use the upper distance bound for the correction.

**Second method.** For a fixed pair of coefficients $f\le g$ the function $yf+d_b(y)(g-f)$ has slopes between $2f-g$ and $g$, since distance is 1-Lipschitz. Bound it at the left endpoint $u$ of the range $[u,v]$ and then add $(v-u)\min(0,2f-g)$ for a lower bound or $(v-u)\max(0,g)$ for an upper bound. At $u$, replacing the period by $a$ changes the distance by at most
$$
                  (\lfloor u/a\rfloor+1)(A-a).
$$
Indeed a nearest multiple for either period has index at most $\lfloor u/a\rfloor+1$, and one can use the same index as a candidate for the other period.

For fixed $H$, concavity in $x$ lets us take the smaller of the lower bounds at the two endpoint arguments $x=l(1-X),r(1-X)$. When $l=0$ use only $Hz$ as in the first method, requiring $z\ge0$. The outgoing term uses the upper slope bound with fixed coefficients.

## 4. Replay and scope

Run with Python 3.9 or later from this directory.

~~~sh
python3 -IB period.py
python3 -IB period_alt.py
~~~

[period.py](period.py) uses the [first logarithm enclosure](README.md) from [edge.py](edge.py) and closes 48,732 intervals with maximum depth 19. It also checks that the larger target $0.85$ fails for this table. A witness is $b=1$, $X=12q/32$, $t=q$, where $H=0$ and $d_1(h)=0$.

[period_alt.py](period_alt.py) reads the same four rows and uses the [other log expansion](slope.md) from [slope.py](slope.py). It closes 21,565 intervals for gain zero and 27,422 for gain one. Both replays use integers and rationals only.

The rows were found by numerical linear optimization with further constraints added at candidate low values. Only the continuous bounds verified above are used in the argument. These calculations do not establish that the constant is optimal.
