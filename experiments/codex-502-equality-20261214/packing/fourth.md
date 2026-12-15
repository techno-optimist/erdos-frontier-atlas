# Nonspherical sets with squared distance ratio 3 to 4

In the notation of [the nonspherical maximum](nonspherical.md),
for $m=4$, $h=n-1$ sufficiently large, the answer is
$$
 U(n,4)=J(h,4)+
 \begin{cases}
   3 & h\equiv1,4,7,10\pmod {12},\\
   4 & h\equiv0,2,3,8\pmod {12},\\
   5 & h\equiv5,6,9,11\pmod {12}.
 \end{cases}
$$
This note evaluates the finite pattern procedure of that proof.
Use its terminology, especially the A and B vectors $w_i$,
the supports $S_i$, and conditions (1), (4). For a pattern with
$k$ points write $t$ for its least packing loss.

## 1. Excluding rank two

There is at least one B vector. The B types have squared lengths
$0,1,2$, support sizes $2,1,0$ and $b$ values $6,5,4$, respectively.
If $K$ has rank two, a vector $c$ satisfies $w_i\cdot c=b_i$ for
all $i$. Thus no B vector is zero.

Suppose some B vector has squared length 2. Take this vector
to be $(\sqrt2,0)$ with $c=(2\sqrt2,y)$ and $y\ge0$.
An A vector $(p,q)$ of squared length $g$ has $p=0$ or $-1/\sqrt2$
by (4), and $2\sqrt2p+yq=g$. Hence $q>0$ and the possible $y^2$ are
$$
  1,2,3,4 \quad\text{or}\quad
   \frac{(g+2)^2}{g-1/2}\in\{18,32/3,10,72/7\}.
$$
These are distinct. A second B vector must have first coordinate
$-1/\sqrt2$ since a negative collinear multiple cannot have
positive inner product with $c$. Thus $y^2$ would be $24$ for
squared length 2 or $98$ for squared length 1. Neither accommodates
an A vector.

Suppose instead that all B vectors have squared length one. Only
one occurs, because two of them would have to be opposites.
Use coordinates $(1,0)$ and $c=(5,y)$ with $y\ge0$.
An A vector $(p,q)$ of squared length $g$ satisfies $5p+yq=g$
and has first coordinate $0,-1$ or $1$ by its intersection with
the singleton B support. The three lists of possible $y^2$ are
$$
 \{1,2,3,4\},\qquad
 \left\{\frac{(g+5)^2}{g-1}:g=2,3,4\right\}=\{49,32,27\},
 \qquad
 \left\{\frac{(g-5)^2}{g-1}:g=2,3\right\}=\{9,2\}.
$$
Here $p=1$ forces the A support to be nonempty, and $p=\pm1$
with $g=1$ is impossible by the equation for $c$.
The only overlap, at $y^2=2$, would give $(0,\sqrt2)$ and
$(1,-\sqrt2)$ of inner product $-2$. They would need at least
two common labels, impossible for the latter's singleton support.

Thus in rank two there are at most two distinct vectors, with
neither shared between the A and B types. The column space then
contains $e$, a contradiction.

## 2. The rank-one alternatives

A B vector of squared length 2 is impossible. Its support is empty,
so in rank one an A vector would have to satisfy
$\sqrt{2g}\in\{0,1\}$. With B only, a second vector of squared
length one is excluded by integrality and one of squared length two
would have the same $b$, so $e$ belongs to the column space of
$(w,b)$.

If a B vector has squared length one then all B vectors have
squared length one and there are at most two. A vectors must also
be units, by the singleton B support and (4). For each B, all A
vectors of the same sign must contain its label in their supports,
so at most one such A occurs. With two B vectors this gives
$k\le4$. With one B both A signs must occur, since otherwise only
one A vector type is used and the two columns $w,b$ span $e$.
The A triangle of the B sign meets every opposite A triangle,
and their intersections avoid the B label by (4). The opposite
triangles are pairwise disjoint, so again $k\le4$.

The last case is a zero B vector. It is the only B. Both signs of
A occur as in §5 of [the nonspherical maximum](nonspherical.md).
An A vector of squared length 4 has empty support and cannot meet
an opposite one as required by (4). Among squared lengths $1,2,3$,
the integer condition on the square root of the product forces
equal lengths on opposite sides. Each opposite pair shares at least
$g$ labels from supports of size $4-g$, so $g\le2$. For $g=2$
there are no repetitions and $k=3$. For $g=1$ write $r,s$ for
the counts of positive and negative A vectors, so
$$
       k=1+r+s,\qquad 1\le r,s\le3.
$$
Their supports are triangles, disjoint on each side, with each pair
across the sides meeting in one or two labels. In particular the
$2$-element B support cannot be contained in any one triangle.

## 3. Leave costs and equality

As in §4 of the same proof, set $a=(h-1)\bmod3$ and
$z=h\lfloor(h-1)/3\rfloor\bmod4$. The number of deficiency units
available is $z+4t$. For $a=0$, $z$ is $0$ or $2$. For $a\ne0$,
$z$ is $0$ or $2$ if $a=2$, and $0$ or $1$ if $a=1$.

For $a\ne0$ and $k\ge5$ we are in the triangle case. Each label
in a cross intersection has degree at least three in the forbidden
graph $L$, hence needs at least one unit. There are at least $rs$
such labels, at least $3,6,9$ for $k=5,6,7$ respectively. Thus
$$
       k-t\le
       \begin{cases}4&z=0,\\5&z>0.\end{cases}
$$
Smaller $k$ satisfy this as well. Take the nine entries of a $3$
by $3$ grid for labels, with its rows and columns as the two systems
of triangles and two fresh labels for the B support. These data meet
(4), with $w$ of opposite unit signs on the two systems and zero
on B. The two signs imply $e\notin\operatorname{span}(w,b)$.
All nine grid labels have forbidden degree four, the other two
degree one. The test in §4 gives exactly
$t=\lceil(9-z)/4\rceil$, attaining both upper bounds.

For $a=0$ a nonempty forbidden graph requires $t\ge1$, since
$z\le2$ cannot support a nonempty graph of minimum positive degree
three. In particular $k=4$ implies $k-t\le3$, since its pattern
includes a triangle. For $k\ge5$ let $d$ count the double
intersections of triangles on opposite sides. The union of the
triangles has $3(r+s)-rs-d$ labels, of which at least $rs-d$
have forbidden degree four or more. Thus their required units
number at least $3(r+s)-2d$. Here $d=0$ if one side has size
three, and $d\le2$ when $r=s=2$. The lower bounds on required
units for $k=5,6,7$ are therefore $8,15,18$ respectively, giving
$k-t\le3$ in all cases.

When $a=z=0$, take four vectors, one of each sign of each
type, all units. For the two A supports take triangles
$\{1,2,3\},\{1,2,4\}$. Take $\{3\},\{4\}$ for the corresponding
B supports of their signs. These data satisfy (4) and
$e\notin\operatorname{span}(w,b)$, since the A rows have opposite
signs with the same $b$. Take the leave to be the complete graph
on these four labels, realizing $t=1$.

When $a=0,z=2$, take the grid above with labels in
$(\mathbb Z/3)^2$, now choosing the B support inside a diagonal
of slope one. It meets each triangle in at most one point.
Use all row, column and slope-one diagonal edges as the leave.
Its nine vertices have degree six, requiring exactly eighteen
units. Hence $t=4$, and again $k-t=3$. This proves the formula.
