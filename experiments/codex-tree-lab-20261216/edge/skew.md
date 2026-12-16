# A longest support interval has to be centered

Take an activity sequence $\lambda=\lambda_n\sim c(\log n)^3$ with $0<c<\infty$. Keep the notation of [the diameter bound](diameter.md) and put
$$
 b_n=n/\log\log n,\qquad
 \Gamma=h_{\Delta-1}/6,\qquad
 C=\frac1{c^{1/3}\log2},\qquad \rho=e^{-C}.
$$
Here $\Delta\ge3$ is a degree cap or $\Delta=\infty$ allows arbitrary degrees. Let $X$ count the vertices in an independent set chosen with weights $\lambda^X$ and put $Y_n=(\alpha-X)/b_n$.

**Proposed refinement.** For some $\eta=\eta(c)>0$, every weak limit of $Y_n$ on forests of order $n$ has support endpoints $x\le y$ satisfying
$$
          0\le x\le y\le\Gamma,\qquad
                y-x+\eta|x+y-\Gamma|\le\Gamma\rho .                 \tag{1}
$$
Consequently there is just one possible support interval of maximal diameter, in the sense of the smallest closed interval containing the support. Its endpoints are $\Gamma(1\pm\rho)/2$. The [prescribed-activity construction](phase.md) realizes every law there, including the fair choice between the two endpoints. This fair choice is the **only** limiting law attaining the maximal variance $\Gamma^2\rho^2/4$. Indeed the variance of a bounded variable is at most its second moment about the interval midpoint, with equality in the diameter-squared over four bound only for the fair choice of endpoints.

For a description of the feasible region of shorter intervals see the [variational argument](support.md). Its proof uses a slight asymmetry in the costs of successive edges on a downward path.

## 1. A perturbed transfer inequality

Write $b=\log2$ and $a_0=5b/6$. Use the limiting sigmoid of [the high-activity comparison, §§1–2](high.md), normalized to have supremum one,
$$
      w(e^{-z})=\frac58 P(z),\qquad
      P(z)=(1+\tanh(a_0 z))(1-\tanh(a_0 z)/5).
$$
There is a constant $\delta_0\in(0,1)$ with the following property. For $0\le\delta\le\delta_0$ one can take two functions $w_\pm$ with values in $(0,1]$ such that, for both choices of sign,
$$
 \begin{aligned}
     e^{(1\pm\delta)b A} w_\pm(A)&\ge1
                                   &&(A>0),\\
     e^{(1\pm\delta)b A} w_\pm(A)&\ge w_\mp(B)+w_\mp(D)
                                   &&(A,B,D>0,\ ABD\ge1).         \tag{2}
 \end{aligned}
$$

To prove this, first use $\delta=0$. With $z=-\log A$, $z_1=-\log B$, $z_2=-\log D$, the constraint is $z_1+z_2\le-z$. The scalar proof in [high.md](high.md) applies with its $\kappa=0$, $a=a_0$, $y(z)=-z$. Indeed that proof only uses the bounds $0\le\kappa<0.42$, $0.5<a<0.58$ and the displayed relation $a=5b/(2(3+\kappa))$. The first inequality is strict. The second is strict except at $A=B=D=1$. In detail the equal-maximizer range uses a strictly increasing quadratic through its upper endpoint, attained for equal children, and the strictly convex log comparison has minimum zero only at $z=0$. The other range uses a strict margin against $208/125$ or $8/5$. Also if $BD$ is sufficiently large then $w(B)+w(D)\le1$, by the quadratic formula (4) there when $\tanh(a_0(z_1+z_2))\le-1/2$.

Choose a smooth function $\phi$ supported in $[-1,1]$ with $\phi(0)=-b/2$, $\phi'(0)=2b$, for example this affine function near zero times a smooth cutoff. Set
$$
                   w_\pm(e^{-z})=w(e^{-z})\exp(\pm\delta\phi(z)).
$$
For small $\delta$ these functions are strictly decreasing in their positive argument and bounded by one. This follows by compactness on the support of the perturbation and strict positivity of the original derivative in $z$ there. So for two children it suffices to work on $ABD=1$.

Near equality use $z_1=-z/2+v$, $z_2=-z/2-v$. The logarithm of the ratio of the two sides of the second inequality has value and gradient zero at $(z,v)=(0,0)$ for all $\delta$. Indeed the logarithmic derivative of $w(e^{-z})$ in $z$ at zero is $2b/3$, and the choices of $\phi(0),\phi'(0)$ give the two cancellations. At $\delta=0$ its Hessian is diagonal with entries
$$
                       b-13 b^2/24,\qquad 5 b^2/18.
$$
For this calculation $(\log P)''(0)=-13 b^2/18$ and $P''(0)/P(0)=-5 b^2/18$. Thus positive definiteness persists on a fixed small neighborhood for small perturbations, proving the comparison there.

We give the details at infinity to justify using compactness elsewhere.

* As $A\to0$, $w_\pm(A)=w(A)=1-O(A^{2a_0})$ with $2a_0>1$, so the first left side exceeds one uniformly for $0\le\delta\le1/2$ and $A$ small. The child sum is at most one for $BD$ sufficiently large. This follows from the unperturbed inequality above if neither child is changed. If one is in the support of the perturbation, its weight is bounded away from one uniformly for small $\delta$ and the other weight tends to zero.
* As $A\to\infty$, $w(A)$ decays only as a power of $A$, so the left side exceeds two uniformly.
* On the remaining compact interval of $A$ the first inequality has a uniform strict margin for small $\delta$. If one child leaves every compact subinterval of $(0,\infty)$, the other goes to the opposite end by $ABD=1$, and the sum tends to one uniformly.

On the compact remainder away from equality the original strict inequalities survive sufficiently small perturbations. This proves (2).

## 2. A path with two starting states

Root a piece of a forest. For vertices $1,\ldots,l$ along a path starting at its root let $t_i$ be the probability of occupation in the descendant subtree at vertex $i$ in its own law, and $q_i=1-t_i$. Put an external parent above the root and let $u_i^0,u_i^1$ be the probabilities at position $i$ for the two states of this parent. Thus $u_0^j=j$ and
$$
        u_i^j=t_i(1-u_{i-1}^j),\qquad
        P_i=|u_i^0-u_i^1|=\prod_{r=1}^i t_r.
$$
Put $D_i=(-1)^i(u_i^0+u_i^1-1)$. It satisfies $D_i=t_i D_{i-1}+(-1)^{i+1}q_i$, with $D_0=0$.

Fix $0<\eta<\rho\delta_0/2$. We claim that for every fixed $\epsilon>0$, in any rooted piece there are at most $n^{1-\gamma}$ vertices whose path ends with
$$
                       P_l+\eta |D_l|>\rho+\epsilon,               \tag{3}
$$
for some $\gamma>0$ depending on $c,\epsilon,\eta$. This count applies uniformly to every piece, with the same $n$ and activity for all of them.

Use either sign in $Z_i=P_i\pm\eta D_i$, so
$$
         Z_0=1,\qquad Z_i=t_i Z_{i-1}+\eta \sigma_i q_i
$$
for alternating $\sigma_i\in\{-1,1\}$. Along paths ending with $Z_l>\rho+\epsilon$ the sequence is decreasing and stays above $\rho+\epsilon$. Indeed a value at most $\eta$ can never rise above $\eta$, and above $\eta$ every step decreases it. If $\rho+\epsilon\ge1$ there are no such paths. Otherwise $P_l\ge\rho-\eta>0$, whence
$$
       \sum_i q_i\le-\log P_l\le D_*:=-\log(\rho-\eta),
       \qquad l\le D_*(1+\lambda).
$$
Each $t_i\ge\rho-\eta$ along these paths. At any such vertex the number of eligible next children is $O_c(\log\lambda)$ by the odds recursion
$$
          \sum_{w\text{ child}}-\log(1-t_w)
                     =\log\lambda-\log\frac{t_i}{1-t_i}.
$$

Write $R=\lambda^{1/3}$. Call a position good when $q_i\le R^{-9/10}$. At most $D_*R^{9/10}$ positions are not good. At a good vertex there are at most two good children, since the vertex and three good children would give
$$
       1-R^{-9/10}\le t_i=\lambda q_i\prod_{w\text{ child}}(1-t_w)
                           \le R^{3-36/10}.
$$
Put $a_i=R q_i/g$, where $g=(1-R^{-9/10})^{1/3}$. For a good vertex with two good children the product of their three $a$ values is at least one by the same identity.

Fix a small mesh $\tau>0$ and round each $\eta/Z_{i-1}$ down to a multiple $\delta_i$ of $\tau$. These values lie in $[0,\delta_0]$, increase weakly and change at most $\delta_0/\tau$ times. We have
$$
       \sum_{i\text{ good}} q_i(1-\sigma_i\delta_i)
        \le -\log Z_l+\tau D_*
        \le -\log(\rho+\epsilon)+\tau D_* .                         \tag{4}
$$
Indeed $Z_i/Z_{i-1}=1-q_i(1-\sigma_i\eta/Z_{i-1})$ and $-\log(1-x)\ge x$.

On any consecutive string of good positions with constant rounded value $\delta$, use the weight
$$
                 \exp\left(-b\sum_i a_i(1-\sigma_i\delta)\right).
$$
For a fixed starting vertex, signs and length, the sum of these weights over all such paths is at most one. This follows by induction from (2), bounding the sum starting at a vertex by its $w_+$ or $w_-$ with the corresponding sign. The first inequality handles the last vertex and the one-child case, since the next potential is at most one. The second handles two children. The signs alternate exactly as required in (2).

For clarity, the cost of splitting into these strings is only $\exp(o(R))$ in the count. The length is $O_c(R^3)$, and the exceptional positions and the changes of mesh value can be specified in $O_{c,\tau}((1+R^{9/10})\log R)$ bits. At each string boundary or exceptional position there are at most $O_c(\log\lambda)$ choices for the next vertex. All other choices are summed with total weight at most one on each string. This last bound composes by taking the supremum over continuations at each string endpoint. We may drop restrictions on the earlier values of $Z_i$ within a string for this upper estimate. The starting root is fixed.

Combining with (4), the number of paths under consideration is at most
$$
       \exp\left(o(R)+\frac{bR}{g}
                     (-\log(\rho+\epsilon)+\tau D_*)\right).
$$
Choose $\tau$ small enough that the parentheses are strictly below $-\log\rho=C$. Since $\log n/(bR)\to C$ and $g\to1$, this proves (3), allowing both signs.

## 3. From one path to an interval for the whole law

For any pair $r_0,r_1$ define
$$
       J_m(r_0,r_1)=|r_1-r_0|+\eta|r_0+r_1-Gm|,
                   \qquad G=\Gamma/\log\log n.
$$
The functional is subadditive when both sizes and pairs are added. We use the two cuts in [the diameter proof, §§2–3](diameter.md). The extra issue is to control the location of the part that was nearly constant in that proof.

Here is a useful observation for either cut. In a forest of order $m\ge n/(\log n)^{14}$, separate off disjoint descendant pieces by deleting at most $m/(\log n)^3$ edges. Consider the remainder of size $m'$ under the original law, possibly with a single external parent fixed above the forest root. Its expected shortfall from its **own** maximum is in
$$
                         [0,Gm'+o(Gm)].                            \tag{5}
$$
Indeed the original law is the disjoint law conditioned on the deleted edges being allowed, and possibly the top root being vacant. The conditioning costs a probability factor at most $(1+\lambda)^{1+m/(\log n)^3}$ by forcing one endpoint per cut edge vacant as well as the root, if needed. Each successive vacancy has conditional probability at least $1/(1+\lambda)$ under the disjoint law with earlier vacancies imposed. For $k\ge Gm'+\epsilon Gm$ the [coefficient bound (7)](entropy.md) gives a tail exponentially small in $m$ even with this factor. In fact the exponent is at most
$$
       h_{\Delta-1}m'/2-k\log\lambda+
                            O(k(1+\log\log\log n))+o(m)
                   \le -3\epsilon\Gamma m+o(m).
$$
Use $k\ge\epsilon Gm$ to bound $\log(em'/k)$ in the binomial term, ignoring impossible $k$. This proves (5). The maximum of the disjoint forest differs from the original maximum by at most the number of cuts, which is $o(Gm)$.

Now take a rooted piece of size $m\ge n/(\log n)^{14}$ and let $r_0,r_1$ be its expected shortfalls from its ordinary maximum under the two states of an external parent. We claim
$$
                   J_m(r_0,r_1)\le \rho Gm+o(Gm).                   \tag{6}
$$
All errors are uniform over these pieces. Cut at descendant size $B=(\log n)^{10}$ as in the diameter proof, separating only the frontier pieces of size at least $B_0=(\log n)^3$. Their count is at most $m/B_0$. On the remainder the difference of the two expectations is $o(Gm)$. This is precisely the core and small-frontier estimate there. Explicitly, the core splits into at most $m/B$ paths, each with sum of preceding path products at most $1+\lambda$. For the small children the additional bound at a core vertex $v$ after extracting the preceding product is $B_0 t_v\sum_i t_i\le O(B_0\log\lambda)$. The resulting total is $O((m/B)(1+\lambda)(1+B_0\log\lambda))=o(Gm)$. By (5) the remainder therefore contributes at most $\eta Gm'+o(Gm)$ to the functional.

For a separated piece of size $a$, consider its root at path position $l$ measured from the external parent of the $m$-vertex piece. Its expected shortfalls at fixed root states both lie in $[0,Ga+o(Ga)]$ if $t_l\ge1/(1+\lambda)$, by [the conditional entropy estimate (3)](diameter.md). For the two starting states at the top, the shortfall in this piece is obtained by averaging those two root values with occupation probabilities $u_l^0,u_l^1$. After division by $Ga$ and omission of the uniform vanishing error, an affine function of the two $u$ values results, with endpoint values in $[0,1]$. The maximum of our convex expression over the two endpoint values is achieved at a corner of their square. The two constant choices give $\eta$. The identity and its complement give $P_l+\eta|D_l|$. Thus outside the exceptional paths (3) the contribution is at most $(\rho+\epsilon+o(1))Ga$. The exceptional pieces have total order at most $Bn^{1-\gamma}=o(Gm)$.

If $t_l<1/(1+\lambda)$, under either top state the root is occupied with probability at most $1/(1+\lambda)$. Its vacant-state shortfall is still at most $Ga+o(Ga)$ by the same entropy argument. The total cost of the possibly different occupied means on all these pieces is at most $m/(1+\lambda)=o(Gm)$. Their contribution again suffices. Sum by subadditivity, include the $o(Gm)$ difference of maxima and let $\epsilon$ decrease to zero. This proves (6).

Finally use the top cut at $M=n/(\log n)^8$ with large frontier pieces of size at least $M_0=n/(\log n)^{14}$. By [§3 of the diameter proof](diameter.md), up to an $L^2$ error $o(b_n)$ the total shortfall lies in the interval obtained by adding the following terms.

* On each large piece take the range between its two external-parent means, or just the ordinary mean for a whole component.
* On the remainder take its ordinary expected shortfall in the original law, measured from its own maximum.
* Correct for the difference between the full maximum and the sum of piece maxima, of order at most $n/M_0=o(b_n)$.

Each large piece satisfies (6), which is insensitive to exchanging the two endpoints. A whole component obeys the same estimate with equal endpoints by (5) and $\eta<\rho$. The remainder contributes at most $\eta$ times $G$ times its order plus $o(b_n)$ by (5). Thus the two endpoints of the sum, divided by $b_n$, satisfy (1) up to $o(1)$, and are in $[0,\Gamma]$ up to $o(1)$ by (5). For any weak limit pass to a further subsequence with converging interval endpoints. Its support lies within that limiting interval. The inequality persists on any subinterval because $\eta<1$. This proves (1).
