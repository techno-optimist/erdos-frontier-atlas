# Leaf multiplicity in a uniform plane tree

A uniform rooted ordered tree on $N$ vertices is a Galton–Watson tree
with offspring probabilities $2^{-j-1}$ conditioned on size $N$. This
is the planted plane case of [Brandenberger, Devroye, Goh and Zhao,
§4.7](https://arxiv.org/pdf/2105.12046#page=11), where their exponential
moment hypothesis for the upper bound fails.

Let $L_N$ be the largest number of **leaf children of a single vertex**.
Use their three multiplicities.

* $S$ maximizes the number of vertices with the same sequence of ordered
  descendant tree shapes along their respective paths up to the root.
* $M$ is the largest orbit under automorphisms fixing the root, ignoring
  the child order.
* $M_F$ allows all graph automorphisms, ignoring the root too.

Always $L_N\le S\le M\le M_F$. The first inequality holds because leaf
siblings have identical paths of shapes. The second follows by matching
the two paths downwards, permuting equal branches.

**Theorem.** With probability tending to one,
$$
                         L_N=S=M=M_F.
$$
For integer $h=\log_3 N+O(1)$, any one of these statistics $X$ satisfies
$$
                  \Pr(X<h)=\exp(-N3^{-h})+o(1).                         \tag{1}
$$
In particular they all equal $\log_3 N+O_p(1)$.
For the different behavior of Cayley trees see [the orbit theorem](rooted-orbits.md).

The proof counts large groups of leaf siblings, then shows that symmetry
deeper in the tree cannot compete. All other logs below are natural.

## 1. Counting parents of many leaves

Let $X_h$ count vertices with at least $h$ leaf children, $h\ge1$.
Mark each such vertex by a factor $1+u$ in the ordinary generating
function $A=A(z,u)$ of rooted ordered trees by vertex count.
A root carries a sequence of children, of which a leaf has weight $z$
and a nonleaf weight $A-z$. Summing first over sequences with a fixed
number of leaf children gives
$$
      A=\frac z{1-A}\left[1+u\left(\frac z{1-A+z}\right)^h\right].
$$
Write $\Delta=\sqrt{1-4z}$ and $T=A(z,0)=(1-\Delta)/2$. For $D=A-T$,
$$
          D=u\frac z{\Delta-D}\left(\frac z{1-T+z-D}\right)^h.
$$
Lagrange inversion in $u$ gives, for each fixed $j\ge1$,
$$
 [u^j]A=\frac{z^j}{j}\left(\frac z{1-T+z}\right)^{hj}
  \sum_{a+b=j-1}\binom{j+a-1}a\binom{hj+b-1}b
     \Delta^{-j-a}(1-T+z)^{-b}.                                      \tag{2}
$$

We give details of coefficient extraction since the power $h$ varies.
Put $B=(1-T+z)^{-1}$. For fixed $a,b,j$ as in (2) let
$G=z^j(zB)^{hj} B^b$ and $\gamma=(j+a)/2$. All coefficients of $G$
are nonnegative. For $h=O(\log N)$,
$$
 [z^N]G(z)(1-4z)^{-\gamma}
    \sim G(1/4)\,4^N N^{\gamma-1}/\Gamma(\gamma).                     \tag{3}
$$
Indeed $G(x/4)/G(1/4)$ is the probability generating function of an
integer $R$. This is a shift of order $O(\log N)$ plus a sum of
$O(\log N)$ independent variables from $B(x/4)/B(1/4)$.
Each has point probabilities $O((s+1)^{-3/2})$. To see this, expand
$B=\sum_{i\ge0}(T-z)^i$. At $1/4$ the terms give a geometric mixture
with ratio $1/4$. The individual summands of an $i$-fold sum have the
Catalan tail bound by the formula for $T$. To reach $s$ at least one
must be at least $s/i$. Conditioning on the other $i-1$ terms and
summing over which term is large gives a point bound
$O(i^{5/2}(s+1)^{-3/2})$ for $i\ge1$. This is summable under the
geometric mixture.

It follows that $R=o_p(N)$ and, by the same argument,
$\Pr(R=s)=O((\log N)^{5/2}N^{-3/2})$ for $s\ge N/2$.
Write $c_m=[x^m]\,(1-x)^{-\gamma}\sim m^{\gamma-1}/\Gamma(\gamma)$,
with $c_m=0$ for $m<0$. The coefficient ratio to
$G(1/4)4^N c_N$ is $\mathbb E[c_{N-R}/c_N]$. On $R<N/2$ the quotient
is bounded and tends to 1 in probability. On the rest its contribution
is at most
$$
 O((\log N)^{5/2}N^{-3/2})\,\frac{\sum_{m\le N/2}c_m}{c_N}=o(1).
$$
This proves (3).

Now $G(1/4)=4^{-j}3^{-hj}(4/3)^b$. The term $a=j-1,b=0$
dominates (2), as each increase in $b$ loses a factor $N^{1/2}$
against at most a logarithm. Divide by
$[z^N]T\sim 4^N/(4\sqrt{\pi}N^{3/2})$. Using
$\Gamma(j-\tfrac12)=(2j-2)!\sqrt{\pi}/(4^{j-1}(j-1)!)$ yields
$$
             \mathbb E\binom{X_h}j
                  \sim \frac{(N3^{-h})^j}{j!}.
$$
For $h=\log_3 N+O(1)$ the parameter stays bounded. Bonferroni bounds
of successively higher fixed orders now give (1) for $L_N$, since
$L_N<h$ means $X_h=0$.

## 2. Weights of unordered shapes

Use the **unconditioned** geometric branching process for now. A given
ordered tree of size $s$ has probability $2^{1-2s}$, since its child
counts sum to $s-1$. Thus size $s$ has probability $\Theta(s^{-3/2})$,
and conditioning gives the required uniform model. The process is finite
almost surely, also seen by evaluating $2T(1/4)=1$.

Let $w(U)$ be the probability of any specified rooted shape $U$ after
forgetting child order. These probabilities sum to 1. The leaf has
weight $1/2$. Every other shape has weight at most $1/8$ by the size
probabilities, which decrease with size. For every fixed $K>0$,
$$
                       w(U)=O_K(|U|^{-K}).                             \tag{4}
$$
Indeed a shape specifies all its offspring counts by degree.
In a sequential exploration the first $s=|U|$ independent offspring
samples must have the specified counts. Group the possible degrees
into $r+1$ fixed categories of positive probability for any integer
$r\ge 2K$. The largest multinomial point probability is
$O_r(s^{-r/2})$. For completeness, at a mode with counts $c_i$
and probabilities $p_i$, moving one item implies
$c_i/p_i\le(c_j+1)/p_j$ for all $i,j$. The ratios are within a fixed
constant of their average $s$ weighted by $p_i$. Stirling's bounds
give the estimate.

For a fixed $U$ with $w=w(U)$, the probability that the root has exactly
$b$ children of type $U$ is
$$
                B_b(w)=\frac{w^b}{(1+w)^{b+1}},
$$
by expanding the count generating function $1/(1+w-wx)$.
For integers $q\ge1$, define
$$
 K_b(q,U)=\sum_{P:\,\text{exactly }b\text{ children of type }U} w(P)^q .
$$
This obeys
$$
 K_b(q,U)\le B_b(w)^q\le w^{bq}.                                      \tag{5}
$$
If $q\ge2$ then $K_1(q,U)\le (5/8)w^q$. The single shape with
one child and no others accounts for $w/4$ of the probability.
The rest has mass at most $3w/4$, and $(1/4)^q+(3/4)^q\le5/8$.

Here is the extra saving when the parent itself is repeated. For every
fixed $K>0$ and $q,b\ge2$,
$$
                \sum_U K_b(q,U)=O_K((bq)^{-K}3^{-bq}).                 \tag{6}
$$
For nonleaf $U$, use $w/(1+w)\le1/9$ and $\sum_U w(U)=1$ to bound
their part by $9^{1-bq}$. For $U$ a leaf the total mass of parents
with exactly $b$ leaf children is $(2/3)3^{-b}$. Conditional on this
event, **each individual parent shape** has probability $O_K(b^{-K})$.
Indeed the remaining number $m$ of nonleaf children has law
$$
                \binom{b+m}m(3/4)^{b+1}(1/4)^m .
$$
This is the sum of $b+1$ independent geometric failure counts before
success with success probability $3/4$. The probability that $m<b/8$
is exponentially small by a binomial tail bound. Otherwise the $m$
nonleaf children are independent nonleaf shapes before ordering is
forgotten. An individual parent prescribes their counts in arbitrarily
many fixed categories, so the same multinomial estimate applies.
Raising the masses to power $q$ and summing now gives at most
$O_K(b^{-K})((2/3)3^{-b})^q$, sufficient for (6).

## 3. Orbits passing through a nonleaf branch

At the root consider a group of $b_1\ge2$ identical child branches of
nonleaf shape $U$. Continue along one route inside $U$, recording the
multiplicity of each chosen child shape among its siblings. Let $t$
be the product including $b_1$. We bound the unconditioned probability
that **some** such route has $t\ge h$ by
$$
                      O_K(h^{-K}3^{-h})                              \tag{7}
$$
for every fixed $K>0$.

Ignore trailing multiplicities of one. For a fixed resulting list
$b_1,\ldots,b_s$, with $b_s\ge2$, sum over all nested child shapes
realizing it. If $s=1$ we have at most $9^{1-t}$ from the nonleaf
bound in §2. For $s>1$ first sum out the parent shape at the root using
(5) with $q=1$. The remaining child shape now comes with exponent
$b_1$. At every subsequent step before the last use (5), multiplying
the exponent $q$ by the next $b_i$. Whenever $b_i=1$ use also the
factor $5/8$. At the last step $q=b_1\cdots b_{s-1}\ge2$, so (6)
applies with $bq=t$.

There are at most $t^2$ ordered factorizations into factors at least
two, by induction using $\sum_{m\ge2}m^{-2}<1$. In each of the
at most $\log_2 t$ gaps, summing over runs of ones costs at most
$8/3$. Thus the overhead is polynomial in $t$. We may choose a
larger exponent in (6) to absorb it and sum over $t\ge h$,
proving (7).

## 4. Conditioning on size and forgetting the root

Consider $h=\log_3 N+O(1)$. At the root set a degree cutoff
$D=\lceil(\log N)^2\rceil$. Exceeding it costs at most $2^{-D}$
before conditioning. If the repeated branches in §3 use at least
$N/3$ vertices and the cutoff holds, some shape $U$ of size at least
$N/(3D)$ occurs at least twice. Its probability of repetition is
at most $w(U)^2$, so the sum over these shapes decays faster than
any inverse power of $N$ by (4).

For fewer than $N/3$ vertices in the repeated group, the size-$N$
restriction costs a further factor $O(D^{5/2}N^{-3/2})$ in the
unconditioned bound (7). To see this, condition on the root degree
and which children are exactly the specified $b_1$ copies of $U$.
Only $U$ determines the route inside a copy. The remaining children
are independent, each conditioned to differ from $U$. For total size
$N$, some remaining child must have size at least $N/(2D)$ for large
$N$. Choose its position in at most $D$ ways and reveal all others.
The required exact size then has probability $O((N/D)^{-3/2})$, since
conditioning against $U$ costs at most a factor two. Apply this to
each initial choice of $U$ and $b_1$ in the union bound of §3.
After dividing by the size probability, the bound for a nonleaf
group at the root is therefore
$$
            O_K(D^{5/2} h^{-K}3^{-h})+O(N^{-10})=o(1/N)
$$
on taking $K>6$.

We can check every possible rooting at cost $2(N-1)$ for $N>1$.
An ordered rooted tree is a plane tree with a distinguished corner.
Shifting this corner by any fixed number of contour steps is a
bijection, with the reverse shift as inverse. Thus each shift preserves
the uniform law. The shifts visit every vertex, including in trees with
rotational symmetry.

As in [the orbit proof](rooted-orbits.md), root the free tree at a
fixed vertex of its automorphism group whenever one exists. A free orbit
of size at least $h$ has a first repeated child group giving that size
by the path product. Rerooting at this group’s parent preserves those
branches and may add another equal copy. If they are nonleaf branches,
this is the event just ruled out over all contour shifts.

The remaining central-edge case, two isomorphic halves, has negligible
probability too. Reroot at an endpoint. For each ordered realization
of one half with unordered shape $U$, the other half can be inserted
as a child of the root in at most $N$ positions. Each insertion
multiplies the probability by $w(U)/2$ after summing over its orderings.
Use (4) with $|U|=N/2$ and sum over the first half. This is smaller
than any inverse power even after conditioning and shifting.

Hence with high probability any orbit of size at least $h$ consists
of leaf neighbors of a single vertex. All such neighbors are leaf
children in the original rooting, except possibly the original root.
That exception matters only if the root has one child and this child
has at least $h-1$ leaf children. Conditional on root degree one and
size $N$, the child tree is uniform of size $N-1$. Its root has at
least $h-1$ leaf children with probability $o(1)$, by the same degree
cutoff and remaining-child argument above with unconditioned mass
$3^{-(h-1)}$.

Finally take $h=\lfloor\log_3 N\rfloor-A$ for a positive fixed integer
$A$. With probability at least $1-\exp(-3^A)-o(1)$, §1 gives
$L_N\ge h$. The preceding bounds then imply $M_F=L_N$ except with
probability $o(1)$ on this event. Let $A$ tend to infinity to prove
the theorem.

## Checks

[The finite replay](rooted_plane.py) compares direct plane tree
enumeration, ordered and unordered equivalence classes, and the
marked generating function. The asymptotic estimates are analytic.

Run `python3 -IB rooted_plane.py`. It checks $23,714$ ordered trees
through size 11, with $41$ distinct statistic quadruples, and $264$
marked coefficients in (2). For larger examples it takes $u=-1$ in
the first equation of §1 and computes the coefficients of $A$ and
$(1-A+z)^{-h}$ recursively. The entries below are exact probabilities
for the leaf count rounded down to six decimal places, approaching
the prediction $e^{-1}$ at $N=3^h$.

| $N$ | $h$ | $\Pr(L_N<h)$ |
|---:|---:|---:|
| 27 | 3 | 0.318753 |
| 81 | 4 | 0.348433 |
| 243 | 5 | 0.360226 |
| 729 | 6 | 0.364909 |
