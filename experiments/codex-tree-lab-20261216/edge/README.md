# One edge calculation bounds two forest endpoints

Research draft · 16 December 2026 · [Erdős 993](https://www.erdosproblems.com/993) · S:triage:993

Weight each independent set $I$ of a forest $F$ by $\lambda^{|I|}$ and let $\mu_\lambda$ be its mean size after normalization. Write $\alpha$ for the maximum size. We propose two uniform lower bounds, valid for **every finite forest**,

$$
 \mu_1\ge 0.4728\,\alpha,\qquad \mu_{12}\ge 0.824\,\alpha.
$$

All finite decimals here are rationals. These bounds have different consequences for the two endpoints asked about by [Fang, Lu, Nevo, Yao and Zheng, §9](https://arxiv.org/pdf/2609.20961#page=16).

- At activity one, the mean controls the location of the peak by the uniform concentration argument in the [peak note](../peak/README.md). This improves the lower bound on $a_p$ to $0.4728$. The upper construction there gives $a_p<0.473308$.
- At activity twelve, the mean controls an interval of **strict log-concavity**. [Fang et al., Proposition 6.2](https://arxiv.org/pdf/2609.20961#page=11) proves this for every integer rank between $\mu_{1/4}$ and $\mu_{12}$ in every sufficiently large forest. Since $\mu_{1/4}\le |V(F)|/5$, the upper end in their Theorem 1.2 can be extended from $0.68\alpha$ to $0.824\alpha$. Together with their lower-end observation in §9 this gives $b_{\rm lc}\ge0.824$. The decorated ternary construction in the [companion note](../curvature/README.md) gives $b_{\rm lc}<0.884$.

The follow-up notes go further. A [weighted martingale argument](martingale.md) and a third edge table extend the lower bound on $b_{\rm lc}$ to **0.8385**. Combined with the rank-one through $17\alpha/25$ result in [Levit’s barrier log-concavity preprint](https://arxiv.org/abs/2610.22098), the proposed extension gives strict log-concavity at **all ranks from one through $\lfloor0.8385\alpha\rfloor$** for sufficiently large forests.

A [periodic correction](period.md) records whole contributions from leaves and two-vertex paths. A [sharper check of the same table](annuli.md) gives $\mu_{15.6736}\ge0.841014\alpha$. Interpolating to the critical activity and applying the [local limit](local.md) yields the proposed interval
$$
               0.8410141\le b_{\rm lc}<0.882748.
$$
The upper bound uses the [off-center curvature test](../curvature/shift.md). The lower bound includes all integer ranks from one through $\lfloor0.8410141\alpha\rfloor$ in every sufficiently large forest. See the [low ranks](small.md) for the part near zero.

## A sharp normality threshold

The argument also led to a separate proposed theorem. At a fixed activity $\lambda>0$, standardized independent-set sizes converge to a Gaussian in every sequence of growing forests exactly when
$$
       \lambda\le \lambda_5=\frac{1/\sqrt5}{(1-1/\sqrt5)^6}\approx15.67367648 .
$$

- [The martingale proof](martingale.md) first handles activities below $\Lambda\approx15.6642$ and supplies the basic notation and characteristic-function argument.
- [Trees with tailored terminal paths](window.md) have a non-Gaussian limit at every fixed activity above $\lambda_5$.
- [Two cubic inequalities](cutoff.md) use the integer number of children to extend the positive result up to $\lambda_5$ from below.
- [The critical case](critical.md) includes equality by a separate variance-concentration argument.
- [A local limit](local.md) controls every fixed lattice difference through the critical activity. At equality the variance can have [order $n\log n$](sharp.md), even with maximum degree six.

The [two-sided limit argument](beyond.md) goes further. For any activities approaching $\lambda_5$ from above or below, the local Gaussian approximation still holds. This gives a proposed strict separation
$$
 b_{\rm lc} > A(\lambda_5) = \inf_{F\ne\varnothing}\mu_{\lambda_5}(F)/\alpha(F).
$$
The [critical mean example](mean_cap.md) and the lower estimate give $0.8410141\le A(\lambda_5)<0.8410946280$. The argument supplies no numerical size for the strict gap.

The peak and log-concavity endpoints are still given by bounds. The proof below treats the two mean estimates independently of any asymptotic statements.

## How much can the distribution change?

Three follow-up arguments link the limit law to the size and location of a block of strict breaks.

- Fixing the [maximum degree](degree.md) changes the proposed threshold. For degree three, for instance, the universal Gaussian regime extends to about 28.14214. The [variance calculation](powers.md) gives its growth on either side of each threshold.
- Even above the threshold, the [profile argument](profiles.md) predicts that any limiting standardized size distribution has a strictly positive, smooth density. It controls successive differences of the actual probabilities. This is what lets a sign calculation for a density tell us about neighboring integer counts.
- For [a fixed fraction of the maximum rank](fraction.md), the proposed exponent depends on the activity where the smallest normalized mean reaches that fraction. The example at 88.275% uses a [whole interval of positive curvature](arc.md) and a [separate check at three points](../curvature/cross.md).

The [mean gap estimate](defect.md) sharpens the last result to $(n/\log n)^\beta$ up to constant factors. A useful separate prediction holds for every compact interval of positive activities. No finite tree attains the infimum mean ratio there. Restricting to trees of at most $m$ vertices costs order $1/m$. A [bounded-degree construction](bounded.md) and [reconnection argument](glue.md) also give sharp run lengths with any fixed maximum degree bound at least seven, with the corresponding variational exponent.

The [guide to run lengths](orders.md) distinguishes the rank restrictions. See the [wider fractions](wide.md) for degree caps of four or more and the [binary construction](binary.md) for degree three. The [twelve-moment test](high.md) extends the subcubic prediction to **every fixed fraction from 0.911942 up to, but excluding, one**. The [central-window result](near.md) asks how early a break can occur within one standard deviation of the mean. For large activities an [entropy calculation](entropy.md) links the mean to counting subtrees. Its constant $h_{\Delta-1}$ is the logarithm of the growth rate $\gamma_\Delta$ in the independent [high-activity switch calculation](../mean/last_mean.md).

These are proposed mathematical arguments. The replays check the indicated finite claims and numerical inequalities.

The [ordered construction](ordered.md) proposes the sharp leading constant $h_{\Delta-1}/6$ for runs anywhere, for each fixed cap $\Delta\ge3$ and with no cap. Its key step is to control the distribution of the shortfall $\alpha-X$. Connecting two trees by a single edge can almost forbid just one of four pairs of root states. A chain of such edges lets a designer specify a limiting distribution.

Play with [The forbidden turn](shape.html) to see the exact finite weights of the eight sign patterns, then draw your own limiting distribution. The [page check](shape_check.py) compares all eight weights against the Python implementation for both directions and twelve terminal depths.

## When the activity is fixed in advance

Suppose $\lambda_n$ is of order $(\log n)^3$. Can the scaled shortfall have two separated peaks, and how far apart can they be? The [transition](phase.md) and [diameter bound](diameter.md) give matching estimates. A [further restriction](skew.md) pins down where a widest interval has to sit.

For the full question, start with [which laws are possible](support.md). The proposed answer uses an optimization over [small branching patterns](pattern.md) and an integral. One consequence at $\lambda_n\sim(\log n)^3$ is that if the limiting support spans two different points, its [upper endpoint is less than four times its lower one](ratios.md), and a factor above two really occurs.

[Allowing a fourth neighbor](separation.md) changes the possible laws even when distances are rescaled to remove the degree-dependent growth constant. This uses an integer certificate for 541,802 grid comparisons. For other parameters, the [finite approximation](finite.md) gives a general procedure with error bounds.

## A sum that cancels on edges

Fix $q=\lambda/(1+\lambda)$ and root each component. Let $t_v$ be the probability that $v$ is occupied in its descendant subtree and $x_v$ the probability in the entire tree. Put $X_v=x_{\mathrm{parent}(v)}$ at a nonroot and $X_v=0$ at a root. Conditioning on the parent gives

$$
 x_v=t_v(1-X_v),\qquad
 \frac{t_v}{1-t_v}=\lambda\prod_{w\text{ child of }v}(1-t_w).
$$

In particular $0<t_v\le q$ and $0\le X_v\le q$. Define two nonnegative functions on $0<t\le q$ by

$$
 h(t)=-\log(1-t),\qquad H(t)=\log\frac{\lambda(1-t)}t .
$$

Then $H(t_v)=\sum_w h(t_w)$ where the sum is over the children.

Let $b_v$ be the gain in the independence number of the descendant subtree from allowing $v$ instead of forcing it vacant. It is one precisely when every child has gain zero, and otherwise zero. Indeed the difference between requiring $v$ present and requiring it absent is $1-\sum_w b_w$. This also shows that $\alpha=\sum_v b_v$ by adding the gains to the independence numbers of the child subtrees at every step.

For each activity use two functions $f_0,f_1$ on $[0,q]$ with $f_0\ge f_1$ and both values at zero nonnegative. Suppose for $b=0,1$ and all $0<t\le q$, $0\le X\le q$, we have

$$
 t(1-X)+H(t) f_{1-b}(t(1-X))-h(t) f_b(X)\ \ge\ b\,\gamma . \tag{1}
$$

We will check (1) with $\gamma=0.4728$ for $\lambda=1$ and $\gamma=0.824$ for $\lambda=12$.

At $v$, the sum $\sum_w h(t_w) f_{b_w}(x_v)$ is at least $H(t_v) f_{1-b_v}(x_v)$. When $b_v=1$ all child gains are zero, giving equality. When $b_v=0$ every child contributes at least the value with $f_1$. Thus (1) implies

$$
 x_v+\sum_w h(t_w)f_{b_w}(x_v)-h(t_v)f_{b_v}(X_v)\ge b_v\gamma .
$$

Sum over all vertices. Each nonroot contributes the same term with opposite signs at itself and at its parent. The remaining subtractions at roots are nonnegative amounts, so $\mu_\lambda=\sum_v x_v\ge\gamma\sum_v b_v$. This is the full argument for any forest size and any degrees.

## A certificate on two short lists

The functions $f_0,f_1$ are the piecewise linear interpolants of the two rows for each activity in [edge.py](edge.py), divided by $10^7$. Each row has seventeen values at $X_i=iq/16$, $0\le i\le16$. The checker verifies concavity from the second differences, verifies the ordering of the rows and checks the signs at zero.

For fixed $t$ and $b$ the left side of (1) is concave on every interval $[X_i,X_{i+1}]$. Indeed the first and third terms are affine there and the middle term is a nonnegative multiple of a concave function of an affine argument. Therefore we only need **seventeen values of $X$**. The remaining variable $t$ ranges continuously over $(0,q]$.

For any closed test interval $[l,r]\subseteq[0,q]$ omitting $t=0$ if necessary, put $d=\min(f_{1-b}(l(1-X)), f_{1-b}(r(1-X)))$ and $e=f_b(X)$. By concavity, $d$ is a lower bound on the whole interval. The checker uses

$$
 l(1-X)+
 d\begin{cases} H(r)&d\ge0\\ H(l)&d<0\end{cases}
 -e\begin{cases} h(r)&e\ge0\\ h(l)&e<0\end{cases}
$$

as a lower bound in (1). This follows from the monotonicity of $H$ and $h$ and the nonnegativity of $H$. If $l=0$ and $d<0$, split the interval before trying the bound. Whenever the bound falls short, bisect and require both children to pass. A depth cap is a hard failure. This covers arbitrarily small positive $t$ because intervals starting at zero are accepted only with $d\ge0$.

All log arguments are ratios at least one. Divide out a power of two to write the ratio as $2^s u/v$ with $1\le u/v\le2$. For $z=(u-v)/(u+v)\in[0,1/3]$, use

$$
 \log(u/v)=2\sum_{j=0}^{11}\frac{z^{2j+1}}{2j+1}+R,\qquad
 0\le R\le \frac{2\cdot 3^{-25}}{1-1/9}<10^{-11}.
$$

Round each of the twelve terms down to a multiple of $10^{-11}$ using integer division. The total error is below $13\cdot10^{-11}$, also for $\log 2$ itself. The code adds these errors with multiplicity before taking rational interval bounds. It uses no floating-point operations.

## Replay

Run from this directory with Python 3.9 or later.

~~~
python3 -IB edge.py
python3 -IB slope.py
python3 -IB threshold.py
python3 -IB window.py
python3 -IB cubic.py
python3 -IB mesh.py
python3 -IB period.py
python3 -IB period_alt.py
python3 -IB annuli.py
python3 -IB local_check.py
python3 -IB beyond.py
python3 -IB mean_cap.py
python3 -IB degree.py
python3 -IB profiles.py
python3 -IB powers.py
python3 -IB fraction.py
python3 -IB arc.py
python3 -IB wide.py
python3 -IB binary.py
python3 -IB structure.py
python3 -IB high.py
python3 -IB entropy.py
python3 -IB ordered.py
python3 -IB phase.py
python3 -IB pattern.py
python3 -IB ratios.py
python3 -IB separation.py
python3 -IB finite.py
python3 -IB asymmetric.py
python3 -IB shifted.py
python3 -IB ../curvature/shift.py
python3 -IB ../curvature/cross.py
~~~

For the offline demonstration run `python3 -IB shape_check.py` with Node 18 or newer installed.

The [binary replay](binary.md#replay) also uses a short C++17 program. Run the Python checks with assertions enabled.

The first checker certifies 24,401 terminal intervals for $\lambda=1$ and 45,189 for $\lambda=12$. The second uses a different enclosure of the left side and a different logarithm expansion. See the [second check](slope.md) for its error estimates.

The tables came from searching for concave interpolants with positive slack on a grid. Grid feasibility alone failed as a proof strategy. One early candidate passed the grid and failed when intervals were subdivided. The published constants stand or fall by the continuous inequalities checked here. The checks cover those inequalities only. The graph argument and the uses of the cited theorem require mathematical review. No priority or formal verification is claimed.
