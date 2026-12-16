# A sharp second term with no degree limit

Write $I$ for an independent set of a finite nonempty forest, sampled with probability proportional to $\lambda^{|I|}$. Put $\mu_\lambda=E|I|$, $a=\alpha(F)$ and $L=\log\lambda$, with natural logarithms.

**Result.** As $\lambda\to\infty$, over all finite nonempty forests without a degree or size limit,
$$
 -O(1/\lambda)
 \ \le\
      \inf_F \frac{\mu_\lambda(F)}{\alpha(F)}
              -\frac{\log\lambda}{\log(2\lambda)}
 \ \le\
 O\left(\frac{(\log L)^2}{L^3}\right).
$$
The same estimates hold over trees, and the upper bound needs only trees of diameter at most six and order $O(L^2/\log L)$. They hold also for the lower limit, as order tends to infinity, of the minimum over connected trees at each order. A degree cap of $\lceil L/\log2\rceil$ suffices throughout for large $\lambda$. Thus the second correction to $1-(\log 2)/L$ is $+(\log 2)^2/L^2$. This sharpens the unrestricted-degree case of [the leading-order estimate](last_mean.md).

## Encoding a maximal independent set

Here maximal means that no vertex can be added. Every forest satisfies
$$
               \sum_{J\ {\rm maximal}} 2^{-|J|}\le1 .
$$
For the empty forest the sum is one. An isolated vertex belongs to every maximal set and contributes a factor of $1/2$. Otherwise take a leaf and its neighbor. A maximal set contains exactly one of them. Upon choosing one, delete its closed neighborhood. The rest of the set is maximal in the remaining forest, since no remaining vertex was dominated by the deleted choice. Each of the two possibilities contributes at most $1/2$ by induction.

Consequently the entropy of **any** random maximal independent set $J$ is at most $(\log2) E|J|$. For instance, apply Jensen's inequality to $2^{-|J|}/\Pr(J)$ on the support of its law.

Extend $I$ to a maximal set $J$ by any fixed greedy order. Put $B=J\setminus I$. A vertex in $B$ was vacant together with all its neighbors in $I$. Conditional on all other vertices, the probability of this event is at most $s=1/(1+\lambda)$. For $\lambda\ge1$ and $n=|V(F)|$ we therefore have
$$
 E|B|\le ns,\qquad H(B)\le n H_2(s),\qquad
 H_2(s)=-s\log s-(1-s)\log(1-s),
$$
by entropy subadditivity and monotonicity of the binary entropy through $1/2$. Since $I$ is determined by $(J,B)$,
$$
 (a-\mu_\lambda)L
 \le H(I)\le H(J)+H(B)
 \le (\mu_\lambda+ns)\log2+nH_2(s).
$$
The first inequality uses $\log Z=H(I)+\mu_\lambda L\ge aL$ for the partition function $Z$. As $n\le2a$, this gives the explicit bound
$$
      \frac{\mu_\lambda}{a}\ge
          \frac{L-2s\log2-2H_2(s)}{L+\log2}.
$$
This proves the lower estimate.

## A common hub

Let $d=\lfloor L/\log L\rfloor$ for large $L$, and put
$$
         T=\left\lceil \frac{(d-1)L+3\log L}{\log2}\right\rceil .
$$
Take $d$ centers, with $t_i$ subdivided arms at center $i$, where the $t_i$ sum to $T$ and differ by at most one. Join a new hub directly to all $d$ centers. This tree has $1+d+2T$ vertices. Its independence number is $a=T+d$, attained by all centers and arm tips. When the hub is selected all centers are absent and the set has size at most $1+T$. A nearly certain hub thus gives nearly $d-1$ vacancies simultaneously.

At a free center with $t_i$ arms, the weights for vacancy and occupation are $(1+2\lambda)^{t_i}$ and $\lambda(1+\lambda)^{t_i}$ respectively. Put
$$
 W_i=(2-s)^{t_i}/\lambda,\qquad
 \frac{\Pr(\text{hub occupied})}{\Pr(\text{hub vacant})}
       =\lambda\prod_{i=1}^d\frac{W_i}{1+W_i}.
$$
We have $t_i\log2\le L-L/d+3(\log L)/d+O(1)$, so $W_i\ll 1/L$ and $\sum_i W_i=O(1/\log L)$. Moreover
$$
 \log\left(\lambda\prod_i W_i\right)
     = T\log(2-s)-(d-1)L
     \ge 3\log L-O(Ts).
$$
Thus the hub is occupied with probability $1-O(L^{-3})$. It follows that
$$
  1-\frac{\mu_\lambda}a
       \ge (1-O(L^{-3}))\frac{d-1}{T+d}
       =\frac{\log2}{L+\log2}
          +O\left(\frac{(\log L)^2}{L^3}\right).
$$
Indeed $(T+d)\log2/(d-1)=L+\log2+O((\log L)/d)$. This proves the upper estimate on the infimum.

For the large-order version, join any number of copies in a path by new edges between the internal vertices of arms, using each such vertex at most once. The original maximum choices with all centers and tips still coexist. Conditional on the exterior of any copy, at most two internal vertices are forbidden. Each forbidden vertex multiplies the corresponding $W_i$ by $1/(2-s)$, since that arm now has weight $1+\lambda$ in either center state. The hub odds therefore drop by at most a factor four. The same conditional vacancy estimate applies to every copy, proving the claim after averaging. The hub degree $d$ and every center degree $t_i+1$ are at most $L/\log2$ for large $L$ by the bound on $t_i$ above. Other degrees are at most three.
