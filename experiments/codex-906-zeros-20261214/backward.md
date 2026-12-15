# Passing local modulus estimates to earlier derivatives

This lemma uses only an upper bound for the earlier derivative
and near equality for a later one. The derivative gap can be
arbitrarily large. It also works at the original order zero.

Fix $p>2$, $\beta=1-1/p$, $\gamma=1/2-1/p$. Write $F_j=f^{(j)}$
for an entire function $f$. The **total** Taylor index $k>j$
may be real. Define $m_j=m_j(k)=k-j$ and
$$
 \begin{aligned}
 r_j(k)&=m_j k^{-\beta},\\
 H_j(r)&=\sup_{x\ge0}\{\beta[(j+x)\log(j+x)-(j+x)]
                          -(x\log x-x)+x\log r\}.
 \end{aligned}
$$
Use $0\log0=0$. At $r=r_j(k)$ the maximizer is $x=m_j$, hence
$$
 \begin{aligned}
 H_j(r_j(k))
 &=\beta(k\log k-k)-(m_j\log m_j-m_j)+m_j\log r_j(k)\\
 &=\beta j\log k+k/p-j,\\
 H_j'(r_j(k))&=k^\beta,\qquad
 k^{-\beta}/p\le r_j'(k)\le k^{-\beta}.                          \tag{1}
 \end{aligned}
$$
Let $0\le j\le N<k$ and put
$$
 w_j(k)=\sqrt{m_j}\,k^{-\beta}\log k,\qquad
 W_{j,N}(k)=\frac{m_j}{\sqrt{m_N}}k^{-\beta}\log k .
$$
In particular $W_{j,j}=w_j$. Throughout $k\to\infty$ and
$m_N/\log^2 k\to\infty$. Error constants are uniform. The orders
and functions can vary with $k$.

Say $z$ has a **nearby high value** for $F_j$ at width $W$ if
some $u$ satisfies
$$
      |u-z|\le C W,\qquad
           \log|F_j(u)|\ge H_j(|u|)-C\log^2 k .                  \tag{2}
$$
The lower bound uses the actual radius of $u$. We assume the upper
estimate for $F_j$,
$$
                \log|F_j(v)|\le H_j(|v|)+C\log^2 k,              \tag{3}
$$
at all angles and radii $|v|=r_j(K)$ with
$|K-k|\le m_j/2$. Section 4 gives a convenient sufficient condition.

**Backward transfer.** If (2) holds for $F_N$ at
$r_N(k)e^{i\theta}$ with width $w_N(k)$, it holds for $F_j$ at
$r_j(k)e^{i\theta}$ with width $W_{j,N}(k)$, allowing a different
constant in (2). No upper restriction on $k/N$ is needed.

**From high values to zeros.** Fix a width $W$ satisfying
$$
               w_j(k)\le W=o(r_j(k)).
$$
Suppose (2) holds for $F_j$ with this width on every circle
$r_j(K)$ for
$$
           |K-k|\le l(k)\,W k^\beta,\qquad l(k)\to\infty.        \tag{4}
$$
One may always shrink $l$ to have $l W=o(r_j(k))$.
Then
$$
        \sup_{|z|=r_j(k)}\operatorname{dist}(z,Z(F_j))=O(W).     \tag{5}
$$
Thus for $W=W_{j,N}$ one can apply backward transfer at each $K$
in (4), provided $K-N\asymp k-N$ and the later-order hypotheses
hold throughout the window. For the direct choice $j=N$ the window
needed in (4) is only $l(k)\sqrt{m_N}\log k$ in index units.

## 1. The Cauchy circle

There is nothing to prove for $j=N$. For $j<N$ take $u$ as in
(2) for $F_N$ at width $w_N(k)$. Write $u=s e^{i\phi}$,
$s=r_N(K)$. By (1), $K=k+O(\sqrt{m_N}\log k)$, so $K-N\sim m_N$.
Set
$$
         d=N-j,\qquad a=d K^{-\beta},\qquad R=s+a=r_j(K).
$$
Cauchy's formula for $F_j^{(d)}(u)$ gives a point $v$ on
$|v-u|=a$ with
$$
 \begin{aligned}
 \log|F_j(v)|&\ge H_N(s)+d\log a-\log(d!)-C\log^2 k\\
             &\ge H_j(R)-O(\log^2 k).
 \end{aligned}                                                  \tag{6}
$$
Use (1) and $\log(d!)=d\log d-d+O(\log(d+1))$. Since $|v|\le R$,
this is the required lower bound at the actual radius.

In fact $R-|v|=O(k^{-\beta}\log^2 k)$. Apply (3) on the circle
of radius $R-D k^{-\beta}\log^2 k$ with a sufficiently large fixed
$D$. By (1) its index is $K+O_D(\log^2 k)$ and the decrease of
$H_j$ from radius $R$ is at least $(D/2)\log^2 k$ for large $k$.
The maximum modulus principle and (6) therefore exclude its interior.
Now
$$
              |v-R e^{i\phi}|^2=\frac{a}{s}(R^2-|v|^2)
$$
gives $|v-R e^{i\phi}|=O(W_{j,N}(k))$, since $a/s=d/(K-N)$
and $R\sim m_j k^{-\beta}$. Finally
$|e^{i\phi}-e^{i\theta}|=O(w_N(k)/s)$,
$R/s\sim m_j/m_N$ and $R-r_j(k)=O(w_N(k))$.
This proves backward transfer. Only the upper bound at the inner
circle used above is needed in this step.

## 2. Why a zero must be nearby

Suppose (5) fails and choose centers $z_k$ of modulus $r=r_j(k)$
whose distances to the zero sets divided by $W$ tend to infinity.
Choose $L=L(k)\to\infty$ so slowly that $L=o(l)$, $LW=o(r)$
and $LW$ is little-$o$ of the given distances. Put $b=LW/r$.
The functions
$$
 U_k(v)=\frac{\log|F_j(z_k e^{bv})|-H_j(r)-m_j b\Re v}
                   {m_j b^2}
$$
are harmonic on $|v|\le2$ since these points stay within $O(LW)$
of $z_k$. They are in the range of (3) and (4) by (1), and
$m_j b^2\ge L^2\log^2 k$.

In the variable $\log r$ the first two derivatives of $H_j$ at
$r_j(k)$ are
$$
                      m_j,\qquad Q^2=\frac{m_j}{1-\beta m_j/k}.
$$
The third derivative is $O_p(m_j)$ throughout the charts by
differentiating again, since $d k/d\log r=Q^2$ and the nearby
indices differ from $k$ by $o(m_j)$. Pass to a subsequence with
$Q^2/m_j\to A\in[1,p]$. Taylor's theorem and (3) give
$$
                    U_k(v)\le\tfrac12 A(\Re v)^2+o(1)
$$
uniformly on the disk. At each $|v|\le1$, (2) and (4) give
$v'=v+O(1/L)$ with $U_k(v')\ge A(\Re v')^2/2-o(1)$.
Indeed the local logarithmic coordinate changes by
$O(W/(br))=O(1/L)$, and the deficit becomes $O(1/L^2)$.

The positive harmonic functions $3p+1-U_k$ are therefore bounded
at points tending to zero. Harnack's inequality gives local bounds
on the disk and interior derivative estimates give equicontinuity
on compact subsets. A locally uniform subsequential limit of $U_k$
must equal $A(\Re v)^2/2$ on the unit disk. This is impossible
since that function has Laplacian $A>0$. This proves (5).

## 3. Windows at the start and far from the start

Here are useful specializations, assuming (3) at the orders in use.

* Suppose nearby high values for $F_N$ with width $w_N$ are
  available at every angle and every total index $N+m$ for
  $(\log N)^{10}/2\le m\le3N^a$, where $0<a<1$ is fixed and
  $N\to\infty$. For $(\log N)^{10}\le m\le2N^a$ use (5) directly
  with $j=N$, $W=w_N$, $l(k)=\log k$. The distances are
  $O(\sqrt m\,N^{-\beta}\log N)=o(N^{-\gamma})$. For
  $0\le m<(\log N)^{10}$ move to the circle at $m=(\log N)^{10}$
  at cost $O(N^{-\beta}(\log N)^{10})=o(N^{-\gamma})$.

* Suppose $j<N$ and $k-N\ge N^a/2$, $2/p<a<1$. Then
  $m_N\gg k^a$ and
  $$
           W_{j,N}(k)\ll k^{1/p-a/2}\log k=o(1).
  $$
  This is the width for transfer at each such index. In particular
  for $k\ge1.001N$ the sharper bound $O(k^{-\gamma}\log k)$
  holds. If $a>2/3$ also, the index window (4) with
  $W=W_{j,N}$, $l(k)=\log k$ has half-length
  $O(k^{1-a/2}\log^2 k)=o(m_N)$, so throughout the window the
  widths remain comparable. Whenever the later-order estimates
  hold there, (5) applies. A margin in the frequency range of the
  estimates is needed at an endpoint. For instance starting the
  later-order estimates at $m_N=N^a/3$ suffices on that side.
  If $j$ grows as well, these bounds are $o(j^{-\gamma})$
  provided $j^\gamma k^{1/p-a/2}\log k=o(1)$.

* The implication (2)–(5) includes fixed $j$, in particular $j=0$.
  At order zero, (2) throughout (4) and (3) also give
  $\log M_f(k^{1/p})=k/p+O(k^\beta W+\log^2 k)$.
  Indeed take (2) on an inner circle of radius
  $k^{1/p}-2(C+1)W$, then use (1) and the maximum modulus principle.
  If these bounds hold at every sufficiently large $k$ with
  $W=o(k^{1/p})$, this proves regular growth $\log M_f(r)\sim r^p/p$.

## 4. An upper bound from coefficients

A sufficient global hypothesis for (3) is
$$
 f(z)=\sum_{q\ge0} d_q z^q/(q!)^{1/p},\qquad
             |d_q|\le\exp(C\log^2(q+2)).
$$
For $r=r_j(k)$, every term of $F_j$ up to total index $D k$ is
bounded by $\exp(H_j(r)+O_D(\log^2 k))$ by Stirling and the
definition of $H_j$. For larger indices majorize by the given
coefficient envelope. The ratio of successive factorial parts is
$r(q+1)^\beta/(q+1-j)\le2D^{-1/p}$ for $q\ge D k$, $D\ge2$,
and that of the envelopes tends to one. Choose $D$ large in
terms of $p$ to sum the geometric tail. This proves (3), also for
all the indicated $K\asymp k$.

## 5. Corollary for a logarithmic deficit

In the zero estimate of Section 2 one may replace the loss
$C\log^2 k$ in both (2) and (3) by $C\log k$, assuming
$m_j/\log k\to\infty$ in place of the earlier condition. Then the
admissible widths extend down to
$$
       W=\sqrt{m_j}\,k^{-\beta}\sqrt{\log k}.
$$
Indeed the sole use of the earlier minimum width was
$m_j b^2\ge L^2\log^2 k$ in the harmonic normalization. The new
lower bound $m_j b^2\ge L^2\log k$ still makes both errors
$O(1/L^2)$ after division. For $m_j\ge(\log k)^{10}$ one can,
for instance, take the index half-length in (4) to be
$\sqrt{m_j}(\log k)^{3/2}$.

More generally suppose that for every sufficiently large real
$k$, at all orders $0\le j\le k-3$, every point of modulus $r_j(k)$
has a high value with this smaller width and logarithmic loss,
and the upper estimate holds with logarithmic loss. Then at all
large indices $k$, including $0\le m_j=k-j<3$, one has
$$
 \sup_{|z|=r_j(k)}\operatorname{dist}(z,Z(F_j))
       = O\big(k^{-\beta}(\log k+\sqrt{m_j\log k})\big).
$$
Take $r_j(j)=0$ here. To see uniformity, if the ratio were
unbounded, pass to a sequence where it tends to infinity.
If $m_j/\log k\to\infty$ along a subsequence, apply the preceding
argument with a sufficiently slowly growing window multiplier.
Otherwise $m_j=O(\log k)$. Move radially to the circle at
index $K=j+L\log k$ with $L\to\infty$ so slowly that
$L=o(k/\log k)$ and $L$ is little-$o$ of the diverging ratio.
By (1) this costs $O(L k^{-\beta}\log k)$, and the bound at the
new index costs $O(\sqrt L\, k^{-\beta}\log k)$. This is a
contradiction in either case.
