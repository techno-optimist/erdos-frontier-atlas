# The square-root logarithm in the perturbation estimate is sharp

Here is an optional variant of [the attainment construction](attainment.md).
For each $p>2$ and every fixed $L>0$ one can attain simultaneously
$$
 \begin{aligned}
 &\log M_f(r)=r^p/p+O(\log r),\qquad
   \liminf_j j^\gamma\rho_j(f)=B W_p,\\
 & L\ \le\ \limsup_j
     \frac{j^\gamma \rho_j(f)}{\sqrt{\log j}}<\infty .
 \end{aligned}
$$
The function may again be taken real with all zeros of every
derivative simple. This also shows that the general smoothing
assertion there for arbitrary polynomially bounded input sequences
cannot replace $\sqrt{\log j}$ by $o(\sqrt{\log j})$. It leaves
open the optimal limsup among examples attaining the lower limit.

Use the same $N$, $K=N^2$, $\beta=1-1/p$, $\gamma=1/2-1/p$ as
there. In each gap insert one deterministic block
$J\le i\le3J$ with $J=5K$, before adding the independent random
coefficients $(i+2)^{-A} V_i$. These new intervals are disjoint
from all original blocks and each other. Put
$$
 r=r_J(2J)=J/(2J)^\beta,\qquad
 a_l=r^l\,((J+l)!)^\beta/l!,\qquad
 d_{J+l}=\frac{a_J}{a_l}
          \frac{\binom{2J}{l}}{\binom{2J}{J}},\quad 0\le l\le2J .
$$
These $d_i$ lie in $(0,1]$. Indeed the ratio at $l$ to that at $l-1$
is $(2J-l+1)/(r(J+l)^\beta)$, greater than one through $l=J$
and less than one thereafter. As the new indices are above $4K$,
their contribution in the approximation of the $N$-th derivative
on $k\le2K$ is absorbed in the same exponential tail estimate.
At later lattice orders they disappear by differentiation. Thus
all conclusions of the attainment proof still hold for any
sufficiently large fixed $A$, including the upper bound in the
last display of the assertion.

In the $J$-th derivative the inserted block gives exactly
$$
        P(z)=\frac{a_J}{\binom{2J}{J}}\,(1+z/r)^{2J}.
$$
Fix $C=2^\beta L$. For $z=r(1+v)$ with
$|v|\le C\sqrt{\log J/J}$, the term estimate of Section 1 there
and $\binom{2J}J\le4^J$ give
$$
 \log |P(z)|\ge H_J(r)+J\Re v-O(J|v|^2+\log J)
                    \ge H_J(|z|)-D\log J
$$
for some fixed $D=D(p,L)$. The last inequality uses Taylor's
theorem in $\log r$, with first derivative $J$ at $r$ and
second derivative $O_p(J)$ throughout this disk.

At all these points the associated total index is $2J+o(J)$.
Earlier deterministic blocks disappear by differentiation and the
later ones have indices greater than $5J$ eventually. By the same
tail and perturbation bounds as (4) there,
$$
     |f^{(J)}(z)-P(z)|
        \le e^{H_J(|z|)}(J^{C_1-A}+e^{-cJ})
$$
with $C_1$ independent of $A$. Choose $A>D+C_1+1$ as well.
The disk is then zero-free. Its radius is
$r C\sqrt{\log J/J}=L J^{-\gamma}\sqrt{\log J}$, proving the
lower bound along these orders.
