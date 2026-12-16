# How to build the trees

Use the notation of the [local limit argument](limit.md). Write $J(G_1,\ldots,G_m)$ for the rooted tree with a fresh root adjacent to the roots of disjoint copies of the listed trees. Put $v=J()$ for a single vertex. Paths are rooted at an endpoint.

## Two calibrations

Use $D=d+1$, so the center is occupied with probability $q=p/(1+p)$. Take one of these two terminal trees.

- **Binary.** $d=2$, $G=P_8$. Here $G$ has eight vertices, seven edges.
- **Ternary.** $d=3$, $u=J(v)$, $w=J(v,J(u,u))$, $G=J(J(u,w))$. Here $G$ has eleven vertices. In the occurrence of $u$ and the two occurrences inside $w$, use three distinct copies.

In both cases, fixing the root state still leaves choices of two consecutive sizes. For example with the root occupied we can add one vertex at distance two or more. The [certificate](bounds.md) gives a suitable activity, $C\ne0$, and strict positive log-curvature around zero.

| $d$ | $\lambda$ | $a$ | $C$ | $\theta$ |
|---|---:|---:|---:|---:|
| 2 | 79.32290570… | 1.57055745… | −0.30405303… | 0.93455562… |
| 3 | 56.75098702… | 2.01099125… | −0.34005382… | 0.94542513… |

Here $\theta$ is the limiting relative rank for the undecorated $T_h$. To see this, define the **gain** of any rooted tree to be its independence number minus the maximum size avoiding the root. This gain is one if all child gains are zero, and zero otherwise. The independence number equals the sum of the child independence numbers plus the gain. Our terminals have gain zero and $\alpha(G)=2d$. The branches above them have alternating gains, starting with gain one just above the terminal copies. Dividing by $d^h$, their contributions form the series $\sum_{j\ge1,\ j\ {\rm odd}}d^{-j}=d/(d^2-1)$ in the limit. The center costs at most one unit, so

$$
 \lim_{h\to\infty}\frac{\alpha(T_h)}{D d^h}=\alpha(G)+\frac{d}{d^2-1},\qquad
 \theta=\frac{\mu+(q-p)\Delta+q/(d-1)}{\alpha(G)+d/(d^2-1)}.
$$

All ranks in the block differ from $Dm_h$ by $O(a^h)=o(d^h)$. The orders are $\Theta(d^h)$. Since $a^{20}>2^{13}$ in the binary case, we obtain the claimed $N^{0.65}$ lower bound with maximum degree three.

## Moving the block earlier

Use the ternary tree. Build another fixed rooted tree $R$ starting from $v$ and applying $J$ to $k$ copies of the preceding tree for the following successive values of $k$, **bottom first**,

$$
 1,\quad 6,\quad 4,\quad 3,\quad 5,\quad 4.
$$

The root of $R$ has gain one and $\alpha(R)=1701$. At the ternary activity its mean $M$ lies between 1502 and 1503, and its difference $\Delta_R$ of the two conditional means lies between 13 and 15, by [the exact recurrence](bounds.md). The idea is to add many copies of $R$ with fluctuations smaller than $a^h$ but total order larger than $3^h$.

Take $m=h\,3^h$ copies of $R$ and join their roots in a path. Attach the first root by one edge to a single, specified **leaf** of a terminal copy of $G$ in $T_h$. The maximum degree is seven. The independent set can lose at most one to the joining edge. On the path of roots we can occupy at most $\lceil m/2\rceil$ roots and this many are attainable. Thus the new independence number is

$$
 \alpha(T_h)+1701m-\lfloor m/2\rfloor+O(1).
$$

We check the fluctuations carefully. Before the joining edge is imposed, the root states of the added path follow the hard-core law on $P_m$ with activity equal to the fixed odds $r_R$ of the root of $R$. Given these states, sizes inside the copies are independent with bounded variances and conditional means equal to a common constant plus $\Delta_R$ times the root indicator. The root count on the path has variance $O(m)$ for fixed $r_R$. Indeed, reveal roots in order. Each transition has occupation probability zero after an occupied root, and at most $r_R/(1+r_R)<1$ after a vacant root, by taking the remaining suffix into account. Hence the difference in occupation probabilities $j$ steps ahead after the two possible current states is at most $(r_R/(1+r_R))^j$. Summing these covariance bounds proves the variance assertion. The total added size $Y$ thus has variance $O(m)$. Also $E Y\le mM$ since no root marginal exceeds $r_R/(1+r_R)$ and $\Delta_R>0$.

Now impose the joining edge by conditioning on the event $A$ that its endpoints are not both occupied. Its probability is at least $1/(1+\lambda)$ since the specified leaf has vacancy probability at least this large. Since $m/a^{2h}=h/b^h\to0$, we still have $(Y-EY)/L_h\to0$ in probability under this conditioning, using the **unconditioned** mean for centering.

The original limit $S$ is also unchanged by conditioning. To see this, fix the center and the first $j$ levels of the branches, for any fixed $j$. The occupation probability of the specified terminal root given these levels differs from $q$ by at most $p^{h-j}$, by iterating $x\mapsto p(1-x)$. The specified leaf has a probability affine in this last probability, of slope at most one in modulus. Independence of the other tree before imposing $A$ shows that conditioning on $A$ changes probabilities of initial-level events by $O(p^{h-j})$. Moreover the original scaled size is approximated in $L^2$ by the sum of the depth-$j$ martingales on the $D$ branches, with limiting error tending to zero as $j\to\infty$, by [the size decomposition](limit.md). Conditioning increases the squared error by at most a factor $1+\lambda$. Taking $h\to\infty$ then $j\to\infty$ gives the same limit.

The Fourier bound with one copy omitted therefore applies with centering $D m_h+E Y$. Uniformly over the resulting block,

$$
 \limsup_{h\to\infty}\frac{k}{\alpha}
 \le \frac{M}{1700.5}<\frac{1503}{1700.5}<0.884.
$$

These ranks stay a positive fraction of $\alpha$ since a fixed positive conditional mean is contributed by every copy. Because $a^{100}>3^{63}$, the extra factor $h$ in $N=\Theta(h3^h)$ is absorbed and $a^h=\Omega(N^{0.63})$. The displayed strict bound gives a fixed gap to $0.884$, as needed for the endpoint claim.

## Almost linear exponents in the binary family

This argument needs no numerical test. Take $d=D=2$, terminal $P_{2m}$ and center at the ordinary binary root. The resulting tree is exactly $T(2^{h+1}1^{2m-1})$.

Let $R_j$ be the odds of the root of $P_{2j}$. Two path steps give

$$
 R_0=0,\qquad R_j=\frac{\lambda(1+R_{j-1})}{\lambda+1+R_{j-1}}.
$$

Thus $R_j\le j$ and $R_m\ge m-\sum_{j=1}^m j^2/\lambda$. At $\lambda=m^3/2$, $R_m=m-O(1)$, so $R_m(1+R_m)^2>\lambda$ for large $m$. At $\lambda=2m^3$ the inequality reverses. Choose a calibrated activity between them. Then $r=m-O(1)$, $p\to1$ and $a=2p\to2$. In particular $b>1$ eventually. By differentiating the occupation odds as a ratio of the root-present and root-absent generating functions, $\Delta=\lambda R'_m/R_m$. The recurrence has derivative at most one with respect to the preceding odds, and its partial derivative with respect to $\log\lambda$ is at most $j^2/\lambda$. Thus $\Delta=O(1/m)$ and $C\to-1/3$. Fix any sufficiently large $m$ in what follows.

### Why the limiting density must bend upwards

First $W_0$ and $W_1$ have smooth densities as shown in [the Fourier argument](limit.md). Their means have opposite signs. The density of $W_0$ is positive on some negative interval and on some positive interval, by its recursion as a reflected and scaled convolution of two copies of the mixture $V$. Both intervals can be taken to have equal positive radius. Repeatedly choosing the all-vacant component of this recursion, the positive set contains the sums of $2^j$ of these intervals scaled by $(-a)^{-j}$. As the number of positive summands varies, consecutive centers before scaling are a fixed distance apart and the radii grow like $2^j$. The union eventually contains an interval about zero of radius at least $c(2/a)^j$ after scaling, for some $c>0$. Since $a<2$, the density is strictly positive everywhere. This also holds for $S$.

With probability $p$ the center is occupied and $S$ is the sum of two $W_0$ variables, with mean $-2q\to-1$. Otherwise $S$ is the sum of two $V$ variables, with mean $2(p-q)\to1$. Conditional variances in both cases are $O(1-p)$ as $m\to\infty$. Indeed, writing $v_i=\operatorname{Var}(W_i)$, the recursions give

$$
 v_1=\frac{v_0}b,\qquad (b-1+p-p/b)v_0=p(1-p).
$$

The mixture $V$ has the additional between-component variance $p(1-p)$. Chebyshev's inequality now gives lower bounds on the probabilities of the length-$1/2$ intervals centered at $-1$ and $1$ of, respectively, $1/2$ and $(1-p)/2$, for large $m$. The probability of the same length interval centered at zero is $O(1-p)$.

Pick a point in each outer interval where the density is at least its average there, hence at least $1$ on the left and $1-p$ on the right. In expressing any point of the middle interval as a convex combination of these two, the weight of the right point is at most $3/4$. Log-concavity would therefore give a density at least $(1-p)^{3/4}$ throughout the middle interval. This contradicts its mass bound for sufficiently large $m$. Since the density is smooth and strictly positive, the second derivative of its logarithm is then strictly positive on an open interval. The [local limit argument](limit.md) gives $\Omega_m(a^h)$ consecutive breaks.

For fixed $m$, the rank fraction tends to $\theta$ from the formula above with $\alpha(G)=m$. It is strictly below one because the terminal conditional mean averaged with probabilities $q$ and $1-q$ is at most $m$, while $q<1/2<2/3$. Given any $\varepsilon>0$, take $m$ so large that $a>2^{1-\varepsilon}$. Then $a^h=\Omega_\varepsilon(N^{1-\varepsilon})$. The limiting relative rank depends on this choice and approaches one as $m\to\infty$. Indeed, the terminal path on $2m$ vertices has an independent set of size $m$ in each root state, by taking one of the alternating sets. In either conditional law the probability of size at most $(1-\delta)m$ is bounded by $4^m\lambda^{-\delta m}=o(1)$ for every fixed $\delta>0$ since $\lambda\ge m^3/2$. Both conditional means divided by $m$ therefore tend to one.
