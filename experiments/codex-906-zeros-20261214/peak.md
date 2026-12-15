# The running maximum can cost strictly more

For an arbitrary positive divergent schedule $V$, replacing it by $U_j=\max_{m\le j}V_m$ gives a sufficient test for a whole-plane mesh by [the nondecreasing theorem](schedules.md). We show that this can overestimate the growth needed by an unbounded factor, even after any fixed dilation and even with $V_n=o(n)$.

Use the notation $W_j(A)=\max_{m\le j}(V_m-A(j-m))$, $D_k(X)=\prod_{j<k}X_j$ and $P_X(r)=\log\sup_{k\ge0}r^kD_k(X)/k!$. Start with an integer $S_1\ge e^{10}$, $M_1=0$, and put
$$
 q_i=\lceil\log S_i\rceil,\qquad S_{i+1}=S_i q_i^2,\qquad
 M_{i+1}=S_i^2 q_i.
$$
In each block $M_i\le j<M_{i+1}$ prescribe
$$
 V_{M_i}=S_i,\qquad V_j=q_i\quad(M_i<j<M_{i+1}).
$$
Then $V_j\to\infty$ and $U_j=o(j)$ since $S_i/M_i=q_{i-1}/S_{i-1}$ for $i\ge2$. Put
$$
                 G(r)=1+P_{W(1/r)}(r).
$$
This is finite, positive, nondecreasing and continuous. On bounded radius intervals only finitely many terms can maximize, since the ratio of successive terms is at most $rU_j/(j+1)$. By [the whole-plane criterion](plane.md) this envelope admits the prescribed uniform mesh with real coefficients and simple zeros for all derivatives.

Set $r_i=S_i/\sqrt{q_i}$ and fix $i$. Write $X=W(1/r_i)$. For each $h\ge i$, every spike up to and including $S_h$ contributes a nonpositive value to $X_j$ when $j\ge M_h+S_h^2$, since $r_i\le S_h$. Thus up to $M_{h+1}-1$ we have $X_j\le S_h$ everywhere and $X_j\le q_h$ from $M_h+S_h^2$ onward. Using $M_h\le S_h^2$ gives
$$
 \log D_{M_{h+1}}(X)
 \le (M_h+S_h^2)\log S_h+M_{h+1}\log q_h
 \le M_{h+1}(2+\log q_h).
$$
For $M_{h+1}\le k<M_{h+2}$ we may bound each new factor by $S_{h+1}$. Therefore
$$
 \log\frac{r_i^k D_k(X)}{k!}
 \le M_{h+1}(2+\log q_h-\log S_{h+1})+S_{h+1}r_i
 \le M_{h+1}(2+\log q_h-\log S_{h+1}+\sqrt{q_h})<0
$$
for all large $i$, uniformly in $h\ge i$. Here $r_i\le r_h$ and $S_{h+1}r_h=M_{h+1}\sqrt{q_h}$. All earlier terms have logarithm at most $S_i r_i$, so $G(r_i)\le 1+S_i r_i$.

For any fixed $b>0$ put $N=M_{i+1}$ and $k=\lfloor b r_i S_{i+1}\rfloor\sim bN\sqrt{q_i}$. Eventually $k>N$. In $D_k(U)$ bound the factors below by $1$ up to $M_i-1$, by $S_i$ from $M_i$ to $N-1$, and by $S_{i+1}$ thereafter. Stirling gives
$$
 P_U(br_i)\ge k-O(\log k)-N\log(S_{i+1}/S_i)-M_i\log S_i=k-o(k).
$$
Indeed $\log(S_{i+1}/S_i)=2\log q_i$ and $M_i\log S_i\le N$. Since $S_i r_i=N/q_i^{3/2}$, the ratio $P_U(br_i)/G(r_i)$ tends to infinity for every $b>0$ along the same sequence of radii.

## Without a growth restriction

Allowing larger spikes gives a second contrast. Keep the block rule for $V$ and the same formula for $G$ but change the parameters to
$$
 q_i=\left\lceil\sqrt{\log S_i}\right\rceil,\qquad
 S_{i+1}=S_i q_i^2,\qquad M_{i+1}=S_i q_i.
$$
Here $M_i=S_i/q_{i-1}$ for $i\ge2$. The spike sizes divided by their indices tend to infinity.

Nevertheless $G(r)$ is finite for every fixed $r>0$. Write $X=W(1/r)$ and $N=M_{i+1}$. Beyond $M_i+\lceil rS_i\rceil$ within the block we have $X_j\le q_i$. Thus
$$
 \log D_N(X)\le (M_i+\lceil rS_i\rceil)\log S_i+N\log q_i
                =o(N\log S_i).
$$
For $N\le k<M_{i+2}$ the logarithm of the term in $P_X(r)$ is at most
$$
 \log D_N(X)-N\log S_{i+1}+rS_{i+1}\ \longrightarrow\ -\infty
$$
since $rS_{i+1}=r N q_i=o(N\log S_i)$. This holds for each fixed $r$, and the whole-plane criterion applies.

In contrast, taking $k=S_{i+1}$ gives
$$
 P_U(1)\ge k-O(\log k)-2N\log q_i-M_i\log S_i=k-o(k).
$$
Indeed $\log S_i\le q_{i-1}^2+2\log q_{i-1}$, so $M_i\log S_i=O(N)$. Thus $P_U(1)=+\infty$, which rules out even a fixed-disk count for the running maximum by the nondecreasing theorem, with no growth limit at all.
