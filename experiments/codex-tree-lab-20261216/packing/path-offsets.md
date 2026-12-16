# Arbitrary roots on paths at every odd order

[Move the marks](paths.html) · [Construct a packing](path_offsets.py) · [Check the browser version](paths_check.js)

**Proposed theorem.** For odd $n$, give a path on each of $1,\ldots,n$ vertices an arbitrary root. There is an edge partition of $K_n$ into copies of the paths such that the $n$ root labels are distinct.

**Stronger distance statement.** Write $n=2m+1\ge3$. Given any list of $m$ integers in $1,\ldots,m$, with repetitions allowed, decompose $K_n$ into $m$ Hamilton cycles and mark two vertices on each. The shorter arc lengths between marks must be the listed numbers, one per cycle. All $2m$ marked labels must be different. We show this is always possible. The construction chooses the decomposition as well as the marks.

By [adjoining a common vertex](rooted.md), this also packs a list formed by adding one leaf at any specified vertex of each path. The added leaves all go to the same point. The [prime-order method](walecki.md) allows extra restrictions on rotations, but uses primality. Here even the number of pairs of paths can have arbitrary factors.

This is an AI-assisted proof draft for checking. Two ingredients do different jobs. The argument here assigns each pair of paths to a Hamilton cycle and chooses the two root positions after identifying finite vertices in pairs. The [lifting proof](rooted-lifts.md) separates the two representatives of each pair of vertices. Neither argument assumes a general rooted packing theorem.

## 1. From paths to distances

At $n=1$ the path claim is immediate. For the distance statement, $m=1$ is a triangle. For $m=2$ take the complementary cycles on five labels in steps 1 and 2 modulo five. On each one take any pair at its requested distance, then translate the second pair to avoid the first. At most four of five translations conflict. Henceforth take $m\ge3$ for the distance argument.

Here is the deduction for paths at any $n\ge3$. Set aside the singleton. Pair complementary **edge lengths** $\ell$ and $n-\ell$, for $1\le\ell\le m$. They cut a Hamilton cycle into two arcs.

Choose an endpoint of each path. If the distances of their roots from these endpoints are $a,b$, put
$$
              \|z\|=\min(z\bmod n,(-z)\bmod n),\qquad d=\|a+b\|.
$$
We use residues from zero. If $a+b$ is zero or $n$, reverse the choice of endpoint on just one path to make $d>0$. If two positions in the cycle are at circular distance $d$, take them as the roots. Indeed choose the direction so their directed difference is $a+b$ and put the common endpoint $a$ steps from the first root towards the second. The two paths then run in opposite directions from this cut point. We can choose the endpoints separately for each pair.

The goal is now to realize the $m$ prescribed distances on $m$ Hamilton cycles that partition the edges. The $2m$ selected positions must use distinct labels. One unused label goes to the singleton. The same deduction works for **any** list of $m$ pairs of positive edge lengths adding to $n$ per pair, even with repeated lengths. Only the orders of the paths are allowed to repeat in this extension. The roots still need distinct images.

## 2. Project the cycles

Use labels $\infty$ and two copies of each class in $\mathbb Z_m$. Start cycle $i$ at $\infty$, and write its class sequence as
$$
 i+b_1,\ldots,i+b_m,\ i+b_m,\ldots,i+b_1,\qquad
 b_j=(-1)^{j+1}\lfloor j/2\rfloor \pmod m .
$$
Use opposite copies in the two appearances of each class. The relative class $x\in\{0,\ldots,m-1\}$ occurs at positions $\pm(2x+1)$ modulo $n$. The [lifting proof](rooted-lifts.md) explains how to choose the copies to make a Walecki decomposition, including the following freedom.

For $1\le k<m/2$, use each projected edge $\{v,v-k\}$ once, **except one**. Replace that edge by $\infty$ paired with either of its endpoints. Assign these $m$ requests bijectively to the projected cycles, selecting the desired positions in each. They can then be lifted simultaneously with distinct actual labels. No coprimality condition on $k,m$ is required. We call the pair using $\infty$ special.

There is also a simple $k=0$ option. Each cycle takes both copies of one class, the classes being distinct. At most one of these pairs may instead use $\infty$ and one copy of its class. Any choice of the decomposition works.

### Assigning offsets

For a regular pair choose an **offset** $x$ specifying the relative classes $x,x-k$ in its cycle. If a special pair can use $\infty$ and relative class $s$, we can give it either offset $s$ or $s+k$, since we have a choice of endpoints of the omitted edge. The step $k$ is common to all pairs.

It suffices to make the sum of offsets zero modulo $m$. By [Marshall Hall Jr., *A Combinatorial Problem on Abelian Groups*, 1952](https://doi.org/10.1090/S0002-9939-1952-0050579-7), a list of $m$ residues summing to zero is the multiset of differences $\pi(i)-i$ of some permutation of $\mathbb Z_m$. Assign the request of offset $x$ to a cycle $i$ with this difference, matching occurrences separately. Its edge starts at class $i+x=\pi(i)$. Thus the starting classes are all distinct, as required.

### Constructing the permutation

Here is a direct quadratic implementation of the Hall step. Treat the
offsets as distinct occurrences, including equal values. An occurrence
of $d$ assigned to row $u$ uses target $u+d$. Keep both the chosen
rows and the targets distinct.

Insert the offsets one at a time. Except on the final insertion, choose
two distinct free rows $u,v$ and let $C=u+v+d$. Place $d$ in row $u$
at target $C-v$. If the target was free, the insertion is done.
Otherwise displace its previous occupant from row $w$, and continue
with the two free rows $v,w$ and the displaced offset $C-v-w$.
The value of $C$ remains fixed.

To see termination, let $R$ be the partial inverse sending each occupied
target to its row **before this insertion began**. Until a free target
is found the second row follows the map $v\mapsto R(C-v)$.
This partial map is injective and its image excludes the initial free
row $v$, so the walk cannot repeat. This also justifies using the
original $R$ in the argument. New second rows give new targets and
hence their occupants have not yet changed. There are at most $m$
trials. On the final insertion the unused target minus the unused row
is exactly the remaining offset, since all offsets sum to zero.

Each insertion takes at most $O(m)$ operations with a table of target
occupants. See also [del Lungo, Marini and Mori, §3](https://doi.org/10.1016/j.disc.2008.06.018) for quadratic-time algorithms for this permutation problem. The function `assign` in the [constructor](path_offsets.py) implements this step.

## 3. A small even distance suffices

For $1\le d\le m$, let $J(d)$ be the unique $j\in\{1,\ldots,m\}$ such that $\|2j\|=d$. For even $d$ it is $d/2$, and for odd $d$ it is $(n-d)/2$.

Every distance can use a special pair. Take $s=(d-1)/2$ if $d$ is odd or $s=m-d/2$ if $d$ is even, since $\|2s+1\|=d$.

Suppose the minimum index is $k<m/2$. Choose one pair of index $k$ to adjust the sum and any **other** pair to be special. For each regular pair of index $k$, **any** $k\le x<m$ works. Use the positions $2x+1,2(x-k)+1$. For a larger index $j>k$ choose
$$
 x=\begin{cases}
 (k+j-1)/2 & k+j\text{ odd},\\
 m-(j-k)/2 & k+j\text{ even}.
 \end{cases}                                                     \tag{1}
$$
Here $k\le x<m$. Use one positive and one negative position. Their difference is $4x+2-2k$, congruent to $2j$ or $-2j$ modulo $n$.

Leaving the adjustable offset and the choice of special endpoint to the end, we can change the total by any element of
$$
                     [k,m-1]+\{0,k\} \pmod m .
$$
These are all residues since $2k\le m$. This settles every list containing an even distance strictly below $m$.

In the remaining cases all distances are odd or equal to $m$. A constant list is immediate at $k=0$ without a special pair, since all offsets are equal.

## 4. Offsets for the remaining lists

Let $r=\lfloor m/2\rfloor$. Write $d=2t+1$ for an odd distance. When $m$ is even also use $t=r$ for $d=m$. In all cases $0\le t\le r$ and $J=m-t$. A special pair can take $s=t$ since $\|2t+1\|=d$. The offset for two copies in one class, with $k=0$, is
$$
 c_t=b_{m-t}=
 \begin{cases}
   (m+t)/2 & m+t\text{ even},\\
   (m-t-1)/2 & m+t\text{ odd},
 \end{cases}                                                      \tag{2}
$$
where $b$ is taken modulo $m$. Indeed $\|4c_t+2\|=d$.

Call $x\ge k$ a high offset and $x<k$ a low one. For every allowed positive $k<m/2$ and every request here we have $J>k$. By (1) the high offset is
$$
    x=\begin{cases}
        c_t+l & k=2l,\\
        -c_t+l & k=2l+1
       \end{cases}\pmod m .                                       \tag{3}
$$
For a low offset, the relative classes are $x,x-k+m$. Taking the same signs on their odd position numbers gives distance $\|2(m-k)\|$, so if $k=t>0$ **any low offset** works. Taking opposite signs instead gives $\|4x+1-2k\|$. For $t<k$, one solution is
$$
 x=\begin{cases}
 (k+t)/2 & k+t\text{ even},\\
 (k-t-1)/2 & k+t\text{ odd}.
 \end{cases}                                                      \tag{4}
$$
If $m=2r$, this low choice changes (3) by $r$ modulo $m$.

Let $S=\sum c_t$ for the whole list and designate one request $e$ with parameter $t_e$ as special. Put
$$
       z=S-c_{t_e}+t_e,\qquad w=S-c_{t_e}-t_e,\qquad
       U_k=\{-\lfloor k/2\rfloor,\lceil k/2\rceil\}.
$$
All high offsets and the two special endpoints solve the sum condition if
$$
        z\in U_k \quad(k\text{ even}),\qquad
        w\in U_k \quad(k\text{ odd}).                              \tag{5}
$$
Indeed the sum before adding the optional $k$ is $z-l$ or $-w-l$ respectively, because there are $m-1$ regular pairs. The even rule includes $k=0$. When $m$ is even, a regular $t<k$ also permits the additional targets $r+U_k$ by (4).

## 5. Odd $m$, or a distance equal to $m$

For odd $m=2r+1$ we can settle the entire remaining case of odd
distances at once. If they are all equal, $k=0$ works without a
special pair. Otherwise use the largest $t$ as the step $k$,
so $1\le k\le r$. Keep one occurrence of this maximum regular and
choose any other request as special. The adjustable low offset at the
maximum together with the two choices of special endpoint gives
an interval of $2k$ consecutive possible sums.

Each of the remaining $m-2$ requests increases the number of possible
sums by at least one until all residues occur. Indeed each has two
options differing by $\delta$ with $\gcd(m,\delta)<2k$.

* If $t<k$, twice the difference between (3) and (4) is
  $\pm(2t+1)$ modulo $m$, giving the claim since $m$ is odd.
* If $t=k\ge2$, take adjacent low offsets. For $t=k=1$ use
  low offset 0 and high offset $r$.

A proper subset containing an interval of length $2k$ cannot be
invariant under such a difference, since that interval meets every
coset of the subgroup it generates. Each addition retains a translate
of the interval. Thus we reach all $m$ residues, including zero.

Now let $m=2r$ and suppose a distance $m$ occurs. Again the constant
list is immediate. Take a distance $m$ as special, so $z=w$ modulo
$m$. Write $a<r$ for the smallest regular $t$. Use
$$
        V_j=\bigcup_{k=0}^{j}U_k=[-\lfloor j/2\rfloor,\lceil j/2\rceil].
$$
By (5), $V_{r-1}$ is covered. The remaining residues are $r+u$ with
$u\in V_{r-1}$.

Put $V_{-1}=\varnothing$. If $a<r-1$, the targets $r+U_k$ with $a<k<r$ leave at most $u\in V_{a-1}$,
since $U_{a+1}$ contains the last point added at step $a$. This already
finishes $a=0$. For $a>0$ take $k=a$. The regular request with $t=a$
has high offset $r+a$. Switching it to a low offset and choosing either
special endpoint changes the sum by any element of $[r-a,r+a-1]$.
For $a=2l$ we need the change $r+l-u$, and for $a=2l+1$ the change
$r+l+u$. Both lie in that interval for every $u\in V_{a-1}$.

If $a=r-1$, only $m-1$ and $m$ occur. Their offsets $c_{r-1},c_r$
differ by $r$ modulo $m$, so $S=0$ or $r$. Use $k=0$ without a special
pair in the first case. In the second keep distance $m$ as special
and use $k=r-1$. Now $z=w=-c_r$ modulo $m$. For $r=2v$ this gives
$w=v\in U_{2v-1}$, and for $r=2v+1$ we get $z=-v\in U_{2v}$.

## 6. Even $m$ with every distance odd

Let $m=2r$. We may suppose $a=\min t<b=\max t<r$.
If $2b\ge r$ use $k=b$, keeping one maximum and one minimum regular
and choosing any other request as special. As before the maximum and
the special pair give an interval of length $2b$. The minimum contributes
a choice of two translates differing by $r$, covering every residue.

Suppose $2b<r$. Reserve one minimum as regular and try every other
request as the special pair. Write $L=\lfloor r/2\rfloor$,
$u=\lfloor a/2\rfloor$ and $v=\lceil a/2\rceil$.
Use (5) at all steps and its extra targets $r+U_k$ for $k>a$.
The possible missed residues are as follows. An interval with its
lower endpoint above its upper endpoint is empty.

| | Missing $z$ from even steps | Missing $w$ from odd steps |
|---|---|---|
| $r=2L$ | $(r+[-u,u])\cup\{L,3L\}$ | $r+[1-v,v]$ |
| $r=2L+1$ | $r+[-u,u]$ | $(r+[1-v,v])\cup\{L+1,3L+2\}$ |

Indeed the even targets before translation are the integers from
$-\lfloor(r-1)/2\rfloor$ to $\lfloor(r-1)/2\rfloor$, and the odd
targets fill $[1-L,L]$. The translates available skip exactly the
steps $k\le a$, giving the table.

Suppose every choice of special pair fails. Its parameter $t$ satisfies
$z-w=2t$ modulo $m$, with $2a\le2t<r$. The two intervals centered near
$r$ have differences in $[-a,a-1]$, which excludes this possibility.
Thus if $r$ is even we must have $z=3L$, and if $r$ is odd we must
have $w=L+1$. The other isolated residue in each row would give a
negative difference strictly greater than $-r$. The remaining interval
in that row now confines all the possible $t$ to an interval of width
at most $a/2$.

But $t-c_t$ in the first case and $-t-c_t$ in the second are injective
modulo $m$ on such an interval in $[a,r/2)$. Indeed, adding $r$,
their respective values at $2j$ are $j,-3j$, and at $2j+1$ they are
$3j+2,-j$. Each column has range less than $m$. Equality for opposite
parities would make the larger parameter three times the smaller
plus one, impossible in this interval.

Therefore all $m-1$ requests other than the reserved minimum have a
common value $t=b$. Now take the minimum as special and $k=b$. For
$b\ge2$ the other requests can take low offsets 0 or 1 independently.
For $b=1$ they can take 0 or $r+1$, whose multiples cover the subgroup
of index $\gcd(r+1,2r)\le2$. The optional increment 1 at the special
pair then suffices. In either case zero is attainable. This proves
the theorem.

## 7. Cost and checks

The construction takes $O(m^2)$ operations on words of $O(\log(m+1))$
bits. The [offset rules](rooted-offsets.md) find the positions in that
bound, the displacement algorithm above assigns the cycles in quadratic
time, and the [spanning tree method](rooted-lifts.md) chooses the signs
in quadratic time. Finally cut the cycles in time proportional to the
number of edges. Listing the cycles or paths in full already takes
quadratic space and time.

Run `python3 -IB path_offsets.py` here with Python 3.9 or newer. For your own packing, give one zero-based position for each path in increasing order. For instance, this specifies nine paths.

~~~sh
python3 -IB path_offsets.py 0 1 0 1 2 3 2 6 3
~~~

The [constructor](path_offsets.py) uses these rules and also has a
separate search over the actual positions. The search tracks the
residue of the partial sum and whether a special pair has been used.
This slower cross-check need not produce the same schedule.
The verifier in [walecki.py](walecki.py) checks path shapes, prescribed
root locations and every edge of the complete graph.

The default run covers all 89,439 profiles up to path reversal over
odd orders through 11, plus 155 examples through 63. For both methods
it also checks the cycles and marks for all 33,098 distance multisets
over odd orders through 19. The rules use a nonzero step sharing a
factor with $m$ in 4,565 cases and the search does so in 125. The
Hall insertion test covers all 126,126 zero-sum lists through $m=7$.

Two smaller checks isolate the [arithmetic](rooted_universal.py) in
the last three cases and the [selection rules](rooted_offsets.py).
The latter includes a family where a scan of all high offsets with
a single adjustable minimum fails.

~~~sh
python3 -IB rooted_universal.py
python3 -IB rooted_offsets.py
~~~

The proof at arbitrary order is the argument above together with the
[lifting theorem](rooted-lifts.md).

## Interactive version

Download [A place for every mark](paths.html) and open it in a browser. Move either slider in Paths, or switch to Distances and choose a separation for each cycle. The Distances example has 37 labels and uses the difficult list in the [offset note](rooted-offsets.md). The page uses a separate dynamic program and either orientation of a path. The slider positions start at 1. Host labels start at 0. The Python constructor can return a different valid answer.

Run `node paths_check.js` with Node 20 or newer to check the embedded constructor. It re-counts edges and marks on the 89,438 path profiles up to reversal at odd orders 3 through 11, on all 125,476 distance multisets through order 21, and on 2,000 additional placements through order 41.
