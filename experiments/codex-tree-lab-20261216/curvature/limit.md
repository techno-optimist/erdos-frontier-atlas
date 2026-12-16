# Why a smooth limit controls consecutive integer ranks

Fix an integer $d\ge2$ and a finite tree $G$ rooted at $o$. Write $X$ for the size of a random independent set, chosen with probability proportional to $\lambda^X$, with $\lambda>0$ fixed. Define

$$
r=\frac{\Pr_G(o\text{ occupied})}{\Pr_G(o\text{ vacant})},\qquad
p=\frac r{1+r},\qquad q=\frac p{1+p},\qquad a=dp.
$$

We require the calibration and variance conditions

$$
\lambda=r(1+r)^d,\qquad b=dp^2>1.
$$

Form $B_0=G$, and $B_{h+1}$ by joining a new root to the roots of $d$ copies of $B_h$. In $T_h$, a central vertex is joined to $D$ copies of $B_h$, with $D$ fixed. The central vertex has occupation probability

$$
s=\frac{\lambda}{\lambda+(1+r)^D}.
$$

Indeed all the rooted branches have odds $r$. Moving out from the center, the roots of the next branches are vacant if their parent is occupied. Otherwise they are independently occupied with probability $p$. This description stops at the root of each copy of $G$. Fill each such copy independently conditional on that root.

## A branching martingale

Given root state $i\in\{0,1\}$ in an infinite $d$-ary tree with this transition, let $N_j$ be its level-$j$ occupation count, with $N_0=i$. Set

$$
W_{i,j}=\frac{N_j-qd^j}{(-a)^j}.
$$

The conditional law of $N_{j+1}$ given the first $j+1$ levels is binomial with $d(d^j-N_j)$ trials of success probability $p$. Since $q=p(1-q)$, the $W_{i,j}$ form a martingale. At step $\ell\ge1$, its increment is a centered sum of at most $d^\ell$ Bernoulli variables scaled by $(-a)^{-\ell}$. Its conditional variance is at most $b^{-\ell}/4$. Thus it converges in $L^2$ and almost surely to $W_i$ of mean $i-q$. The centered exponential moment satisfies

$$
E\exp(t(W_i-i+q))\le\exp\left(\frac{t^2}{8(b-1)}\right)
$$

for every real $t$, by applying Hoeffding's lemma conditionally to each increment and using Fatou's lemma. Neither conditional limit is constant. For $i=0$ the first increment has positive variance, and for $i=1$ the second does.

Let $V$ have law $(1-p)\mathcal L(W_0)+p\mathcal L(W_1)$. Decomposition into the first $d$ branches gives

$$
 W_0\ \stackrel{\rm law}{=}\ -a^{-1}\sum_{j=1}^d V^{(j)},\qquad
 W_1\ \stackrel{\rm law}{=}\ -a^{-1}\sum_{j=1}^d W_0^{(j)},
$$

where superscripts indicate independent copies. Write $S$ for the mixture of $\sum_{j=1}^D V^{(j)}$ with probability $1-s$ and $\sum_{j=1}^D W_0^{(j)}$ with probability $s$.

## Size and its scale

Let $\mu=E_G X$ and $\Delta=E_G(X\mid o=1)-E_G(X\mid o=0)$. Assume

$$
 C=\Delta-\frac1{1+a}\ne0.
$$

Use the deterministic centering and signed scale

$$
 m_h=(\mu+(q-p)\Delta)d^h+q\frac{d^h-1}{d-1},\qquad L_h=C(-a)^h.
$$

In $B_h$ conditional on either root state $i$,

$$
 X-m_h=\Delta(-a)^hW_{i,h}+\sum_{j=0}^{h-1}(-a)^jW_{i,j}+R_h,\qquad E R_h^2\le |G|^2d^h.
$$

Here $R_h$ sums the conditionally centered sizes of the independent copies of $G$ at level $h$. The mean size of one copy with root state $u$ is $\mu+(u-p)\Delta$, which gives the first term after centering. The noise $R_h/(-a)^h$ vanishes in $L^2$. In the sum divided by $(-a)^h$, the last $\ell$ levels converge in $L^2$ to $W_i\sum_{k=1}^\ell(-a)^{-k}$, with remaining norm bounded by a constant times $a^{-\ell}$. Sending $\ell$ to infinity gives $-W_i/(1+a)$. Consequently

$$
 \frac{X(B_h)-m_h}{L_h}\longrightarrow W_i,\qquad
 \frac{X(T_h)-D m_h}{L_h}\longrightarrow S
$$

in distribution, even in $L^2$ under the broadcast coupling. The center contributes at most one to the size.

## Fourier decay, including the lattice frequencies

Let $\phi_i(t)=E e^{itW_i}$ and $M(t)=\max_i|\phi_i(t)|$. The recursions give $M(t)\le M(t/a)^d$. Positive variances imply $M(t)<1$ for all sufficiently small nonzero $t$, and iteration gives the same at every nonzero $t$. On a fixed compact interval $[u,au]$ with $u>0$, the maximum is strictly below one. Iterating now gives $M(t)\le \exp(-c|t|^{\log_a d})$ for large $|t|$. In particular the $W_i$ and $S$ have smooth densities by Fourier inversion.

For the corresponding **finite** statement suppose that each of the two conditional size laws of $G$ has two consecutive values in its support. This will hold in every application. For $X(B_j)$ conditioned on either root state, write $M_j(v)$ for the larger of the two absolute characteristic functions at the unscaled argument $v$. The preceding convergence and bounded first absolute moments after scaling imply uniform convergence on compact sets of the centered and scaled characteristic functions, by equicontinuity. The phases before centering do not affect their moduli. Hence for some $J$ and $\rho<1$,

$$
 M_j(v)\le\rho\quad\text{if } j\ge J,\quad 1\le |vL_j|\le a .
$$

Increase $J$ so $1/|L_J|<\pi$. For $1\le |t|\le a^{h-J}$, take $\ell=\lfloor\log_a |t|\rfloor$, $j=h-\ell$ and $v=t/L_h$. Then $1\le |vL_j|<a$. Condition on everything strictly above the $D d^\ell$ copies of $B_j$ and on their root states. Their remaining contributions are independent. The conditional characteristic function of the total has modulus at most $\rho^{D d^\ell}$. For $a^{h-J}<|t|\le\pi|L_h|$, use instead the $D d^h$ terminal copies. Now $1/|L_J|<|v|\le\pi$, so $M_0(v)$ is bounded away from one by the consecutive-support assumption and compactness.

Both bounds still hold with **one copy omitted** when an extra tree is joined by a single edge to one specified vertex of one terminal copy. Conditional on the omitted copy and the exterior vertices, including the extra tree, the remaining copies have their original independent laws given their root states. This follows by conditioning on those exterior vertices as well. In these applications $D\ge2$, so omission costs at most a factor two in the exponent. For either graph we obtain an integrable bound, with all polynomial weights,

$$
 |\Phi_h(t)|\le K\exp(-c|t|^{\log_a d}),\qquad |t|\le\pi|L_h|,
$$

where $\Phi_h$ is the characteristic function after centering and dividing by $L_h$. The constants are independent of $h$.

## From curvature to a block

For the main construction take $c_h=Dm_h$. More generally use any centering for which $(X-c_h)/L_h$ converges in distribution to $S$ and the preceding Fourier bound holds. Let $f$ be the density of $S$, $P_h(k)=\Pr(X=k)$, $y=(k-c_h)/L_h$, and $F_h(k)=|L_h|P_h(k)$. Inversion of the integer law gives

$$
 F_h(k)=\frac1{2\pi}\int_{-\pi|L_h|}^{\pi|L_h|}
       e^{-ity}\Phi_h(t)\,dt.
$$

The first forward difference multiplied by $L_h$ inserts the factor $L_h(e^{-it/L_h}-1)$, tending to $-it$ and bounded by $|t|$ in modulus. The analogous backward difference gives the same limit. The centered second difference times $L_h^2$ inserts $2L_h^2(\cos(t/L_h)-1)$, tending to $-t^2$ and bounded by $t^2$. Dominated convergence applies to the absolute errors of the integrands, so the resulting approximations by $f(y), f'(y), f''(y)$ are uniform in $k$, even with alternating signs of $L_h$.

Writing the product difference as the value times the second difference minus the product of the two first differences proves

$$
 L_h^2\big(F_h(k-1)F_h(k+1)-F_h(k)^2\big)
 = f(y)f''(y)-f'(y)^2+o(1).
$$

On any fixed closed interval of positive length where the right-hand main term is positive, all corresponding ranks are therefore breaks for large $h$. The common weight $\lambda^{2k}$ and partition function cancel. There are $\Omega(a^h)$ consecutive such integers. This is why weak convergence by itself would not be enough.
