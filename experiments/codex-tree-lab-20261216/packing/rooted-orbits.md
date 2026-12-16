# The largest orbit after deleting a pendant path

In a random Cayley tree the largest orbit under graph automorphisms has size
$$
             \left(\frac{3}{4+\log 24}+o_p(1)\right)\log N.
$$
The same constant holds when we first choose a leaf to delete and measure
the orbit of its former neighbor, maximizing over the deletion. The
optimal local branching factor in the proof is **four**. The answer
changes for trees sampled uniformly up to isomorphism.

These estimates come from an [extension problem for tree packings](rooted-spokes.md).
They also give a common leading constant for three notions of multiplicity
in the conditioned Poisson branching process. Logs are natural.

## The statistic and the result

Choose a tree on $N$ vertices either uniformly among labeled trees, or
uniformly among unrooted unlabeled trees. In both cases disregard labels
when computing automorphisms. Fix an integer $d\ge0$.

* For $d=0$ maximize the orbit size of a vertex.
* For $d>0$ find a path $p,x_1,\ldots,x_d$ whose vertices after $p$
  have no other neighbors, ending at a leaf. Delete the $x_i$ and take
  the orbit size of $p$ in the remaining tree. Maximize over such paths,
  with value zero if there are none.

Write $H_d$ for this maximum. Put $\rho=1/e$ in the labeled case and
let $\rho\approx0.33832$ be the radius for unlabeled rooted trees in
the unlabeled case. Set $L=\log(1/\rho)$. Define
$$
 D_b=\begin{cases} b! & \text{labeled},\\ 1 & \text{unlabeled},\end{cases}
 \qquad
 C=\inf_{b\ge2}\frac{bL+\log D_b}{b-1}
 =\begin{cases}
 (4+\log24)/3 & \text{labeled},\\
 L & \text{unlabeled}.
 \end{cases}                                                     \tag{1}
$$
In the factorial case the next ratio is a weighted average of the
current ratio and $1+\log(b+1)$. The ratios decrease to $b=4$ and
increase thereafter, as seen from $8/3<e<125/24$ and $3/2<e$.

**Theorem.** In either model,
$$
                        H_d/\log N \ \longrightarrow\ 1/C
                       \quad\text{in probability}.
$$
For fixed $\epsilon>0$ the probability of exceeding
$(1+\epsilon)(\log N)/C$ is at most $N^{-\epsilon+o(1)}$.
For $0<\epsilon<1$ the probability of falling below
$(1-\epsilon)(\log N)/C$ is at most $\exp(-N^{\epsilon+o(1)})$.

### Relation to ordered multiplicity

[Brandenberger, Devroye, Goh and Zhao](https://arxiv.org/pdf/2105.12046)
study a conditioned branching process. In their notation $S$ is the
largest class of vertices whose paths up to the root give the same
sequence of **ordered** descendant tree shapes. Write $M$ for the
largest orbit under root-preserving graph automorphisms ignoring
child order, and $M_F=H_0$ for the largest free orbit. Always
$S\le M\le M_F$. Indeed one can permute equal child branches at the
first divergence and then continue within those branches.

For Poisson(1) offspring conditioned on size $N$, **all three**
divided by $\log N$ tend in probability to $3/(4+\log 24)$.
This places a single leading constant between the bounds in
[their §4.3](https://arxiv.org/pdf/2105.12046#page=10).
The unordered rooted shape $T$ has unconditioned probability
$e^{-|T|}/|\operatorname{Aut}(T)|$, with automorphisms fixing the root.
Indeed the factors $1/j!$ at vertices with $j$ children cancel child
orderings, leaving the factorials of identical branch counts in the
denominator. Thus conditioning gives the shape of a uniform rooted
labeled tree. Forgetting its root yields the labeled model above.
The upper bound follows from $H_0$, and the lower construction below
works even for $S$. See also the [plane tree case](rooted-plane.md).

## 1. Critical weights

For an unordered rooted shape $T$, use
$$
 w(T)=\rho^{|T|}/a(T),
$$
where $a(T)$ is the size of its root-preserving automorphism group
for labeled sampling and 1 for unlabeled sampling. For unrooted
shapes use the same convention with the full group. Conditioning
these weights on size gives the corresponding uniform sampling law
after forgetting labels, by orbit-stabilizer.

The total rooted weight at size $j$ is $\Theta(j^{-3/2})$.
The unrooted weight is at least that divided by $j$. The rooted
series
$$
 Y(z)=\sum_{T\ \mathrm{rooted}} z^{|T|}/a(T)
     =z\exp(Y(z)+B(z)),\qquad Y(\rho)=1,
$$
has $B=0$ for labeled sampling and $B(z)=\sum_{i\ge2}Y(z^i)/i$ for
unlabeled sampling. These facts follow in the first case from
Cayley's formula and Stirling's estimate, or the Poisson model.
For the second case see the Pólya–Otter formulas recalled in
[Drmota and Gittenberger, (2)–(5)](https://arxiv.org/pdf/1003.1322#page=3).
In particular $B$ is analytic near $\rho$ in both cases, and
$\rho\le e^{-1}$. For each $q\ge1$ we have
$$
                 Z_q=\sum_{T\ \mathrm{rooted}} w(T)^q\le\rho^{q-1},       \tag{2}
$$
since the weights sum to 1 and each is at most $\rho$.

## 2. A large orbit forces repeated branches

Suppose a deletion gives orbit size $t\ge2$. Work in the shortened
tree. Recall that its center is one vertex or two adjacent vertices
and is preserved setwise by all automorphisms. This follows by
repeatedly removing all leaves until at most two vertices remain.

If the two sides of a central edge are isomorphic as rooted shapes,
the entire shortened tree consists of two equal halves. Otherwise
we can root the shortened tree at a vertex fixed by every automorphism.
Follow the route to $p$. At each step count the child branches identical
to the one on the route, including that branch itself. The product
of the counts is $t$, since there is free permutation among the
identical copies followed by all internal rooted automorphisms.

Let $v$ be the first vertex on this route where the count $b$ is at
least two. At $v$ remove those $b$ copies of a rooted shape $U$,
leaving a tree $V$ rooted at $v$. A single vertex is allowed for $V$.
Choose the orbit $O$ of $p$ inside a copy of $U$. Then $t=b|O|$.
To reconstruct the **original** tree, put the $b$ copies back and
restore the path at one representative of $O$ in one copy.

For each such description the original unrooted weight is bounded by
$$
           \rho^d\,w(V)\,t\,\frac{w(U)^b}{D_b}.                         \tag{3}
$$
For labeled sampling the automorphisms include all those of $V$,
permutations of the $b-1$ unmodified copies, all their internal
automorphisms and the stabilizer of $p$ in the modified copy.
This costs a factor at most $b|O|=t$ relative to $b!$ and the full
groups. The same bound is immediate for unlabeled sampling. With
$d=0$ we may still mark the representative and use this bound.

Cases where $b|U|\ge N/3$ have exponentially small probability.
Indeed $t\le N$, there are at most $N$ orbit choices per $U$, and
$w(U)^b\le w(U)\rho^{b|U|/2}$. Sum over $b\le N$ and use total
rooted weight 1 for $U$ and $V$, then divide by unrooted weight
$\Omega(N^{-5/2})$. The equal-halves case obeys the same estimate
with two copies joined by an edge, at cost at most
$\rho^d |U|w(U)^2$ per orbit choice.

In all other cases $|V|=N-b|U|-d\ge N/2$ for large $N$.
Summing over $V$ and normalizing thus costs $O(N)$. It remains to
bound
$$
              A_t=\sum_{b\ge2}\frac1{D_b}\sum_U w(U)^b
                    \#\{O\text{ in }U:b|O|=t\}.                         \tag{4}
$$

## 3. Summing over all repeated shapes

After the first multiplicity $b$ write down the remaining multiplicities
along the route inside $U$, including ones. For any prescribed list
$\mathbf m$, let $F_q(\mathbf m)$ be the sum of $w(U)^q$ over rooted
shapes with one marked orbit having that list. Each orbit is counted
once, so an empty list just marks the root. We have
$$
 F_q(())=Z_q,\qquad
 F_q((m,\mathbf m))\le Z_q D_m^{-q}\, F_{qm}(\mathbf m).
$$
Indeed remove the $m$ identical child branches at the root, retaining
a residual rooted tree there. Its summed $q$th-power weight is at
most $Z_q$. The child shape contributes its $qm$th-power weight.
The marked orbit specifies one orbit in this child shape, independent
of which copy is used. The $D_m$ factor accounts for permutations
of the $m$ copies. Allowing all residual shapes only increases the sum.

Delete ones from the multiplicity list including $b$. The resulting
ordered factorization of $t$ is $b_1,\ldots,b_s$ with $b_1=b$,
$Q_0=1$ and $Q_j=b_1\cdots b_j$. Each run of ones after $b_j$
gives a geometric series in $Z_{Q_j}$. Thus the contribution to
(4) for this factorization is at most
$$
 \prod_{j=1}^s D_{b_j}^{-Q_{j-1}}\frac{Z_{Q_j}}{1-Z_{Q_j}}
 \ \le\
 \left(\frac1{\rho(1-\rho)}\right)^s
 \exp\left(-\sum_{j=1}^s Q_{j-1}(b_j L+\log D_{b_j})\right).
$$
By (1) the sum in the exponent is at least
$C\sum_j(Q_j-Q_{j-1})=C(t-1)$. Also $s\le\log_2 t$ and there are
at most $t^2$ ordered factorizations, by induction on the first
factor using $\sum_{b\ge2}b^{-2}<1$. Therefore
$A_t\le t^{O(1)}e^{-Ct}$. Summing the bounds $O(N)t A_t$ for
$t\ge h$ proves the upper tail at $h=(1+\epsilon)(\log N)/C$.

## 4. A uniform estimate for finding a given branch

A fringe subtree consists of a vertex and all its descendants in
a rooted tree. Fix any rooted shape $P$ of size $s$. At size $N$
the probability of avoiding $P$ as a fringe subtree is at most
$$
                    O(N^{3/2})\exp(-cN w(P))                            \tag{5}
$$
in the rooted models, for a constant $c>0$ independent of $P$.
For the unrooted model we bound the event of avoidance **under all
rootings** by the same formula with $N^{5/2}$. This follows because
each such unrooted shape contributes at least its weight to the
rooted count.

To prove (5), let $Y_m$ be the series for all rooted trees of size
at most $m$, and $A_m$ the corresponding avoidance series. For
positive $z$ slightly above $\rho$ the root decomposition gives
$$
 Y_m(z)\le z\exp(Y_{m-1}(z)+B(z)).
$$
At $z=\rho$ this implies $1-Y_m(\rho)\ge2^{-m}$ by induction from
$Y_0=0$ and $1-e^{-u}\ge u/2$ for $0\le u\le1$. Choose
$z=\rho(1+\eta w(P))$ for a sufficiently small constant $\eta>0$.
For $m<s$,
$$
 A_m(z)=Y_m(z)\le e^{m\eta\rho^s}(1-2^{-m})\le 1,
$$
since $2\rho<1$ and $\sup_{s>m\ge0}m2^m\rho^s<\infty$.
For $m\ge s$ the same root decomposition with avoiding children
permits subtracting $z^s/a(P)$, because every proper child subtree
of $P$ is smaller than $P$. The unrestricted terms in $B$ bound
the higher powers in the unlabeled multiset formula. If
$A_{m-1}(z)\le1$, then
$$
 A_m(z)\le z\exp(1+B(z))-z^s/a(P)\le1.
$$
Indeed $z\exp(1+B(z))$ equals 1 at $\rho$ and has bounded derivative
nearby. Decrease $\eta$ once so its increase is at most $w(P)$.
The size-$N$ critical weight of avoiding trees is therefore at most
$(\rho/z)^N$. This proves (5).

## 5. Shapes attaining the constant

For any large $h$ we construct a rooted tree $R$ with a transitive set
of $t\ge h$ leaves, size $O(h)$ and weight $\exp(-Ch+o(h))$.
In the unlabeled model take a root with $\lceil h\rceil$ leaves.

In the labeled model choose a power of four $m$ in
$[\sqrt h,4\sqrt h)$, let $b=\lceil h/m\rceil$, and place $b$
identical full quaternary trees of $m$ leaves each below one root.
Then $t=bm=h+O(\sqrt h)$. There are $b(m-1)/3$ internal vertices
below the root. Consequently
$$
 -\log w(R)
    =t+\tfrac{t-b}3(1+\log24)+1+\log b!=Ch+o(h).
$$
This uses a single adjustable level at the top. The
[arithmetic of the possible multiplicities](rooted-scales.md)
shows why a fine adjustment matters for fluctuations.

Form $P$ by attaching a path of $d$ edges at one of these leaves.
Its weight is at least $\rho^d w(R)$, since the new unary vertices
add no permutation factor and the changed branch can only break
symmetries here. More explicitly the modified child gains height
at every ancestor, so cannot coincide with any unmodified sibling.
Whenever $P$ occurs, deleting the path restores all $t$ equivalent
leaves of $R$. Rooted symmetries of this fringe subtree extend by
the identity to the rest of the tree. When $d=0$, all $t$ leaves
also have identical ordered paths in every ordering of the children,
because each branching level has only one child shape.

Now take $h=(1-\epsilon)(\log N)/C$. Then
$Nw(P)\ge N^{\epsilon+o(1)}$, and (5) proves the lower tail in the
theorem and the promised ordered lower bound.

## Checks

[The finite replay](rooted_orbits.py) checks small trees independently
of the asymptotic estimates. It compares an exact series recurrence
for pattern avoidance with direct enumeration, checks automorphism
weights against labeled tree counts and reconstructs the orbit
factorizations for pendant deletions.
Run `python3 -IB rooted_orbits.py` beside [rooted.py](rooted.py).
Through order 11 this checks $3,047$ rooted shapes, $436$ free
shapes, $7,329$ routes including length zero, and $198$ avoidance
coefficients. There are $67$ distinct triples $(H_0,H_1,H_2)$.
