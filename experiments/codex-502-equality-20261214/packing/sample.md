# Using a sampled center to rule out a wider range of ratios

Let \(v=n+1\), and let \(M\) points of \(\mathbb R^n\) have squared distances \(2m-2,2m\), for an integer \(m\ge2\). No sphere is assumed.

**Proposed bound.** With an absolute implied constant,
\[
                    M\ll v^2/m+v m^{4.43}.                      \tag{1}
\]
In particular \(M=o(n^2)\) if \(m\to\infty\) and \(m=o(n^{100/443})\). In combination with the [fixed-ratio theorem](packing.md) this gives
\[
     \max_{3\le m\le r(n)}g_m(n)=(1/6+o(1))n^2
               \quad\text{if }3\le r(n)=o(n^{100/443}).
\]
Indeed bounded subsequences are handled one integer at a time, and \(m=3\) attains the leading term. The sharp leading constant for fixed \(m\) needs that separate argument. The range here concerns an upper bound, without the structural conclusion of [power.md](power.md).

## 1. Obtaining a dense core

Call the short pairs edges, let \(A\) be the adjacency matrix, \(G=mI+A\), and \(J\) the all-ones matrix. Then
\[
    \operatorname{rank}G\le v+1,\qquad
    z^\top G z=\left\|\sum_i z_i x_i\right\|^2\quad(\sum_i z_i=0),
\]
by expanding the squared distances of the given points \(x_i\). For a probability vector \(c\) on them write \(\mu_c=\sum c_i x_i,\ b_i=(Gc)_i,\ q=c^\top Gc\). Thus
\[
        \langle x_i-\mu_c,x_j-\mu_c\rangle=G_{ij}-b_i-b_j+q.        \tag{2}
\]
For \(b_i\) constant on a set, those points lie on a common sphere. We will choose empirical probability vectors, taking advantage of the discrete list of possible values of \(b_i\).

**Spectral input.** For sufficiently large \(m\), a graph on \(w\) vertices with average degree \(d\ge c_0\max\{w/m,m^{5.43}\}\) for a fixed \(c_0>0\), and least eigenvalue at least \(-m\), contains an induced graph of order \(h\gg m^{4+\delta}\) with at most \(O(hm^{-2-\delta})\) missing neighbors per vertex. Here \(\delta>0\) is an absolute constant and the threshold may depend on \(c_0\).

This follows from Fredy Yip's [Corollary 8.12](https://arxiv.org/pdf/2610.01657v2#page=31) and [Lemma 10.8](https://arxiv.org/pdf/2610.01657v2#page=38). Here are details to handle constants in that application. The pair \((5.43,1)\) lies in the interior of his stable region. Fix a sufficiently small \(\epsilon>0\) so \((5.43-\epsilon,1+\epsilon)\) is still inside. With scale \(L=m\), the graph of average degree \(d\) gives the pair
\[
       \left(\log_m(c_{6.2}d),\ \log_m(w/(c_{6.2}d))\right)
                   \succeq (5.43-\epsilon,1+\epsilon)
\]
in [Definitions 7.4–7.6](https://arxiv.org/pdf/2610.01657v2#page=26). Thus the fixed interior pair belongs to the required lower closure. Corollary 8.12 gives an induced graph of size at least \(m^{4+\delta}\) and missing density at most \(m^{-2-\delta}\). Discard at most half its vertices by the average missing degree. Call the retained set a **core**. We use only the displayed size and missing-degree conditions.

All subsequent estimates are for sufficiently large \(m\). Bounded \(m\) follows from the [absolute bound](../README.md). We may suppose \(v\ge m^{4.43}\), since otherwise the absolute bound already gives (1), and may assume \(M>v m^{4.43}\).

## 2. A core and the points around it

For a core \(C\) take \(c\) uniform on \(C\). Let \(E\) be the adjacency matrix of missing edges there, with maximum degree \(s\). For \(j\in C\),
\[
    b_j=1+O((m+s)/h),\qquad q=1+O((m+s)/h).
\]
The centered Gram matrix of the core is the compression off constants of \((m-1)I-E\), of operator norm at most \(m+s\). An outside point relative to the centroid has squared norm at most \(m+2\). Thus by (2),
\[
 \sum_{j\in C}(G_{ij}-b_i)^2\ll m(m+s)+(m+s)^2/h .
\]
Indeed the vector of centered inner products has squared norm at most \((m+2)(m+s)\), and the corrections \(b_j-q\) have squared norm \(O((m+s)^2/h)\). The left side is \(h b_i(1-b_i)\). Consequently \(b_i\) is within
\[
            O(m(m+s)/h)=o(1/m)
\]
of either 0 or 1. Call all points with \(b_i>1/2\) near, including the core itself.

Each near point has only \(O(m^2)\) nonneighbors among the near points. Indeed (2) gives mutual inner products for distinct such points equal to \(G_{ij}-1+o(1/m)\), with squared norms \(O(m)\). If a near point misses \(r\) others, the sum of their centered vectors has squared norm at most \(O(mr)+o(r^2/m)\) and inner product at most \(-r/2\) with that point's centered vector. Cauchy–Schwarz gives the claim. The number \(k\) of near points satisfies \(k\ll v\), since \(G-J\) on them has trace \(k(m-1)\), squared Frobenius norm \(O(km^2)\), and rank at most \(v+2\).

In particular \(s=O(m^2)\). A second use of the variance estimate with this \(s\) gives \(b_i\ll m^3/h\) for every point outside the near set. This last estimate is \(o(1/m)\), sufficient below. Thus the sum of entries of \(G\) joining the core to all \(M\) points is
\[
                            O(hv+m^3M).                           \tag{3}
\]

## 3. Finding a large sparse subset

For a set of size \(w\) put \(p=\mathbf1^\top G\mathbf1/w^2\) with the matrix restricted to the set, including its diagonal. Fix \(\kappa=10^{-6}\). We first claim that any subset of size \(w\ge M/2\) with \(p\ge\kappa/m\) contains a core.

Let \(a_i\) be the row averages of this submatrix. Draw \(t=\lceil10^5m^2/\kappa\rceil\) points uniformly and independently in the set and take \(c\) their empirical distribution. We have
\[
 \mathbb E q\le p+m/t,\quad \mathbb E b_i=a_i,\quad
                 \operatorname{Var}(b_i)\le m a_i/t .
\]
The indices with \(a_i\ge .9p\) carry at least \(.1wp\) of the sum of row averages. For each, the chance that \(b_i<.8a_i\) is at most \(25m/(t a_i)<.001\). By Markov's inequality with probability at least .998 at least half their weight meets \(b_i\ge .8a_i\). Also \(q\le1.25p\) with probability above .19, and the probability of a repeated draw is \(O(t^2/w)=o(1)\). Choose all three successes at once.

The successful indices have \(b_i\ge .72p\), of total weight in \(b_i\) at least \(.04wp\). Since the draws are distinct, \(t b_i\) takes only integer values from 0 to \(t+m\). Thus on some class of size \(l\) with common \(b_i=b\) we have
\[
                    lb\gg wp/m^2\gg m^{5.86}.
\]
On this class \(G\) is a Gram matrix plus \((2b-q)J\) by (2), with \(2b-q\gg b\). In particular its short graph has least eigenvalue at least \(-m\) and average degree \(\gg lb\) for large \(m\). The proof of the spectral input in Section 1 requires only \(d\gg m^{5.43}\) and \(l/d\ll m\). Both hold here. This proves the claim.

Remove successive cores while the remaining set has size at least \(M/2\) and \(p\ge\kappa/m\). If we stop because of the density test, keep the remaining set. Otherwise take the union of the removed cores. By summing (3), with disjoint cores of size \(\gg m^{4+\delta}\), this union has
\[
             p\ll v/M+m^{-1-\delta}=o(1/m).
\]
In either case we have at least half the original points with \(p\le\kappa/m\).

## 4. Neighborhoods with the same sampled distance

Suppose we have a subset of \(w\gg M\) points with \(p\le\kappa/m\). Keep the at least \(w/2\) indices with \(a_i\le2p\). We will bound the degree of every vertex \(i\) of this retained short graph by
\[
               O\big(mv+(1+pm^2)m^{6.43}\big).                 \tag{4}
\]
Let \(S\) be any subset of its neighbors with \(|S|\ge C(1+pm^2)m^{6.43}\), for a sufficiently large absolute \(C\). We claim it contains a core.

Take a new empirical distribution on \(t=\lceil100m^2\rceil\) independent uniform draws from the **full** \(w\) points. We can ensure
\[
    q\le 1/(4m),\qquad b_i\le 40p,\qquad
            b_j\le40p\quad\text{for at least half the }j\in S .
\]
Indeed \(\mathbb E q\le p+m/t\), \(\mathbb E b_i,\mathbb E b_j\le2p\), and the three failure probabilities by Markov's inequality sum to less than one. The good \(j\)'s split into \(O(1+pm^2)\) classes by the integer \(t b_j\), also when there are repeated draws. On one such class \(W\) let \(b_j=b\). Its size is \(\gg |S|/(1+pm^2)\).

Project the centered vectors of \(W\) off \(x_i-\mu_c\). Since \(G_{ij}=1\) on \(W\), (2) implies
\[
 G_W\succeq\left(\frac{(1-b_i-b+q)^2}{m-2b_i+q}
                                  +2b-q\right)J
          \succeq\frac1{2m}J
\]
for large \(m\). The short graph on \(W\) thus has least eigenvalue at least \(-m\) and average degree at least \(|W|/(2m)-m\). Section 1 gives a core in \(W\).

To bound the whole neighborhood, repeatedly take such a core from the remaining neighbors and delete **all** near points of that core from the neighborhood. This removes \(O(v)\) at a time. There are at most \(2m\) steps. To see this, use a common origin at the centroid of the full \(w\) points. Let \(u_1,\ldots,u_r\) be the vectors from there to the successive core centroids, and \(y_i\) the centered vector of \(i\). Every core consists of neighbors of \(i\), while every member of a later core was outside the near set of each earlier one. Applying (2) with the uniform distribution on the \(w\) points gives
\[
 \|y_i\|^2\le m+p,\quad \|u_j\|^2\le1+o(1/m)+p,\quad
 \langle y_i,u_j\rangle\ge1-4p,\quad
 \langle u_j,u_k\rangle\le o(1/m)+p\quad(j<k).
\]
At \(r=2m\) the squared norm of \(y_i-\sum_j u_j\) is at most
\(m-r+o(m)+4\kappa m+O(1)<0\), impossible. This proves (4).

## 5. Concluding the bound

On the retained half the new density \(p'\), still counting the diagonal, satisfies
\[
 p'\ll \frac{mv+m^{6.43}}M+\frac{m^{8.43}}M p .
\]
The two coefficients are respectively \(O(m^{-2.43})\) and \(O(m^{-.43})\) under \(v\ge m^{4.43},\ M>v m^{4.43}\). Starting from Section 3 we may therefore iterate four times, always retaining a fixed fraction. After three steps \(p=O(m^{-2.29})\). Hence after four,
\[
                           p'\ll(mv+m^{6.43})/M .
\]
On this last subset of size \(w'\gg M\), squaring the trace and bounding it by the rank times the squared Frobenius norm gives
\[
      (mw')^2\le(v+1)\big(p'(w')^2+(m^2-m)w'\big).
\]
Thus \(p'\ge m^2/(v+1)-(m^2-m)/w'\gg m^2/v\) since \(M>vm^{4.43}\). Combining the last two estimates proves (1).
