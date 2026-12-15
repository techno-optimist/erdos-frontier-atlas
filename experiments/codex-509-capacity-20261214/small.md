# Two contacts in a small component

This completes the compactness restrictions in [the large-radius argument](near.md). We use that notation throughout. There is a constant $\delta>0$ such that in a minimizing counterexample on three disjoint nondegenerate continua with an acute global support having two vertices in $C$ we must have
$$
     \delta<c<1-\delta,\qquad \theta_1,\theta_2,\pi-\theta_1-\theta_2>\delta .
$$
In particular the global supporting triangles in the remaining case stay in a compact subfamily of acute triangles. This argument does not determine a numerical value of $\delta$.

Only $c\to0$ needs exclusion. We use a quantitative form of the two-contact comparison that preserves a loss even in the limiting case of a vertical supporting chord.

## 1. A small-radius gain on a single ray

Suppose a selected disk of radius $r\le1/20$ centered at $d_0$ contains $P$ on the unit circle. Its contacts $W_j$ used in the variational identity lie in the closed unit disk as usual. On the ray from $P$ its contribution $J_D$, including the factor $r$, satisfies
$$
             F(r)-J_D\ \gg\ r^{-3/2}\big(\Im(\bar P d_0)\big)^2 .  \tag{1}
$$
The constant is absolute. Rotate to $P=1$. Use the probabilities $\lambda$ on contacts, $\mu$ on pairs, and pair means $R=(|P-W_j|+|P-W_k|)/2\le2r$ as in [the harmonic reduction](harmonic.md). This also includes a supporting diameter, with one pair. Write $\Delta=(F(r)-J_D)/\sqrt r$, $p=P-d_0$, $W=d_0+rZ$. Thus $|p|\le r$, $|Z|=1$, $\mathbb E_\lambda Z=0$. Choosing a pair according to $\mu$ and then a uniform member gives the distribution $\lambda$.

For each pair let $D_*=-I\ge0$ with $I$ from (2) of [the two-contact proof](focal.md). Put $u=r/R\ge1/2$ and $w_r(u)=\sqrt r\, F(r/u)/(r/u)$. Convexity of the kernel and the two-contact proof give
$$
         \Delta\ge w_r(1)-\mathbb E_\mu w_r(u)
                        +\mathbb E_\mu \sqrt u\,D_* .
$$
Here $\mathbb E_\mu u\le1$. By the integral in Section 3 of [the large-radius argument](near.md),
$$
 w_r'(1)=\frac2{\sqrt r}\int_0^1\frac{dt}{(1+(1/r-1)t^2)^2}\gg1 ,
$$
$$
 w_r(1)+w_r'(1)(u-1)-w_r(u)
 =\frac{2(u-1)^2}{r^{3/2}}\int_0^1
  \frac{t^2\,dt}{(1+(1/r-1)t^2)^2(1+(u/r-1)t^2)}
 \gg\frac{(u-1)^2}{u}.
$$
Restrict both integrals to $\sqrt r\le t\le2\sqrt r$ for the lower bounds. Since $(1/u-1)=1-u+(u-1)^2/u$ and $1/u\le2$, this shows
$$
 \mathbb E_\mu D_*+\mathbb E_\mu(R/r-1)^2+
 \mathbb E_\mu(R/r-1)\ll\Delta .
$$
The last term is nonnegative. It equals
$\mathbb E_\lambda[|1-\bar Zp/r|-1+\Re(\bar Zp/r)]$,
so
$$
               \mathbb E_\lambda(\Im(\bar Zp/r))^2\ll\Delta        \tag{2}
$$
by multiplying the integrand by $|1-\bar Zp/r|+1-\Re(\bar Zp/r)\le4$.

Write $x=1+s,y=1-s$ for the two distances to $P$ divided by $R$, with $s\in[0,1]$, and $\gamma=\Re(P-W_j)/|P-W_j|$ for the farther contact. Convexity in $\gamma$ in the two-contact proof gives
$$
 D_*\gg (1-\gamma)s^2+(\gamma-Rx/2)\sqrt y .                     \tag{3}
$$
Indeed at $\gamma=1$ Section 2 gives $-I\gg\sqrt y$ since $1\le x\le2$. At $\gamma=Rx/2$ Section 3 gives
$I\le I_0+\pi\sum_{n\ge1}((R/2)e_n-d_n)s^{2n}\le-k s^2$
in the sense $I\le-k s^2$ for some $k>0$, using $I_0\le0$, $R/2\le1/20$, $d_n\ge e_n/10$ and $e_1>0$. The denominator $1-Rx/2$ in the convex interpolation is at most one.

Split the pairs into two types, called H if $\gamma\ge1/2$ and V otherwise. For H we have $D_*\gg1-\gamma+y$ by (3). Indeed $\gamma-Rx/2\ge2/5$, and either $s\ge1/2$ or $y>1/2$. Thus for both contacts in such a pair,
$$
                   |\Im(P-W)|^2/r^2\ll D_*,
$$
using $1-\gamma^2\le2(1-\gamma)$ for the farther one. For V we have $D_*\gg s^2$, so
$$
             (|P-W|/r-1)^2\ll D_*+(R/r-1)^2
$$
for both contacts. For $|v|\le1$ we have
$|v|^2\ll(|1-v|-1)^2+(\Im v)^2$.
Indeed $|\Re v|\le|1-|1-v||+|\Im v|$ by comparison with $1-\Re v\ge0$. Apply this with $v=\bar Zp/r$, and average over V pairs and their two contacts. By (2),
$$
                        \mu(\mathrm V)\,|p/r|^2\ll\Delta.
$$
If $|p/r|\ge1/2$, then $\mu(\mathrm V)\ll\Delta$. The H estimate and $|P-W|/r\le2$ now give $\mathbb E_\lambda|\Im(P-W)|^2/r^2\ll\Delta$, implying (1) by the mean. If $|p/r|<1/2$, then $y\ge1/4$ in every pair, so $\mu(\mathrm H)\ll\Delta$. Thus $|p/r|^2\ll\Delta$ in this case, again proving (1).

## 2. Two rays in the limit $c\to0$

Suppose a sequence of minimizing counterexamples has $c\to0$. By [the partition reduction](split.md) the separate partition is active. The only possible paired partitions are $AB|C$ and $A|BC$. Write $d=1-h$ as before. Since $\sin((\theta_1+\theta_2)/2)\le c$ and $\theta_1+\theta_2<\pi$, both angles are $O(c)$. The case of $d$ bounded away from zero is excluded by the strict diameter argument in Section 5 of [the large-radius argument](near.md). That part uses only convergence of the projection bounds to the diameter inequalities and $b\ge d$ at the limit. It allows $c=0$ in the limit. Pass to subsequences so that $d\to0$, all radii and all centers have limits.

Use the ray through $A$ (the vertex 1) and the mixture of the two $C$ rays from [the large-radius argument](near.md), with $V=\sin\theta_1\sin\theta_2$ and $\mathbb E\Im P=0$. We show that on these two choices of rays all the upper bounds required in [the diameter argument](diameter.md) are valid, with the same $a,b,c,d$ and with the middle center projected onto the axis through 1.

On the $A$ ray this holds already, since every disk of radius $r$ containing both $C$ vertices has real part of its center at most $-1+r$. On the mixture of $C$ rays the following estimates apply.

* A near disk of radius $r\to0$ containing both vertices has average cost at most $F(r)-kV/r^{3/2}$ for some absolute $k>0$, by (1). Indeed its center tends to $-1$, so the variance of $\Im(\bar P d_0)$ is $(1+o(1))V$ by $\Re(P_1-P_2)=o(|\Im(P_1-P_2)|)$. If $r$ has positive limit the gain over $F(r)$ exceeds any fixed multiple of $V$ eventually, by Section 5 of the same large-radius argument. The small-separation proof there uses only that $r$ is bounded away from zero and contains the two vertices.
* The far disk of radius $t$ containing $1$ contributes at most $-F(1-t)+O(V/\sqrt{1-t})$ on average. Indeed its gap in the horizontal projection bound is at least $1-t-(1+\Re P)/2$. We have $1-t\ge c$, $1+\Re P=O(c^2)$ uniformly and $\mathbb E(1+\Re P)=O(V)$. Apply the mean value theorem to $J(g,t)=F(g+t)-F(g)$, using $F'(s)=O(1/\sqrt s)$ up to $s=1$.
* For the middle disk with center $x+iy$, suppose the projected gap $g$ used on the $C$ side in the diameter comparison satisfies $c\le g\le c+d$ and $x\ge -1+b+2g$. Then its contribution on average is at most
$$
                          J(g,b)+o(V/c^{3/2}).                    \tag{4}
$$
Indeed the actual gap is at least $g-\eta$ where $\eta=(x(1+\Re P)+y\Im P)/2$. If $y\to0$, then $\eta=o(c)$ uniformly, $\mathbb E\eta=O(V)$ and $\mathbb E\eta^2=o(V)$. Taylor's theorem gives (4) using $|F''(s)|\ll s^{-3/2}$ up to $s=2$, with the integral extension beyond 1. If $y$ has nonzero limit then $|P-d_B|\ge b+k'$ for a fixed $k'>0$ eventually, by $1+x\ge b$. Thus the harmonic estimate bounds the cost by $bF(b+k')/(b+k')$. If $b$ has positive limit this is strictly smaller than $J(g,b)$ eventually by strict monotonicity of $F(s)/s$. If $b\to0$ it is $O(b)$ whereas $J(g,b)/b\ge F'(g+b)\to\infty$.

For the paired partitions the near disk has $1-t=r+d$ and its gain absorbs the far error in either limiting case. For the separate partition $1-t\ge c$, so the near disk of radius $c$ absorbs both the far error and (4). The alternative bound $F(b)$ on the middle cost also applies directly without a gap condition. Thus all the diameter bounds on both choices of rays apply. In detail, the three middle placements with $g=c,c+d/2,c+d$ are used only when the corresponding lower bound on $x$ holds. The unrestricted case uses $F(b)$. The other end is unchanged. For $d=0$ choose the favorable side, and for $d>0$ use the appropriate mixture in the diameter argument after possibly interchanging endpoint labels. The global disk when active contributes at most zero on all three rays. This gives a contradiction.

It follows that $c$ stays bounded away from zero. The remaining assertions now follow from [the large-radius argument](near.md), including the bound away from $\theta_1+\theta_2=\pi$ by $c<1-\delta$ after decreasing $\delta$ if necessary.
