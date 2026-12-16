# Reaching the two-state bound

Fix a **finite** degree cap $\Delta=d+1\ge3$, and put
$$
 L=\log\lambda,\qquad t_0=1,\quad t_{m+1}=1+t_m^d,\qquad
 c=\lim_{m\to\infty}d^{-m}\log t_m,\qquad h=(d-1)c .
$$
The constants in this note may depend on $d$. For a tree or forest let $a$ be its independence number and let $\mu$ be the mean size under weights $\lambda^{|I|}$ on independent sets. Let $A(\lambda)$ be the infimum of $\mu/a$ over nonempty finite forests under the cap, or the lower limit as $n\to\infty$ of the minimum over connected trees of order $n$ under the cap.

**Result.** For some $\kappa_d>0$,
$$
                 1-A(\lambda)=\frac{h}{L-c}+O_d(\lambda^{-\kappa_d})
                                 \qquad(\lambda\to\infty).
$$
The upper bound on $1-A$ follows from [the two-state estimate](field.md) using $n\le 2a$. We prove the reverse bound by an alternating tree. A leaf in the top part is replaced by one of two large subdivisions. Their individual odds need only have the right order on the logarithmic scale. Balancing their counts keeps **every** internal vertex near a common large log odds. This lets one root decision create many vacancies.

## 1. Two terminal trees

Choose the largest $m$ with
$$
         D=d^m\le \frac{L}{8(d+1)},\qquad z_*=\frac{L}{d+1}.
$$
Thus $D\asymp_d L$. Let $B_r$ be obtained from any full rooted $d$-ary tree with $r$ internal vertices, each having exactly $d$ children, by replacing each of its $J=(d-1)r+1$ leaves with a complete $d$-ary tree on $m$ levels, including the leaf as root. Such trees exist by successively replacing a leaf by an internal vertex with $d$ children. The order is
$$
           n_r=r+J\frac{D-1}{d-1}=\frac{JD-1}{d-1},\qquad
           n_{r+1}-n_r=D.
$$
Choose the two consecutive $r$ whose sizes $n_-,n_+$ bracket the real number $n_*$ defined by
$$
               h n_*+c=d z_*,\qquad n_-\le n_*<n_+.
$$
At $r=0$ we have $h n_0+c=cD<d z_*$. Both chosen $r$ are bounded in terms of $d$, and $n_\pm=O_d(L)$.

Write $\tau(B)$ for the number of connected sets containing the root. We claim that for the two choices and some $\xi>0$,
$$
                    \log \tau(B_r)=h n_r+c+O_d(e^{-\xi L}).       \tag{1}
$$
In a complete block, $1+\tau=t_m$, and $t_m\ge 2^{d^{m-1}}$. From the recursion defining $c$,
$$
          0\le cD-\log t_m\le t_m^{-d}/(d-1)
$$
by summing the successive log errors $\log(1+t_i^{-d})$ after normalization. Elsewhere in $B_r$ the logarithm of $\tau$ is the sum of the child values $\log(1+\tau_i)$. At any of the $r$ internal vertices, changing this sum to $\log(1+\tau)$ costs at most $t_m^{-d}$. Thus the root log count differs from $J c D=h n_r+c$ by exponentially little, proving (1).

Let a terminal be the tree obtained from $B_r$ by subdividing every edge once, rooted at the original root. Its independence number is $n_r$, uniquely attained by taking all originals. Exactly $\tau(B_r)$ sets one short omit the root by the [subtree correspondence](slots.md). We need the terminal's field $z=\log(1+R)$ where $R$ is the ratio of occupied to vacant weights at the root. Then, decreasing $\xi>0$ if needed,
$$
                      z=z_*-h(n_r-n_*)+O_d(e^{-\xi L}).             \tag{2}
$$

Here are the error details. For $N=n_r$ the total number of sets $j\ge1$ short is at most $\binom Nj 8^j S_N$ by [the vacancy bound](slots.md), where $S_N\ll_d e^{hN}$ by [subtree growth](last_mean.md). By construction $hN+c\le d z_*+hD\le L-7z_*/8$. Thus the occupied weight is $\lambda^N(1+O_d(e^{-\xi L}))$. The vacant weight is
$$
            \lambda^{N-1}\left(\tau(B_r)+O_d(N^2 S_N/\lambda)\right).
$$
Indeed the second estimate sums only $j\ge2$ after its leading term. This gives $\log R=L-\log\tau(B_r)+O_d(e^{-\xi L})$. It is at least $7z_*/8-o(1)$, so replacing $\log R$ by $\log(1+R)$ costs exponentially little. Now (1) proves (2).

## 2. Balancing the fields

Choose $\beta>0$ smaller than both $\xi/3$ and $1/(10(d+1))$. Take a complete $d$-ary tree of odd height $2s+1$, counted in edges, with
$$
                          K=d^{2s+1}\asymp_d e^{\beta L}
$$
leaves. For example choose the largest such odd height with $K\le e^{\beta L}$. At each leaf put a terminal, identifying the leaf with the terminal root. Every degree is at most $d+1$.

List the leaves from left to right in a planar embedding and put $\rho=(n_*-n_-)/D$. Use size $n_+$ at index $i$, starting with $1$, exactly when $\lfloor i\rho\rfloor-\lfloor(i-1)\rho\rfloor=1$, otherwise size $n_-$. Thus on **every** consecutive interval of leaves,
$$
                         \left|\sum_i (N_i-n_*)\right|\le D,         \tag{3}
$$
where $N_i$ is the independence number of terminal $i$. Every descendant family is one such interval.

At an internal vertex the field is $z_v=\log(1+\exp(L-\sum_w z_w))$, with the sum over children. We have $L-d z_*=z_*$. If $v$ is $j$ edges above its descendant leaves then
$$
        z_v=z_*-(-1)^j h\sum_{i\ {\rm below}\ v}(N_i-n_*)+o(1) .   \tag{4}
$$
This holds uniformly through the whole top tree. In detail, leaf errors from (2) sum to $O_d(K e^{-\xi L})=o(1)$. At each internal step the affine update $L-\sum_w z_w$ passes on these errors and reverses the sign of the size sum. By (3) that main term stays within $hD\le z_*/8$ of $z_*$. Provided errors so far sum to at most $z_*/8$, the affine update is at least $3z_*/4$, and applying $\log(1+\exp(x))$ costs at most $e^{-3z_*/4}$ beyond $x$. These costs sum to $O_d(K e^{-3z_*/4})=o(1)$, closing the induction.

Conditional on a vacant parent, the vacancy probability at any top vertex is $e^{-z_v}$, the same rule holding unconditionally at the root. An occupied parent forces vacancy. By (4) and a union bound, with probability $1-O_d(e^{-\beta L})$ every top vertex at even depth is occupied and every one at odd depth is vacant. In particular all terminal roots are vacant.

## 3. Counting vacancies

Above the terminals let $q=(dK-1)/(d^2-1)$ count the even-depth vertices and $p=(K-d)/(d^2-1)$ the odd-depth vertices. The gain in maximum size from permitting the root is one at each terminal. The gains then alternate, so
$$
                   a=\sum_i N_i+p.
$$
On the probable event just described every terminal is at least one short, and only the $q$ even-depth vertices above them are taken. Thus the overall shortfall is at least
$$
                  b=K+p-q=\frac{dK-1}{d+1}.
$$
Since $K-(d-1)p=b+1$, summing (3) over the full list gives
$$
       ha=K(d z_*-c)+hp+O_d(L)=b(L-c)+O_d(L).
$$
As $b\asymp_d K$ this yields
$$
          1-\mu/a\ge(1-O_d(e^{-\beta L}))\,b/a
                         =\frac{h}{L-c}+O_d(e^{-\beta L}).
$$
Together with (1) of [the upper estimate](field.md) this proves the claim with some $\kappa_d>0$.

## 4. Arbitrarily large connected orders

Choose two distinct terminals and in each mark the subdivision vertex on one edge to an original leaf. Take copies of the entire construction joined in a path by new edges between these marks, using each mark at most once. No degree exceeds $d+1$. A maximum set taking all terminal originals and all odd-depth internal vertices avoids the marks. Thus the maximum sizes add.

Conditional on the exterior of one copy, either or both of its marked vertices may be forbidden. At a restricted terminal the leading occupied choice is unaffected. At least half the one-short choices with root vacant survive, since deleting the marked edge's original leaf from any root-containing subtree keeps it connected and has at most two preimages. Hence (2) changes by at most $O(1)$ at two leaves. The induction in §2 now permits these two bounded errors as well. The lower bound $3z_*/4$ for the affine updates still holds for large $L$, so the probability and shortfall estimates apply conditionally and then after averaging. This gives arbitrarily large connected orders at each sufficiently large activity.

One may also fill any remainder of vertices by a path attached at the unused end mark. For fixed $\lambda$ the length needed is bounded by the size of one copy. Its possible effect on the normalized estimate tends to zero as the order tends to infinity, by the same conditioning and additivity of maximum sizes. Hence the bound applies even with an upper limit of the minima over orders.
