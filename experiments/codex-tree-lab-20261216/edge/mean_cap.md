# How far can a bound using the critical mean reach?

Let $A(\lambda_5)$ be the infimum of $\mu_{\lambda_5}/\alpha$ over finite nonempty forests, where $\mu_\lambda$ is the mean size under weights $\lambda^{|I|}$ and $\alpha$ is the largest independent-set size. The critical activity is
$$
              \lambda_5=r(1+r)^5,\qquad r=(1+\sqrt5)/4 .
$$

We get
$$
           0.8410141\le A(\lambda_5)<0.8410946280 .
$$

The lower bound uses [the periodic chord estimate](annuli.md) and [variance interpolation](local.md). The upper bound is a single explicit tree. The width is below $0.000081$.

This limits any strategy whose sole numerical input is a uniform lower bound on the critical mean divided by $\alpha$. It is **not** an upper bound on the true log-concavity endpoint. Indeed the [two-sided local limit](beyond.md) gives $b_{\rm lc}>A(\lambda_5)$ without quantifying that strict gap.

## The example

Start from a single vertex. For each integer $k$ in the following list in order, replace the current tree by a fresh root adjacent to the roots of $k$ disjoint copies.
$$
             1,\quad4,\quad3,\quad4,\quad5,\quad3,\quad10,\quad3,\quad12,\quad4 .
$$
There are $2{,}446{,}757$ vertices, $\alpha=1{,}319{,}089$ and the maximum degree is 13. For this tree we verify
$$
               0.8410946279<\mu_{\lambda_5}/\alpha<0.8410946280 .
$$

At a step with $k$ children let $b$ be the old root vacancy probability, $m$ the old unconditional mean and $z$ the old mean conditional on vacancy. Choosing the new root forces every old root vacant. Thus the exact recursions are
$$
 b'=\frac1{1+\lambda b^k},\quad z'=km,\quad
 w'=1+kz,\quad m'=b'z'+(1-b')w',
$$
where $w'$ is the mean given that the new root is occupied. The corresponding maximum sizes satisfy $\alpha'_0=k\alpha$ given vacancy and $\alpha'=\max(\alpha'_0,1+k\alpha_0)$ overall.

## Replay

Run `python3 -IB mean_cap.py`. [The checker](mean_cap.py) brackets $\sqrt5$ by squaring rational endpoints and evaluates the full recursion at the resulting lower and upper activities. The mean is increasing in activity since its derivative with respect to log activity is the variance. The two calculations thus sandwich the desired mean.

The checker starts from an empty branch with vacancy probability one, mean and maximum size zero. One initial step makes the singleton. Each probability and mean is enclosed in units of $10^{-24}$. The vacancy update is decreasing in $b$ so the input endpoints are used in reverse order. Products in the mean update are nonnegative and are enclosed separately. Integer floor division and ceiling division round outwards. No full independence polynomial is needed.
