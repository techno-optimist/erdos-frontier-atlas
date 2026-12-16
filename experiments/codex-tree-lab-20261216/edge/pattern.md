# Attaining intervals from finite branching patterns

The [alternating levels construction](control.md) used identical main branches at each step. We now allow different branches and path lengths within a finite rooted tree. The cost of a pattern will involve **the entropy of a choice of leaf**, which need not be uniform.

As before, fix $\lambda_n\sim c(\log n)^3$ with $0<c<\infty$. Use trees with maximum degree at most a fixed $\Delta\ge3$ or no degree cap. With $X$ the independent set size sampled with weight $\lambda_n^X$, write
$$
    Y_n=\frac{\alpha-X}{b_n},\qquad b_n=\frac n{\log\log n},\qquad
    \Gamma=\frac{h_{\Delta-1}}6,\qquad C=\frac{1}{c^{1/3}\log2}.
$$

## 1. The finite choices

Take a finite rooted tree with at least two leaves and at most two children per vertex. A leaf here has no children. Give each vertex $v$ a number $a_v>0$. Whenever $v$ has two children $l,r$, impose
$$
          a_v a_l a_r\ge1,\qquad
          a_v a_l a_r=1\ \text{if }\Delta=3.                      \tag{1}
$$
There is no further constraint at unary vertices or leaves.

On the path to leaf $i$ number the vertices starting at 1 for the root and including the leaf. Let $A_i$ and $B_i$ be the sums of the numbers $a_v$ in odd and even positions respectively. Choose a probability distribution $p$ on the leaves with positive entropy in **bits**,
$$
     H=-\sum_i p_i\log_2 p_i>0 ,
$$
where zero probabilities contribute zero. The two rates of the choice are
$$
                 A=\frac{\sum_i p_i A_i}{H},\qquad
                 B=\frac{\sum_i p_i B_i}{H}.                     \tag{2}
$$

Make finitely many such choices on successive subintervals of $[0,C]$. Start with $v_-(0)=0$, $v_+(0)=1$. Evolve both endpoints by
$$
                         v'=A(1-v)-Bv.                            \tag{3}
$$
For a constant piece of length $\tau$ this is the map $v\mapsto u+(v-u)e^{-(A+B)\tau}$ with $u=A/(A+B)$.

**Attainment.** Form the closed convex hull of the pairs $(v_-(C),v_+(C))$ and all diagonal pairs $(y,y)$ for $0\le y\le1$. For every $(a,b)$ in this hull, all laws supported on $[\Gamma a,\Gamma b]$ are weak limits of $Y_n$ on **connected trees at every sufficiently large order**, with $\alpha/n\to1/2$. The activity sequence is prescribed throughout.

For every $C^r$ probability density $f$ on the line supported there, the local version holds as well. With $P_n(j)=b_n\Pr(\alpha-X=j)$ and $\nabla P(j)=P(j+1)-P(j)$, one may arrange
$$
     \sup_{j\in\mathbb Z}\left|
              b_n^k\nabla^k P_n(j)- f^{(k)}(j/b_n)\right|\to0
                \qquad(0\le k\le r).
$$
For smooth densities one sequence works for every fixed $k$. This is a sufficiency result. The [support argument](support.md) discusses necessity.

## 2. Turning an arbitrary choice of leaves into equal path costs

We first replace a pattern by a larger, still finite pattern in which all paths have even length in **vertices**, identical odd and even sums, and uniform leaf probabilities. The rates can be made arbitrarily close to (2).

Approximate $p$ by a rational distribution of positive entropy. Entropy and the sums in (2) are continuous on the finite probability simplex. Choose a large multiple $m$ of the common denominator. Concatenate $m$ copies of the original pattern, meaning that after each leaf the next copy starts at a fresh child. If a path of one copy has an odd number of vertices, append a single unary step of cost $\epsilon>0$ after its leaf before starting the next copy. Apply the padding rule at the last copy too, allowing a new final leaf. Thus each copy starts in odd position.

Keep only paths along which original leaf $i$ was chosen exactly $mp_i$ times. Delete all vertices on no retained path. This can turn binary vertices into unary vertices but creates no new binary constraint. Concatenations obey (1) since at a join the old leaf has only one child. There are
$$
              L=\frac{m!}{\prod_i(mp_i)!},\qquad
              \beta=\log_2 L=mH+O(\log m)
$$
remaining leaves by direct counting and Stirling's formula. Their paths all have sums
$$
       A_{\rm tot}=m\sum_i p_i A_i,\qquad
       B_{\rm tot}=m\sum_i p_i B_i+
                    m\epsilon\sum_{i:\,\text{odd path length}}p_i .
$$
Indeed the padding always occupies an even position. Use uniform probabilities on the $L$ leaves. Taking $\epsilon$ small and $m$ large makes $A_{\rm tot}/\beta,B_{\rm tot}/\beta$ as close as desired to the chosen rates. Both $m$ and $\epsilon$ will be fixed before the order tends to infinity.

Call the resulting rooted tree a block. It matters that **all** its paths have the same two sums. Equal depth is unnecessary.

## 3. Realizing a repeated block

Put $R=\lambda_n^{1/3}$, so $\log_2 n\sim CR$. A block leaf is followed by one fresh child when another block or an ordinary terminal section follows. Each path of one block still includes that old leaf, ending before the new child begins. The old leaf now has one main child.

Use the ideal odds of [the alternating construction, §2](control.md). For a main vertex $v$ we want
$$
                     U_v=R/a_v+O(1).
$$
At every unary vertex prescribe $U_v=R/a_v$ exactly, to be obtained with one side child. At a binary vertex with equality in (1) take no side child and set
$$
                     U_v=\lambda_n/((1+U_l)(1+U_r)).
$$
The equality gives $U_v=R/a_v+O(1)$ whenever the two child targets have this form. At a binary vertex with strict inequality prescribe $U_v=R/a_v$ and use a side child. This is permitted only at $\Delta\ge4$ or with no cap.

These targets are consistent even after many repetitions. The binary recursion stops inside each fixed block since all its exit vertices are unary, so the implicit constants are uniform in the number of copies. For a vertex requiring a side child use target odds
$$
                   \frac{\lambda_n}{U_v\prod_j(1+U_j)}-1,
$$
the product taken over main children. At a strict binary vertex these odds tend to $a_va_l a_r-1>0$. At a unary vertex they are asymptotic to a positive constant times $R$, including at a transition to the next block or to an ordinary binary section. The bracketing trees of [the same proof](control.md) therefore apply, using $O(\log R)$ vertices per side. The targets through the final ordinary section are $R_*$ with $\lambda_n=R_*(1+R_*)^2$. At the upper end use the two-vertex interface there to make the first block present odds $R_*$ to the ordinary top. The interface preserves parity.

Thus for each step $v$ in a block the probability of occupancy given a vacant parent is
$$
                      1-\frac{a_v}{R}+O(R^{-1-\eta})
$$
for some fixed $0<\eta<1/4$ from the terminal choice. This estimate holds at every copy. The bracketing argument bounds the ratio of the two available odds at a parent by the ratio at one child, so there is no growth of the relative error through the repetitions.

Take the occupancy probability at the external parent of the block to be $v$. A step of cost $a$ sends this probability to $(1-a/R)(1-v)+O(R^{-1-\eta})$. Two consecutive steps with costs $a,b$ give $v+(a(1-v)-bv)/R+O(R^{-1-\eta})$. Every path of the block has an even number of steps and the block is fixed. Hence the probability at **every exit** is
$$
                v+\frac{A_{\rm tot}(1-v)-B_{\rm tot}v}{R}
                        +O(R^{-1-\eta}).
$$
The affine update has slope between zero and one for large $R$. Over $q$ repetitions with $q\beta/R\to\tau$, the accumulated error tends to zero. Summing the geometric progression gives (3) over duration $\tau$ with the two block rates. This argument uses no independence among siblings. It applies on every path conditional on the center state.

## 4. The number of terminals and the two height roundings

We explain how to substitute the blocks in a sign component of [the alternating construction, §§3–5](control.md). The noninteger values of $\log_2 L$ require one extra rounding.

Keep the nominal height $h'=h-O(1)$ with $h\sim CR$, and a required multiplier $1\le F'\le4$. Take **odd** $J\sim\sqrt h$. Use three branches as there. In each, the last ordinary binary section, after the last block exit, has $J$ binary steps from its first ordinary root to the bottom terminal roots. Thus one exit gives $2^J$ terminals. The transition from exit to terminal has $J+1$ steps, including the edge to the first ordinary root. The even parity preserves the exit probability with error $O(J/R)$.

For block $i$ on a piece of length $\tau_i>0$, with $\beta_i=\log_2 L_i$, use
$$
                    q_i=\left\lfloor\frac{(h'-2J)\tau_i}
                                                    {C\beta_i}\right\rfloor
$$
copies in succession. Then $q_i\beta_i/R\to\tau_i$. Put
$$
        U=h'+\log_2 F'-J-\sum_i q_i\beta_i,\qquad d=\lfloor U\rfloor .
$$
Since $\sum_i\tau_i=C$, we have $d=J+O(1)$. Begin each branch with $d$ levels of ordinary binary vertices, giving $2^d$ places for the first block with its interface.

Let $s=\lfloor J/4\rfloor$ and introduce two further ordinary levels beneath exactly
$$
                     \left\lfloor(2^{U-d}-1)2^s/3\right\rfloor
$$
of the positions at depth $s$ in each top. This multiplies the number of places by $2^{U-d}+O(2^{-s})$, preserving all path parities. Consequently before sign marking the terminal count satisfies
$$
                  N=3\cdot 2^d(2^{U-d}+O(2^{-s}))
                         \left(\prod_i L_i^{q_i}\right)2^J
                    =(1+o(1))\,3F'2^{h'} .                          \tag{4}
$$
The rounding is downward. The earlier fixed grid choosing $F'$ and the overall order can therefore be kept. Only the controlled components use this extra, finer interpolation.

The number of main vertices above the final ordinary sections is $O(N2^{-J})$. To see this, each block is fixed and has at least two exits. Counting from the bottom upwards, the number of copies at each preceding generation drops by a factor of at least two. The ordinary tops satisfy the same order bound. The total cost above the bottom sections, including the side trees, is $O(N2^{-J}\log R)=o(N)$.

## 5. From these components to the claimed laws

The remaining steps follow [the alternating construction](control.md). For clarity the properties used there are as follows.

* The center is asymptotically fair by its three children of odds near $R_*$. The top ordinary paths have length $O(J)$ and equal parity. They alternate with error $O(J/R)$ per path. Thus (3) gives the two conditional terminal probabilities up to $o(1)$, in an order determined by the top parity.
* For terminal probability $v$ the conditional shortfall from the unconditional maximum is $Nv/3+o(N)$ in mean and up to $o(N)$ in probability. Indeed all vertices above the last $J$ binary steps and their side trees cost $o(N)$. In those last steps the gains contribute $2/3$ per terminal, the expected counts $2(1-v)/3+v/3$, and terminal conditional shortfalls vanish per copy. Expose $\lfloor J/3\rfloor$ ordinary levels from the top as before. The largest remaining subtree has order $O(N2^{-\lfloor J/3\rfloor}\log R)$ since each surviving position has the same sequence of blocks below it, and the interpolation changes counts by at most a factor four. Independence below the cut and the $O(J/R)$ error probability of each cut state give the same concentration proof.
* The two opposite sign marks are obtained by shortening two top subbranches at depth $\lfloor J/2\rfloor$ before bracketing. The changed positions cost $O(N2^{-\lfloor J/2\rfloor}\log R)=o(N)$ in the estimates. They preserve the targets above the changes. Each mark reads its intended sign with probability tending to one.
* These statements and (4) are precisely the estimates used for the sign components in the convex combinations, including the added quantile breakpoints for different controls. The order budget there counts $3F'2^{h'}$ terminals with a fixed extra cost per terminal. The downward rounding and $o(N)$ overhead keep that upper budget valid. Its next grid point argument still gives $h\sim CR$ and the same limiting scale. The smoothing families are ordinary binary trees throughout. All high-frequency estimates use only these smoothing families after conditioning on the joining path and filler.

Thus the joining, rounding, lattice inversion and limiting argument apply for every finite list of fixed blocks. Finally take the initial rational probabilities, padding costs and repetition counts in §2 to approach the given rates. Solutions of (3) depend continuously on those finitely many rates. The diagonal and affine approximation argument at the end of [the preceding proof](control.md) gives the theorem for the entire closed convex hull.

## Finite checks

Run `python3 -IB pattern.py`. The standalone [checker](pattern.py) tests 2,672 retained paths in patterns with different depths, including zero-probability leaves and both binary cost rules. It checks the multinomial counts and computes both derivatives of the occupancy update at zero vacancy directly. It also tests exact rational interior odds, interface and bracket identities, and 792 cases of the noninteger height rounding by integer counts. It must reject a strict binary product at degree three and a path of odd length without its parity correction. These tests concern the finite steps of the argument. They do not compute the variational optimum.
