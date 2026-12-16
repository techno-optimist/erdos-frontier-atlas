# Where does the universal normal limit stop?

The [martingale theorem](martingale.md) gives a normal limit for the standardized size of an independent set in every sequence of growing forests at each fixed activity $\lambda<\Lambda$. Here the activity is always positive and sets of size $k$ have weight $\lambda^k$. We give a complementary proposed result.

**For every fixed**

$$
 \lambda>\lambda_5=\frac{1/\sqrt5}{(1-1/\sqrt5)^6}
$$

**there are trees of bounded degree with superlinear size variance and a non-Gaussian standardized limit.** The degree bound can depend on $\lambda$. The two thresholds satisfy

$$
 15.6641<\Lambda<15.6642,\qquad 15.6736<\lambda_5<15.6737.
$$

This puts the transition for universal normality in an interval of width less than $0.0096$. The subsequent [integer-degree argument](cutoff.md) and [endpoint proof](critical.md) cover the remaining activities through equality at $\lambda_5$. A non-Gaussian limit by itself gives no violation of log-concavity.

## 1. The problem with exact calibration

Let $r$ be the unique positive solution of $\lambda=r(1+r)^5$, put $p=r/(1+r)$ and $a=5p$. Then $p>1/\sqrt5$, $a>\sqrt5$, $r>0.8$. A rooted tree whose root occupation odds equal $r$ would remain calibrated when five copies are joined to a new root. This would implement a branching process in which every vacant parent gives each child an independent chance $p$ of being occupied. Its level counts fluctuate on scale $a^h$, larger than $5^{h/2}$.

At a prescribed activity an exact finite terminal tree need not be at hand. We build one whose odds error decreases exponentially with its order, and whose conditional mean difference stays uniformly separated from the value that would cancel the branching fluctuation. The construction uses only a path with pendant two-vertex paths.

## 2. Approximating the message

For a rooted tree write $u$ for the occupation odds and $D$ for the difference of the mean sizes conditional on root occupied and vacant respectively. Put $s=1+\lambda/(1+\lambda)$. A two-vertex path rooted at an endpoint has $u=s-1$ and $D=1/(1+\lambda)$. A fresh root with the current tree and $k$ additional two-vertex paths as children has data

$$
 F_k(u)=\frac{\lambda}{s^k(1+u)},\qquad
 D'=1-k\frac{\lambda}{(1+2\lambda)(1+\lambda)}-\frac{u}{1+u}D.
$$

These are the ordinary root recursions by conditioning.

Choose $j\ge0$ integral so $15\cdot2^j\le\lambda<30\cdot2^j$. Set $K=8+2j$. The maps $F_k$ for $0\le k\le K$ cover the interval $[1/20,3]$ by their images of that interval. Explicitly, for target $y$ there, take the largest $k\le K$ with $\lambda/(ys^k)\ge21/20$, and take the next target $y'=\lambda/(ys^k)-1$. Such a $k$ exists. If $k<K$ then $y'<(21/20)s-1<11/10$. If $k=K$, use $s>1.9$, $1.9^8>150$, $1.9^2>2$ to see $\lambda/s^K<1/5$ and $y'\le3$. In either case $y'\in[1/20,3]$ and $F_k(y')=y$.

For the first target $y=r$ the same rule works even when $r>3$, since $\lambda/r=(1+r)^5>21/20$. This first digit satisfies $k\le5+2j$, using $r>0.8$ and $1.9^6>37.5$. In particular the second target is below $11/10$.

For height $h$, take $40h$ inverse steps starting at $r$. In place of the last target start from a two-vertex path, then apply the recorded operations in reverse order. Call this terminal tree $G_h$. Its order is $\Theta_\lambda(h)$ and all degrees are bounded in terms of $\lambda$.

We propagate the larger of the two relative errors,

$$
 E(u,y')=\max(u/y',y'/u)-1.
$$

If $u\ge y'$ then $E(F_k(u),F_k(y'))=(u-y')/(1+y')=y'E(u,y')/(1+y')$. If $u<y'$ the new error equals $(y'-u)/(1+u)=u E(u,y')/(1+u)$. Both are at most $3E(u,y')/4$ because the desired input $y'$ is at most three. Thus after $40h$ steps the terminal odds differ from $r$ by $O_\lambda((3/4)^{40h})$.

## 3. Making sure the count still sees the branching process

Let $\tau=\lambda/((1+2\lambda)(1+\lambda))$. First apply the recurrence for $D$ using the *desired* input odds at each step, starting at $D=1/(1+\lambda)$. These ideal differences stay in $[0,1]$. In fact $K\tau\le(8+2j)/(2(1+15\cdot2^j))\le1/4$, and each desired input has occupation probability at most $3/4$. For the final step the first digit bound gives $k\tau\le5/32$ and the input odds are below $11/10$. Thus the ideal terminal difference is at least

$$
                1-5/32-11/21>0.319 .
$$

After $m$ forward steps the actual difference has modulus at most $m+1$ by the same recursion using probabilities at most one. The error in each input probability is at most its relative odds error, hence $O((3/4)^{m-1})$ at step $m$. Subtract the two recursions by first changing the input probability and then changing $D$ at the desired probability. The resulting error at step $m$ is at most $3/4$ times the previous error plus $O(m(3/4)^{m-1})$. Thus after $40h$ steps the difference from the ideal is $o(1)$. If $\Delta_h$ is the actual terminal difference, then

$$
 C_h=\Delta_h-1/(1+a)
$$

is bounded above and bounded away from zero on the positive side for all large $h$, since $1/(1+a)<1/(1+\sqrt5)<0.310$.

## 4. Comparing with a calibrated process

Make a complete 5-ary tree of height $h$ and replace each of its $5^h$ leaves by a copy of $G_h$, identifying the leaf with its root. The order $n_h$ is $\Theta_\lambda(h5^h)$. Degrees remain bounded in terms of $\lambda$. In log odds the recursion for each step above the terminals has Lipschitz constant at most five. So all top-level and intervening conditional probabilities, down to and including the terminal roots, differ from $p$ by $O_\lambda(5^h(3/4)^{40h})$ when the parent is vacant.

Couple this process to one with the probability exactly $p$ at every such choice, using a common uniform random number at each vertex. This includes the first root, whose parent is understood to be vacant. A selected parent forces the child vacant in both processes. Fill the terminal trees according to their true conditional laws given the terminal root states, identically when those states agree. There are $O(5^h)$ chances for a first disagreement, giving probability $O_\lambda(25^h(3/4)^{40h})$ of any disagreement. The two total counts differ by at most $n_h$. Their difference divided by $a^h$ therefore tends to zero in $L^2$, using $a^2>5$ and $125(3/4)^{40}<1$.

## 5. A limit incompatible with Gaussian tails

We use the branching calculation behind the companion construction of consecutive breaks, motivated by the [Evidence Press candidate on tree log-concavity](https://evidencepress.org/releases/tree-log-concavity-linear-gap/). In the exact process let $N_i$ count occupied level-$i$ vertices, and put $z=p/(1+p)$. Then

$$
 W_i=\frac{N_i-z5^i}{(-a)^i}
$$

is a martingale. Indeed conditional on the first $i+1$ levels the next count has binomial law with $5(5^i-N_i)$ trials and probability $p$. The increment at level $i\ge1$ has conditional variance at most $(5/a^2)^i/4$, which is summable. Thus $W_i$ converges in $L^2$ to $W$, of strictly positive variance since the initial root has a nonconstant Bernoulli state.

Conditional on either initial state $u=0,1$ the limit $W^{(u)}$ has finite exponential moments at every real argument. This follows by applying Hoeffding's lemma to the centered binomial increments with the same summable variance proxies, then Fatou's lemma along an almost surely convergent subsequence. Decomposition into the five branches gives the conditional limit as $-1/a$ times a sum of five independent variables, each drawn from one of the two conditional laws or their mixture according to the parent state. Thus

$$
 M(t)=\max_{u=0,1,\;\pm} E\exp(\pm tW^{(u)})\ \le\ M(t/a)^5 .
$$

On $|t|\le1$ this function is bounded. Iteration gives $\log M(t)=O(|t|^{\log_a 5})$ for $|t|\ge1$. The exponent is strictly below two, ruling out any nondegenerate Gaussian law for $W$ as well, since $W$ is a mixture of those two conditional limits.

Write $\beta_h$ for the mean size in $G_h$ given its root vacant. Let $X_h$ be the true total size and use centering

$$
             m_h=5^h(\beta_h+z\Delta_h)+z\sum_{i=0}^{h-1}5^i .
$$

The exactly calibrated process has centered count

$$
 \Delta_h(-a)^h W_h+\sum_{i=0}^{h-1}(-a)^i W_i+R_h,
 \qquad E R_h^2=O_\lambda(h^2 5^h),
$$

by summing the terminal means given the terminal root states and then their independent centered errors. The noise divided by $a^h$ tends to zero in $L^2$. The middle sum divided by $(-a)^h$ tends to $-W/(1+a)$ in $L^2$ by geometric summation, using $\sup_i\|W_i\|_2<\infty$. The coupling now gives

$$
           \frac{X_h-m_h}{C_h(-a)^h}\ \longrightarrow\ W
$$

in $L^2$ under the common infinite-process coupling. Consequently $\operatorname{Var} X_h=\Theta_\lambda(a^{2h})$ grows faster than $n_h$. Taking even heights and standardizing by the true mean and standard deviation gives the non-Gaussian limit $(W-EW)/\sqrt{\operatorname{Var}W}$.

## Exact numerical checks

Run from this folder with Python 3.9 or later.

~~~
python3 -IB window.py
~~~

[window.py](window.py) refines the bracket in the [contraction calculation](martingale.md) to $0.45461859<t<0.45461860$ for the minimizing $t$. For $-\log(1-t)$ it uses forty terms with tail bounded by $t^{41}/(1-t)$. For $\exp(y)$ it uses the terms through degree thirty with tail bounded by $(y^{30}/30!)(y/31)/(1-y/32)$ for $0<y<4$. It bounds $\lambda_5$ via $\sqrt5$ and checks the auxiliary rational inequalities. As a finite illustration it builds three terminal trees at $\lambda=16$ from a 200-step bisection approximation to $r$. The sample calculations do not establish the asymptotic claims. The proof above is a research draft pending review.
