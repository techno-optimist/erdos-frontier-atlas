# The first switch, the last switch and the stars in between

Research draft for review · 16 December 2026 · [Finite mean experiment](README.md)

Give every independent set of size $j$ weight $\lambda^j$ and let $\mu$ be its expected size. Write $\alpha$ for the largest possible size. Minimize $\mu/\alpha$ over nonempty trees on at most $N$ vertices. The same value works for nonempty forests since the normalized means average with weights $\alpha$. The uniqueness claims below refer to trees, up to isomorphism.

We will use
$$
 s=\frac1{1+\lambda},\qquad q=1-s,\qquad a=1+q.
$$

**First switch.** Allow any maximum degree up to $\Delta$ and let $D=\min(\Delta,N-1)\ge2$. The singleton minimizes exactly through $\lambda=1/(D-1)$. The only other minimizer at that point is the star of degree $D$.

**Last switch.** Drop the degree restriction. Take either $N=2r+1$ or $N=2r+2$, with $r\ge5$. Write $T_t$ for a star of degree $t$ with each edge subdivided once. The final switch is from $T_{r-1}$ to $T_r$, at
$$
           \lambda_r=1/s_r-1\sim 2^r/r .
$$
The number $s_r$ is the unique root of (4) below in $(0,r/2^r)$. Just these two trees tie there. We also identify a whole range of earlier switches. For example, as $r\to\infty$ every step from $T_{t-1}$ to $T_t$ with $r/2+2\log_2 r\le t\le r$ occurs in order. This leaves the lower-activity part of the problem open in general. The [finite calculation](README.md) includes a full list through $N=20$.

## 1. At the singleton

Fix a maximum independent set $S$ and write $O$ for the other vertices. Each vertex of $S$ is occupied with probability $q$ times the probability that all its neighbors are vacant. By a union bound,
$$
 \mu\ge q\alpha+\sum_{v\in O}(1-q\,d_S(v))\Pr(v\text{ occupied}),
$$
where $d_S(v)$ counts neighbors in $S$. This proves strictness below the first switch for every nonsingleton. At equality each $v\in O$ must have $D$ neighbors in $S$, hence none in $O$. No two vertices of $O$ can share a neighbor, since they could be occupied together, making the union bound strict. Connectedness leaves just the star or singleton. The bound is exact on that star at all activities, so it beats the singleton once $qD>1$.

## 2. A loss variable for large activity

Condition on the set $U$ occupied in $O$. For any independent $U\subseteq O$, put $k=|U|$ and $d=|N_S(U)|-k$. We have $d\ge0$ by maximal size of $S$. Summing over the free vertices of $S$ and dividing the partition function by $(1+\lambda)^\alpha$ gives weights $q^k s^d$ on $U$. The conditional mean equals $k+q(\alpha-k-d)$. Thus
$$
               q\alpha-\mu=E(qd-sk).                         \tag{1}
$$
The empty $U$ has $k=d=0$. For $T_t$ take $S$ to consist of the center and the $t$ leaves. All nonempty subsets of $O$ have $d=1$. Write $B_t$ for (1) in this case. The binomial theorem gives
$$
 B_t=\frac{s q(a^t-1)-s^2tq a^{t-1}}{q+s a^t}
     =q\left(1-\frac{1+s^2t a^{t-1}}{q+s a^t}\right).        \tag{2}
$$
In particular $B_0=0$.

**Comparison lemma.** If $0<s$ and
$$
                 s(r+3)+s^2(r+4)2^{r-1}<1,                      \tag{3}
$$
the minimum over the stated tree class is $q-\max_{1\le t\le r} B_t/(t+1)$. Every minimizing tree is one of the $T_t$ achieving that maximum.

For $0\le t\le r$ condition (3) implies $q-s(t+2)>B_t$. Indeed by (2) the desired inequality is
$$
 q(1-s(t+2)) > s^2a^{t-1}(t+4-2s).
$$
The left side is at least $1-s(r+3)$ and the right side at most $s^2(r+4)2^{r-1}$. For $t\ge1$ we also have $B_t>0$, since each nonempty term in (1) on $T_t$ is positive.

Fix $B=B_t$. For $1\le k\le t+1$ consider
$$
                h_k(d)=(qd-sk-B)s^d .
$$
Its value at 1 is positive, its value at 0 negative, and for $d\ge1$
$$
          h_k(d)-h_k(d+1)=s^d q(qd-sk-B-s)>0.
$$
This is the useful feature of subtracting a candidate mean before comparing individual weights.

Suppose first $|O|=t<\alpha$. Then $t\le r$. For $t\ge1$, sum $q^k h_k(d)$ over independent $U$. Replacing every nonempty subset's contribution by $q^k h_k(1)$, including omitted subsets of weight zero, can only increase the sum. The new sum is zero by the definition of $B_t$. Hence $q\alpha-\mu\le B_t$ and $(q\alpha-\mu)/\alpha\le B_t/(t+1)$. For equality we need $\alpha=t+1$, all subsets independent and every nonempty $U$ to have $d=1$. Each vertex of $O$ has two neighbors in $S$, and these pairs meet one another in exactly one vertex. They are the edges of a tree on $S$ obtained by suppressing $O$. Pairwise intersecting edges in a tree form a star. This gives $T_t$. For $t=0$ we just have the singleton.

In the remaining case $|O|=\alpha=t+1$, with $0\le t\le r$. There cannot be more outside vertices since trees are bipartite. Both color classes have size $\alpha$, so take them for $S,O$. The outside class contains a leaf by the degree sum. Thus the subsets with $d=0$ include the empty set and that leaf, with total weight $W=\sum_{d=0}q^k\ge1+q=a$. Use $h_k(1)$ for every subset, then give back the exact correction $-q(B+s+sk)$ on those with $d=0$. This bounds the sum of $q^k h_k(d)$ from above by
$$
 s(q-B)a^{t+1}-s^2(t+1)q a^t-q(B+s)W .
$$
But $s(q-B)a^t-s^2tq a^{t-1}-q(B+s)=0$ by (2). Subtracting $a$ times this zero bounds the display by $-s^2q a^t<0$. Thus the balanced case is strictly worse. This proves the lemma.

## 3. When one extra arm helps

For $t\ge2$ put
$$
 F_t(s)=(t-1)q+q a^{1-t}
       +s\left(a-\frac q a(1+t^2q)-2a^{t-1}\right).          \tag{4}
$$
A direct subtraction in (2) gives
$$
 t B_t-(t+1) B_{t-1}
 =\frac{s q a^{t-1}F_t(s)}{(q+s a^t)(q+s a^{t-1})}.
$$

Three facts locate the maximizer.

1. $F_t$ is strictly decreasing for $0\le s\le\min(1/4,1/t)$. The first two terms together have derivative at most zero, since $(qa^{1-t})'\le t-1$. The terms $s q/a$ and $s q^2/a$ increase there. The derivative of $sa$ is at most two, whereas $(2sa^{t-1})'=2a^{t-2}(2-st)>2$.
2. At a fixed $s\le1/(2r)$ with $r\ge9$ and $s\le1/20$, for $5\le t\le r$,
   $$
   F_t-a F_{t-1}
      \le q[1-(t-2)q]+s q^2(t-1)^2<0 .
   $$
   The first inequality follows by subtracting (4) and dropping negative terms. For the second use $q\ge9/10$ and $t-2-(t-1)^2/(2t)\ge7/5$. Also $F_2,F_3,F_4$ are positive at $s=1/20$ by substitution. Thus, as $t$ increases, the comparisons are initially positive and can switch sign only once, with at most one equality.
3. For $t\ge5$, $F_t(0)>0$ and $F_t(t/2^t)<0$. For $5\le t\le10$ this follows by [direct substitution](ends.py). For $t\ge11$ and $s=t/2^t$ use $(1-s/2)^{t-1}\ge1-(t-1)s/2$ to get
   $$
   F_t(s)\le -1+(3/2)^{1-t}+2s+t(t-1)s/2<0 .
   $$
   Each positive term decreases from $t=11$ onward. This proves the root assertion. At the root $s_t=O(t2^{-t})$ we have $a^{t-1}\sim2^{t-1}$ and $2s_t a^{t-1}\sim t$ by (4), giving $s_t\sim t2^{-t}$.

For $r\ge10$ the interval
$$
 0<s\le\max\left\{\frac r{2^r},\frac1{2\sqrt{(r+2)2^r}}\right\}
$$
lies in (3) and below $1/(2r)$. For the first endpoint the left side of (3) is at most its value $1660/2048$ at $r=10$. At the other endpoint the quadratic term is at most $1/4$ and the linear term is less than $1/2$. For $r=9$ use $s\le1/65$ instead. The left side of (3) there is at most $4108/4225$ and $F_9(1/65)<0$. Thus all three comparisons apply. When $s$ decreases through $s_r$, just the last two candidates exchange optimality. The same argument applies at every $s_t$ in this interval. In particular for sufficiently large $r$ and $r/2+2\log_2 r\le t\le r$ we have $t2^{-t}\le1/(r2^{r/2})$ inside the interval. This proves the claimed sequence of switches.

For $5\le r\le8$ use the [finite calculation](README.md) at $N=2r+2$. Its last two minimizing trees are exactly $T_{r-1}$ and $T_r$, and (4) has opposite signs at the ends of the certified transition bracket, inside $(0,r/2^r)$. Both trees fit under the smaller size limit $2r+1$, so the final transition persists there. Run [ends.py](ends.py) after [envelope.py](envelope.py) for these comparisons and additional exact checks.

This cutoff in $r$ matters. At $N=10$ the tree immediately preceding $T_4$ is the nine-vertex path. The switch from $T_3$ to $T_4$ predicted by comparing only those two shapes is hidden by the path.
