# From a circular order to an integer contradiction

This note completes the exclusion of 26 rich unit circles on ten points. The [census](CENSUS.md) and [direction sweep](ORDER.md) leave exactly one incidence system with a possible order. Its index is 1249, counting from zero. The system, reproduced in `last.json`, has 26 triples. No lower bound or external finite-case computation enters this upper bound.

Write $u_i\in\mathbb R^2$ for the unit vector with label $i$, and set $u_{-i}=-u_i$. They are linear combinations of ten unknown plane vectors. The matrix $W$ of these combinations has 20 rows. A **blocked pair** $(a,b)$ means $u_a+u_b\ne0$. The initial blocked pairs follow from distinctness and prescribed unit distances.

## 1. Noncancellation

For a signed six-term relation $r$ with $\sum_{a\in r}u_a=0$, a single antipodal pair implies a partition into three antipodal pairs by the four-term rule. If every partition has a blocked pair, block every pair in $r$, also with both signs reversed. Iterate to stability. For this frame all 51 six-term relations returned by `relations(W,3)` have all pairs blocked. The checker confirms each relation by integer addition. Each has six distinct absolute labels. The preceding sweep used just the 47 that were safe on its first pass.

## 2. A product identity

Identify each vector with a unit complex number $z$. For the six numbers $z_1,\ldots,z_6$ in one relation, let $e_k$ be their elementary symmetric functions. Then $e_1=0$ and $e_5=e_6\overline{e_1}=0$. In the polynomial $P(t)=\prod_j(t-z_j)$ the only possibly nonzero odd term is $-e_3t^3$. Subtract $P(z_i)=0$ from $P(-z_i)$ and take absolute values. This gives

$$
  \prod_{j\ne i} |z_i+z_j|=|e_3|>0
  \qquad(1\le i\le6).
$$

Write $H(a,b)=\log_2(2/|u_a-u_b|)$ when the chord is nonzero. In particular $H(a,-a)=0$. For a relation $r$ put $S_i=\sum_{j\ne i} H(r_i,-r_j)$. The five differences $S_1-S_j$, $2\le j\le6$, vanish. These give the first $51\cdot5$ entries in each row of multipliers.

Two further identities use the following labels.

| $a$ | $b$ | $c$ | $d$ | $f$ |
|---:|---:|---:|---:|---:|
| 2 | −5 | −13 | 11 | −16 |
| 2 | −5 | 10 | 17 | 20 |

In each row $2(u_a+u_b+u_c)=u_f-u_d$ by linear substitution. The absolute-value version of the triple identity in [ORDER.md](ORDER.md) gives

$$
  |u_a+u_b|\,|u_a+u_c|\,|u_b+u_c|
  =\big|\,|u_a+u_b+u_c|^2-1\,\big|
  = |u_d+u_f|^2/4.
$$

The first three factors are nonzero by the blocked pairs. Taking logarithms gives

$$
  2H(d,-f)-H(a,-b)-H(a,-c)-H(b,-c)=-3.
$$

The two multipliers on these left sides complete a row of 257 signed integers. Their sum is denoted by $e$. The combined expression $\sum c_{ab}H(a,b)$ therefore equals $-3e$. Chords are unordered and identified under simultaneous negation of their labels.

## 3. Positivity from Ptolemy

Fix an order $v_0,\ldots,v_{n-1}$ of the chosen representatives, here $n=20$, in a half-turn. Extend by $v_{i+n}=-v_i$ and periodically. First suppose the order is strict. Abbreviate the log chord between positions by $H_{i,j}$. For each block $(i,j]=\{i+1,\ldots,j\}$ with $2\le j-i\le n$, put

$$
 D_{i,j} = H_{i+1,j}+H_{i,j+1}-H_{i,j}-H_{i+1,j+1}.
$$

By Ptolemy applied to $v_i,v_{i+1},v_j,v_{j+1}$ the product of the diagonals equals the sum of the products of opposite sides. Hence

$$
 D_{i,j} = \log_2\left(1+
 \frac{|v_i-v_{i+1}|\,|v_j-v_{j+1}|}
 {|v_i-v_{j+1}|\,|v_{i+1}-v_j|}\right)\ge0 .
$$

Give the block weight $D_{i,j}$ when $j-i<n$ and $D_{i,j}/2$ when $j-i=n$. In the latter case the weight is $H_{i+1,j}$, since both diagonals are diameters and the other two chords are equal. Blocks that differ by a half-turn are identified.

**Decomposition.** For a pair of positions $p<q<p+n$, $H_{p,q}$ equals the sum of the weights of all blocks containing $p,q$ along this arc. To see this, let $F_{p,q}$ denote that sum. For $q-p=n$ the sum is empty, and for $q-p=n-1$ it consists of the single boundary weight $H_{p,q}$. For smaller separations,

$$
 F_{p,q}-F_{p-1,q}-F_{p,q+1}+F_{p-1,q+1}=D_{p-1,q}.
$$

Indeed the only remaining block starts at $p$ and ends at $q$. The same recurrence holds for $H$, proving the identity by decreasing separation. The shorter representative of a chord and its antipodal copy never both occur in a block of at most $n$ consecutive positions.

Consequently, the coefficient on a block weight is the sum of the $c_{ab}$ on unordered pairs of labels inside that block. A certificate checks all $20\cdot19=380$ block sums and $e$ are nonnegative. It also checks that either $e>0$ or some positive block sum has both outer gaps strictly positive. This contradicts $\sum c_{ab}H(a,b)=-3e$.

**Ties.** Distinct labels may denote the same vector. Approximate the order by strict orders converging to it, preserving antipodes. The combined expression is continuous at the limit since all its input chords have been certified nonzero. All block weights remain nonnegative. A weight with both outer gaps forced positive has positive lower limit, since the denominator in the displayed ratio is at most four. For a gap between consecutive labels $a,b$, blocking $(a,-b)$ certifies strictness. The perturbations are used only for the decomposition and positivity, so no incidence equation is asserted on them.

## 4. Coverage

The signed permutations in `ptolemy.py` are checked to preserve the blocked-pair set. For each, write $W'$ for the permuted signed rows. Exact elimination verifies $\operatorname{rank} [W\ W']=\operatorname{rank} W=10$, so every permuted vector assignment still lies in the required column space. These are exactly the hypotheses needed after the sweep. An order can be cyclically shifted in the full turn and reversed by reflection. Rotating a tied order can leave antipodal representatives at the two boundaries of a closed half-turn. The perturbation argument and the sector proof both allow this. The checker constructs the images explicitly and compares their union to the actual order list. It assumes no group size, orbit size or uniqueness of any geometric configuration.

The 3,144 records in `multipliers.txt.gz` cover 24,980 orders. Each line begins with a zero-based order number followed by 257 integers as above. A numerical linear optimization guided the search, with integral reconstruction on the tight equations. Replay uses only addition, multiplication and comparisons of integers.

Four orders remain in the class represented by order 78. There are two separate contradictions. [AFFINE.md](AFFINE.md) strengthens the log calculation using sixteen weighted arithmetic-geometric mean inequalities. The second argument below starts again from the linear frame, the order and the blocked pairs.

## 5. Independent sector proof of the exceptional order

Rotate the first representative to $(1,0)$ and append its antipode at the end. Coordinates of the 21 rays are real linear forms in 20 variables. Write $X$ for the first horizontal coordinate and impose that the first vertical coordinate is zero. Use $X=1$ to homogenize every constant.

Parametrize the upper half-circle by

$$
  p(t)=\frac{(1-2t,\ 2t(1-t))}{(1-t)^2+t^2},\qquad 0\le t\le1 .
$$

Its angle increases from zero to $\pi$ because $\tan(\theta/2)=t/(1-t)$. Each parameter is assigned a closed interval. Start with the first and last endpoints fixed and every other interval equal to $[0,1]$. Split one interval at its midpoint. In the left branch clip earlier upper endpoints to that midpoint, and in the right branch clip later lower endpoints to it. This covers every nondecreasing assignment, including ties.

For endpoints $a_i,b_i$ of an arc and a representative $v_i$ on it, use the following homogeneous linear inequalities.

* The vertical coordinate is nonnegative. Horizontal coordinates are nonincreasing, strictly decreasing across every certified positive gap.
* For any selected unit $p$, $X-p\cdot v_i\ge0$. The endpoints give $(a_i+b_i)\cdot v_i\ge(1+a_i\cdot b_i)X$, by projection onto the mid-angle. Also $\det(a_i,v_i)\ge0$ and $\det(v_i,b_i)\ge0$.
* For $i<j$, $(a_i+a_j)\cdot(v_j-v_i)\le0$ and $(b_i+b_j)\cdot(v_j-v_i)\ge0$. The chord points in direction $\pi/2+(\theta_i+\theta_j)/2$ if nonzero. Both endpoint means bound this mean from their respective sides within a half-turn. An antipodal endpoint pair has zero sum, which gives a trivial inequality.

Each row is multiplied by a positive common denominator. A leaf of `tree.txt` lists rows with a nonnegative dependence modulo the first vertical coordinate. At least one row with positive coefficient must be strict. The integer checker recovers the dependence by elimination, giving a contradiction. The tree is in preorder. A positive singleton splits the indicated zero-based parameter, and $-1$ starts a leaf. The checker reads both children at every split, tests 481 leaves and rejects any trailing data.

This exhausts all 24,984 orders and rules out 26 or more distinct rich unit circles. The [lower certificate](README.md) then gives the exact ten-point value.
