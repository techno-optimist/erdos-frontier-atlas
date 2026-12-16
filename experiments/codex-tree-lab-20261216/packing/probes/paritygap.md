# The exact leaf threshold for whole branches

This refines [the ternary bound](ternary.md). For each $t\ge1$, ask for the least nonnegative integer $l(t)$ such that **every** tree on $t+1$ vertices with a prescribed centroid adjacent to at least $l(t)$ leaves admits a whole-branch placement for every forbidden list. Thus each branch must use an independent set of the forbidden forest. The [original ordering problem](CENTROID.md) requires only the actual parent-child pairs to avoid that forest.

**Why keep branches whole?** In the [packing construction](HOLES.md) the second even exception of order $2t+2$ comes from a rooted tree $F$ with $t$ edges, subdividing each edge and adding a direct leaf at the root. Earlier placements may forbid a larger parent rank at each row. With independent rank sets for the branches of $F$, the algorithm can allocate rows from branch sizes alone. Within each set it then gives the largest ranks to vertices nearest the root. This works for every shape of that size, without further searches or knowledge of later requests. The theorem gives a sufficient condition for this packing step. Failure of the stronger test leaves open other ways to pack.

Write
$$
 N_h=(3^{h+1}-1)/2,\qquad M_h=(11\cdot3^{h-1}-1)/2\quad(h\ge1).
$$
The two sequences begin $4,13,40,121$ and $5,16,49,148$.

**Theorem, part 1.** For $t\le3$, $l(t)=0$. For $N_h\le t<N_{h+1}$ with $h\ge1$,
$$
 l(t)=
 \begin{cases}
 h-1 &\text{if }t<M_h\text{ and }t-N_h\text{ is odd},\\
 h   &\text{otherwise}.
 \end{cases}
$$
For example, one leaf suffices at $t=14$ although two are needed at $13$ and $15$. Two suffice again at $41,43,45,47$ between sizes requiring three. In the range where the displayed value is positive, the lower examples use two long paths and one fewer short arm. The [spider theorem](patharms.md) explains why the stronger whole-branch requirement matters.

Fix a bipartition $X,Y$ of a forest on $t$ vertices, with $|X|\ge|Y|$. Say that $g$ is missing at budget $k$ if $|Y|\le g\le|X|$ and no deletion of at most $k$ vertices leaves a bipartition having one class of size $g$.

**Theorem, part 2.** For $k\ge0$ and $L\ge1$, the smallest forest order admitting $L$ consecutive missing counts at budget $k$ is exactly
$$
 N_{k+1}+(L-1)3^k.
$$
Furthermore, any missing count $g$ satisfies
$$
 t<M_{k+1}\quad\Longrightarrow\quad 2g=t-k .
$$
For example, at one deletion the first missing count occurs at 13 vertices, and the first consecutive pair at 16.

## A missing count forces three large components

Prove the lower bound on forest order and the location assertion together by induction on $k$, treating trees first at each budget. For $k=0$ a nontrivial tree has nonempty sides, so at most $t-3$ intermediate counts when $t\ge3$. A tree of order at most four can miss a count only for the star on four vertices, which misses two.

Suppose $k\ge1$ and a tree has an interval of $L$ missing counts including $g$. Delete a vertex $v$ and take any selection of the components of the remainder. Use the original $X$ side in the selected components and the $Y$ side elsewhere. Record the sign of this count minus $g$. The sign is never zero. It is negative on the empty selection and positive on the full selection, since $g$ lies strictly between the original sizes.

Call a direction at $v$ **pivotal** if switching just its component can change this sign for some choices elsewhere. The count then crosses the entire missing interval. Subtract the fixed contribution from elsewhere. This component must itself have $L$ consecutive missing counts at budget $k-1$, since we spent just one deletion on $v$.

For an ordered edge $vu$ let $s_{vu}$ be the sign at $v$ with only the direction $u$ selected. The reverse entry $s_{uv}$ also equals the sign at $v$ with every direction except $u$ selected. The latter coloring and the one defining $s_{uv}$ agree away from the endpoints. The surviving endpoint contributes $[u\in Y]$ after deleting $v$ and $[v\in X]$ after deleting $u$. These are equal because $uv$ is an edge.

At a vertex with one pivotal direction, that edge has sign entries $(+,-)$ as viewed from the vertex. All other edges there have $(-,+)$. At a vertex with exactly two pivotal directions, the sign is a function of two bits, negative at $00$ and positive at $11$. Its values at $01$ and $10$ must coincide since otherwise only one bit matters. Thus the two pivotal edges both have equal sign entries, and the other edges have $(-,+)$.

Suppose for a moment that at most one vertex has three or more pivotal directions. Form the subforest of edges with equal sign entries. If nonempty it has at least two vertices of degree one. Only a vertex with at least three pivotal directions could have that degree, so the subforest must be empty. Each edge therefore contributes exactly one positive sign entry, for a total of $t-1$. Every vertex has a pivotal direction since the full and empty signs differ. Two pivotal directions would force equal entries. Thus every vertex with at most two pivotal directions contributes one positive entry. Under the temporary assumption there is therefore exactly one vertex $v$ with at least three pivotal directions, and all its entries $s_{vu}$ are negative.

In all cases some vertex has at least three pivotal directions. The induction hypothesis on three disjoint pivotal components gives
$$
 t\ \ge\ 1+3\big(N_k+(L-1)3^{k-1}\big)=N_{k+1}+(L-1)3^k .
$$

For the location assertion suppose $t<M_{k+1}\le4N_k$. Then at most three directions are pivotal at a vertex, and at most one vertex can have three. For two such vertices take two pivotal directions off their connecting path at each end. The four components would be disjoint, each of order at least $N_k$. Thus the special case of the sign argument applies.

At this $v$, selecting one of the three pivotal components gives a negative sign, selecting two gives a positive sign, and all other components are irrelevant to the sign. At least one pivotal component $C$ has size below $M_k$, since $M_{k+1}=3M_k+1$. Select exactly one of the other two pivotal components, and make any choices for the nonpivotal ones. If their combined contribution outside $C$ is $R$, switching $C$ crosses $g$. By induction,
$$
 2(g-R)=|C|-(k-1).
$$
The same equation holds if all choices outside $C$ are reversed, replacing $R$ by $t-1-|C|-R$. Adding proves $2g=t-k$.

For a disconnected forest at the same budget, switch the components independently without deleting any vertex initially. At least one component is pivotal for crossing $g$. Each such component must miss $L$ consecutive counts at budget $k$, giving the same size bound by the tree case. When $t<M_{k+1}<2N_{k+1}$ there is just one pivotal component. Switching it crosses $g$ for every choice elsewhere. Apply the tree assertion twice, reversing all outside choices as above. This proves the location assertion.

For the upper bound in part 1 use [the ternary bound](ternary.md) except when $t<M_h$ and $t-N_h$ is odd. In that case take $k=h-1$. Then $t-k$ is odd, so no count can be missing. Use [the same assignment](ternary.md) with $k$ singletons in reserve. If the smaller side already holds at least the largest branch size, use the forest lemma. Otherwise interpolate to make one side exactly that size.

## Sharp examples

For $d\ge3$ let $T_h(d)$ have three children at each internal vertex except on the last internal level, where each has $d$ leaf children. The height is $h$. Its order is $N_h+(d-3)3^{h-1}$, giving $N_h$ for $d=3$ and $M_h$ for $d=4$.

**Discrepancy claim.** After deleting $k\le h-1$ vertices, every bipartition of the remainder has signed size difference $D$ satisfying
$$
 |D|\ \ge\ d-1+(h-1-k).
$$

Assume the claim for now. To attain the size bound in part 2, take $h=k+1$ and $d=L+2$. For $t=|T_h(d)|$ the $L$ consecutive integers
$$
 |2g-(t-k)|\le L-1
$$
have the stated count since $t-k\equiv L-1\pmod2$. They lie strictly between the original color sizes by the discrepancy claim with no deletions. After $j\le k$ deletions, a coloring with one class of size $g$ would have discrepancy at most $L-1+k-j$. The claim requires at least $L+1+k-j$. All $L$ counts are therefore missing.

For part 1 take $d=3$ or $4$. For a target $t$ at least the order of $T_h(d)$, with the same parity, extend the tree by a path of the required even number of new vertices, attaching one endpoint to the root if needed. Give the resulting tree increasing ranks toward any chosen root to make a valid forbidden list. Prescribe $h-1$ singleton branches and two branches splitting the remaining $t-h+1$ ranks as evenly as possible. The prescribed root is a centroid. The required difference of the two large sizes is $d-3$.

If $k$ singleton ranks come from the original tree, the path loses $p=h-1-k$ vertices. Its remaining discrepancy has magnitude at most $p+1$, one per path component. The whole discrepancy therefore has magnitude at least $d-1+p-(p+1)=d-2$. This excludes the required whole-branch placement.

At $N_h\le t<N_{h+1}$ this proves $l(t)\ge h$ for every $t$ of the parity of $N_h$ and for every $t\ge M_h$ of the other parity. In the remaining cases $h\ge2$ and $t>M_{h-1}$. Use the construction at height $h-1$, choosing the matching parity, to obtain $l(t)\ge h-1$.

## Proof of the discrepancy claim

Use the [carry inequality (1)](ternary.md). Put $Q=-3$, $A=4d-3$ and $r=h-1$. The alternating sign total for a positive-rooted subtree of height $j\ge1$ is
$$
 W_j=(1-AQ^{j-1})/4,\qquad W_0=1 .
$$
This follows from $W_1=1-d$ and $W_j=1-3W_{j-1}$ thereafter. For $h=1$ the claim follows immediately. Assume $r\ge1$.

Restore signs on the deleted vertices, opposite to their parents, and normalize the root to be positive. As in [the ternary proof](ternary.md), $W_h$ equals the signed total $D$ of the undeleted vertices plus one signed term per deleted vertex. A deleted leaf contributes a signed unit. A deleted vertex of subtree height $j\ge1$ with $a$ children of its own sign gives the term $1-2aW_{j-1}$ up to sign.

For $j\ge2$, substituting $a=0,1,2,3$ gives a unit or a signed term of one of the forms
$$
 AQ^i,\qquad (1+AQ^i)/2\qquad (i\ge0).
$$
For $j=1$ the term with $a=d$ has magnitude $(A+1)/2$ and belongs to the second form. The others have magnitude at most $(A-3)/2$. Let $s$ count all small terms, including the units, and let $L$ be their signed sum. Group the $E=k-s$ remaining terms by exponent, writing
$$
 C(x)=\sum_{i\ge0}(2b_i+a_i)x^i,\qquad E\ge\sum_i(|a_i|+|b_i|).
$$
Thus $2W_h=2D+2L+AC(Q)+\sum a_i$. Set
$$
 B=2\sum_{i=0}^{r-1}Q^i-C(Q).
$$
Using $2W_h=2A\sum_{i=0}^{r-1}Q^i-(A-1)/2$ gives
$$
 \sum a_i=(A(2B-1)+1)/2-2D-2L.
$$
Define integer carries by
$$
 2\sum_{i=0}^{r-1}x^i-C(x)-B=(x+3)\sum_{i\ge0}q_i x^i,\qquad q_{-1}=B .
$$
For $0\le i<r$ the coefficient equation is $2b_i+a_i=2-q_{i-1}-3q_i$. Sum the [local inequality (1)](ternary.md) over these $r$ positions, using $2(|a_i|+|b_i|)\ge|a_i|$ at higher positions. With $e$ denoting parity, $q=q_{r-1}$ and $z=2B-1$, this gives
$$
 2E\ge2r+|2q-1|-|z|+
          \left|\sum a_i+e(q)-e(B)\right|.
$$
In particular $|z|\ge 2(r-E)+1$. Substituting the sum of $a_i$ and using $2|L|\le s(A-3)$ yields
$$
 \begin{aligned}
 2|D|&\ge2(r-E)-\tfrac12+(A/2-1)|z|-s(A-3)\\
 &\ge A(r-k)+3s+(A-3)/2 .
 \end{aligned}
$$
Since $(A-3)/2=2d-3$ and $D$ is an integer, this proves the discrepancy claim.

## Replay

Try [The missing count](pivot.html) offline. The page uses a tree recursion for the attainable counts. Run `node pivot_check.js` to compare it against all 286,016 colorings in a small catalogue and all 41,529 allowed deletion sets in the fifteen examples.

Run `python3 -IBO paritygap.py` alongside [ternary.py](ternary.py). For one deletion the script builds all distinct coloring tables of rooted trees through order 16. Every nontrivial rooted tree is obtained by joining a branch to a smaller rooted tree, and only these tables enter that operation. The union of missing counts over all trees at each order is empty through 12, then $\{6\}$, empty, $\{7\}$ and $\{7,8\}$ at 13 through 16. The script also checks the discrepancy claim and the stated gap with both neighboring counts attained for $3\le d\le9$ through height six, and through height seven for $d=3,4$. It verifies lower examples for the leaf threshold at every order from four through 200. The proof is independent of these finite tests.
