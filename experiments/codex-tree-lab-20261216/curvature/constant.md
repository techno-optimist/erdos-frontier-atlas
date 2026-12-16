# Three wide uniforms and fourteen narrow ones

Here are three changes to the [lower construction](runs-lower.md). Together they strengthen the proposed lower constant at **every** sufficiently large order to
$$
  \liminf_{n\to\infty}\frac{R_3(n)\log\log n}{n}
       \ \ge\ \frac{\log 26}{240}>0.01357 .
$$
The [upper constant](runs-upper.md) is $(\log 2)/6$. The changes are independent of that argument. We keep the notation and the eight proof steps of the lower construction. The constants in estimates below may depend on three fixed integers $D,K,s$, chosen before the height $h$ tends to infinity.

## 1. Use more of the interval with positive curvature

Keep seventeen families of successively shorter trees. Start three of them at $\ell=2$ and the other fourteen at $\ell=K$ for a fixed $K\ge8$. Every family still stops at $\ell=\lfloor h/2\rfloor$.

The three wide limiting uniforms have half-width $u=3/4$, so the main shift $3/2$ equals $2u$. The sum $V$ of the narrow uniforms has mean zero and $|V|\le\delta=42\cdot2^{-K}$. For the moment ignore $V$. In the overlap of the translated tails of the three wide uniforms the density is
$$
   \frac{(u+x)^2+(u-x)^2}{4(2u)^3}
        =\frac{u^2+x^2}{2(2u)^3},
        \qquad |x|\le u .
$$
This uses the same simplex calculation as `5 of the lower construction, now in three dimensions. Restoring $V$ averages this expression at $x-V$. For $|x|\le u-\delta$ we therefore have
$$
    f(x)=c\,(b+x^2),\qquad b=u^2+E V^2,\qquad c=1/[2(2u)^3].
$$
Consequently $ff''-(f')^2=2c^2(b-x^2)>0$ on this whole closed interval. The density has two continuous derivatives there, including at the ends, by the smoothing from the extra uniforms.

The intermediate-frequency estimate of `6 holds for a family starting at any fixed index $r$. In choosing $\ell_0$ replace the lower limit five by $r$, and replace the lower bound on $T$ by $t_0^{1/5}/2^r$. All seventeen families still contribute decay of order $|t|^{-1/5}$ apiece. Keeping all seventeen is what permits us to reuse the weighted inversion estimates.

## 2. Use a more efficient terminal

Let $R_0=P_2$ and $R_{i+1}=J(J(R_i,R_i))$ with disjoint copies. Each $R_i$ has equal maximum independent-set sizes in the two root states. This follows by the argument in `1 of the lower construction. Indeed, if the top root is occupied, its child is vacant and both copies are unrestricted. Otherwise taking the child gives the same size, since both copy roots may stay vacant at no cost.

At large $\lambda$ the root odds converge to $\rho_i$, with
$$
   \rho_0=1,\quad \rho_{i+1}=(1+\rho_i)^2 .
$$
The error for each fixed $i$ is $O(1/\lambda)$ by the root recursion, or by comparing the leading terms in the two partition polynomials. Thus $R_2$ has 14 vertices, limiting odds 25, and expected shortfall from the maximum of order at most $1/\lambda$ in each root state.

Keep $G_0$ and the marked joining vertex $z$. Replace each use of $P_2$ in the definition of $G_j$ by $R_2$. The cost is now 16 vertices per step. In (1) of the lower construction we have $w=26+O(1/\lambda)$. For
$$
   m_0=1,\qquad m_j=26(1+m_{j-1})
          =\frac{51\cdot26^j-26}{25}
$$
we again have $u_j=m_j+O(m_j^2/\lambda)$ on the needed activity interval. To see the upper estimate explicitly, $R_0$ has odds below one and the finite-activity update for $R_i$ is at most the square of one plus its previous odds. Thus $w\le26$ and $u_j=O(m_j)$. The errors sum as $\sum_{i\le j}26^{j-i}m_i^2=O(m_j^2)$. Both conditional maximum sizes still agree and both conditional shortfalls are $O(m_j/\lambda)$ by the same induction, since the intermediate child has vacancy probability at most $w(1+u_{j-1})/\lambda$. All terminal maxima still avoid $z$.

Choose $k=\lceil\log_{26}h\rceil+D$ with $D\ge0$ fixed. The activity bracket (3) and all orders of magnitude in (4) are unchanged. Also
$$
                \liminf p^h\ge \exp(-26^{-D})
$$
because $m_k\ge26^D h$, $r=m_k+O(1/m_k)$, and $-\log p=\log(1+1/r)\le1/r$. In the last high-frequency estimate of `6 use one copy of $P_2$ at the bottom of the last $R_2$ inside each terminal. Conditioning on all vertices outside the selected paths gives exactly the two Bernoulli laws used there.

## 3. Fill the gaps between consecutive heights

Fix $s\ge2$. In **each** branch $B_j$ of every $T_j$, look at the $2^s$ copies of $B_{j-s}$ starting at depth $s$. Replace exactly $b_0$ of them by $B_{j-s+2}$, using
$$
       0\le b_0\le\lfloor 2^s/3\rfloor,\qquad
       F=1+3b_0/2^s .
$$
Use the same $b_0$ everywhere. We only need $j\ge\lceil h/2\rceil>s$. The upper levels have unchanged odds. The number of terminals per branch becomes $F2^j$. Since the nonterminal part is a full binary tree down to these terminals, the new order of $T_j$ is
$$
                         3(16k+8)F2^j-2 .
$$

For centering always take the actual mean before joining. The new normalization is $F L_h$ for the whole construction and $F L_j$ for a component $T_j$. To check (6) with that normalization, condition on the root state $i$ in a branch and expose the first $s$ levels. With probability $1-O_s(1/h)$ the states alternate perfectly on these levels. On that event each depth-$s$ state minus $q$ equals $(-1)^s(i-q)+O(1/h)$. Otherwise the discrepancy is bounded, giving $L^2$ error $O_s(h^{-1/2})$.

Apply (5) to each of the $2^s$ unchanged or extended lower subtrees, centered as there with marginal $q$. Adding their normalized main terms gives the factor
$$
      \frac{(2^s-b_0)+a^2 b_0}{F a^s}=1+O_s(1/h).
$$
The finitely many upper vertices contribute exponentially little after scaling. Thus (6) holds uniformly for the modified branches combined in $T_j$, since all their lower heights are at least $h/2-s$. The ratios of scales between different components remain $(-a)^{-\ell}$. This proves (9) for the new uniforms and normalization, as well as the coupling needed at intermediate frequencies.

For larger frequencies use one depth-$s$ subtree in an untouched branch, also conditioning on its root and the vertices above it. Its height $H$ is $h-s$ or $h-s+2$. With $v=t/(F L_h)$ the new frequency $|vL_H|$ is between two positive constant multiples of $|t|$. If $|vL_{j_*+1}|\le1$, the same choice $1\le|vL_j|\le a$ is available below height $H$ for $|t|\ge h^{5/4}$. This gives at least $c_s|t|$ disjoint copies of $B_{j+1}$. Otherwise the last path argument uses $2^H$ copies, still a fixed fraction or more of $2^h$. Thus (11) and the lattice transfer apply. Joining along the path is unchanged and every vertex still has degree at most three.

## 4. The constant at arbitrary order

Set
$$
      A_K=1+3\sum_{\ell=2}^\infty 2^{-\ell}
             +14\sum_{\ell=K}^\infty 2^{-\ell}
          =5/2+28\cdot2^{-K}.
$$
Include one new path vertex for every component when computing the minimum order needed for height $h$ and multiplier $F$. This minimum is
$$
      N(h,F)=(48 A_K+o(1)) k F2^h.
$$
The error is uniform over the finite grid of $F$. For a large prescribed $n$, choose the largest $h$ with $N(h,1)\le n$, then the largest grid point with $N(h,F)\le n$. Fill up to $n$ by lengthening the joining path. The next grid point differs by $3/2^s$. At the final grid point use $N(h+1,1)$ and $k(h+1)/k(h)\to1$, since $2-F<3/2^s$. In either case
$$
             n\le(48 A_K+o(1)) k (F+3/2^s)2^h.
$$
The path estimates of ``4 and 8 still apply. The rank shortfall of the components is $(A_K/2+o(1))F2^h$, since an extra two levels preserve the alternating gains below each cut and the upper $s$ levels add only a bounded error per branch. In particular the entire interval considered is at distance $\Theta(n/\log\log n)$ below the independence number.

The interval supplies at least $2(u-\delta)F|L_h|-1$ consecutive strict breaks and $\log\log n\sim k\log26$. Hence
$$
  \liminf_{n\to\infty}\frac{R_3(n)\log\log n}{n}
     \ \ge\ \frac{2(u-\delta)\exp(-26^{-D})\log 26}
                      {3\cdot48 A_K(1+3/2^s)} .
$$
This holds separately for every sufficiently large fixed $K,s,D$. Sending these three constants to infinity proves the displayed claim at the start. There is no exchange of a nonuniform error estimate with the height limit.

[Exact checks](constant.py) cover the small root recursions, the mixed branch sizes, the curvature polynomial and the grid of attainable multipliers. They supplement the asymptotic proof.
