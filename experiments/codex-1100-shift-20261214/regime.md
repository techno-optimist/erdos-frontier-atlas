# When the run length grows with the number of primes

Use $g_r(k)$ from [longlimit.md](longlimit.md). Here $r$ varies with
$k$ and we count starts of windows of $r$ pairwise disjoint subsets.
The subset model and prime realization are as in [limit.md](limit.md).
All orders are strict and come from positive weights.

* For $k<3r/2$ the exact values are
  $$
    g_r(k)=
       \begin{cases}
        0&k<r-1,\\
        1&k=r-1,\\
        2&k=r,\\
        k-r+3&r+1\le k<3r/2 .
       \end{cases}                                                \tag{1}
  $$
* Suppose $r\to\infty$ and $k/r\to\alpha>1$ with $\alpha$ fixed
  and nonintegral. Then
  $$
                     g_r(k)=\Theta_\alpha(k^{\lfloor\alpha\rfloor}). \tag{2}
  $$
* If $k/r\to2$, put $s=(k-2r)_+$. Then
  $$
            g_r(k)\asymp k(1+s).                    \tag{3}
  $$
  In particular the logarithm is $\log(k(1+s))+O(1)$.
* If $r\to\infty$ and $k/r\to\infty$, the finite estimates of
  [strings.md](strings.md) give
  $\log g_r(k)\sim (k/r)\log r$ jointly. Indeed use
  $t=\lfloor(k-r)/(r+1)\rfloor$ in its lower construction, so
  $t\sim k/r$. The upper estimate there has the same leading term.

At each [higher integer transition](integer.md) we have a
moving-carry lower bound and a logarithmic saving over the trivial
upper bound. The orders of these two estimates still differ.

## 1. Long overlapping windows

Call a window positive if it does not contain the empty set.
There is at most one further start. A singleton is a subset consisting
of just one atom.

Consider two positive successful windows of length $t$, one entirely
before the other in the order, on $K$ atoms. Let $a,b$ be the numbers
of singletons in the first and second. The first window cannot use
any atom occurring as a singleton in the second, by positivity of
the weights. Thus
$$
              2t-a+b\le K,\qquad 2t-b\le K.                     \tag{4}
$$
In particular $K\ge 3t/2$ since $a\le t$.

If the two windows are consecutive with no intervening subsets, then
in fact $K\ge2t-1$. We may assume $K<2t$, hence $a>0$. Let $p$ be
the lightest singleton atom in the first window. A subset in the
second meeting any of the $a$ singleton atoms has at least two
members. If it contains such an atom $v\ne p$ but not $p$, take
any other member $q$. The pair $\{p,q\}$ is strictly after $\{p\}$
and strictly before the subset. It would have to lie in one of the
two windows and violate disjointness there. If a subset in the second
contains $p$ and at least two other members, the same contradiction
follows by retaining only $p$ and one other member. Thus at most
one subset of the second can use the earlier singleton atoms, and
it uses at most two. Consequently $K\ge 2t-b+a-2$. Combining this
with (4) gives $K\ge2t-1$ as claimed.

Now let two successful positive $r$-windows start $t<r$ places apart.
Delete the atoms of their $r-t$ common subsets. The first $t$ and
last $t$ subsets in the union survive, with no subset in between.
Indeed the restricted order simply deletes subsets meeting a removed
atom. This gives two consecutive positive windows on at most $k-r+t$
atoms, so $2t-1\le k-r+t$ and
$$
                              t\le k-r+1.                       \tag{5}
$$
When $k<3r/2$, (4) rules out disjoint positive windows. Hence (5)
bounds the distance between the first and last positive starts. Add
the possible empty-set start for the last line of (1). At $k=r$
a positive window has to use every singleton, allowing at most one.
The smaller cases follow by counting the available atoms.

For the lower bounds, take weights $2^k+2^j$ for $0\le j<k$.
The order starts with the empty set, all $k$ singletons and then
the pair of the two lightest atoms. For $k\ge r+1$ that pair is
disjoint from the preceding $r-1$ singletons. This proves (1).

## 2. A diagonal order

Let $d=\lfloor\alpha\rfloor$. Every successful window contains at
least $((d+1)r-k)/(d+1)$ subsets of size at most $d$, by counting the
atoms used. Each subset belongs to at most $r$ windows. Hence
$$
                  g_r(k)\le\frac{(d+1)r}{(d+1)r-k}\sum_{i=0}^d\binom{k}{i}
$$
when the denominator is positive. This gives the upper estimate in (2).

Conversely, take any $d\ge1$ with $M=\lfloor k/d\rfloor\ge r$.
Use $d$ groups of $M$ atoms, numbered $0$ to $M-1$ within each
group. Order first by the vector of group sizes, lexicographically.
In the block taking one atom in each group, with indices
$(x_1,\ldots,x_d)$, order next by
$$
                   x_2-x_1,\ldots,x_d-x_1,\quad x_1 .
$$
These are additive rows on subsets by using sums of indices in a
group. Break remaining ties by individual indicators. This order is
realized by positive integer weights via a sufficiently large radix
as in [longlimit.md](longlimit.md). Extra atoms can be added later
with weights larger than the total so far.

Every tuple with $0\le x_i\le M-r$ starts a successful run. Its
$r$ tuples add $0,1,\ldots,r-1$ to every coordinate, staying on
the same diagonal. Thus
$$
                         g_r(k)\ge(M-r+1)^d.                    \tag{6}
$$
For the choice $d=\lfloor\alpha\rfloor$ in (2), $M-r\gg_\alpha k$.

## 3. The transition at two

Assume $|k-2r|\le r/2$. For the lower bound it suffices to consider
$s\ge4$ since the singleton block already gives $\gg k$ starts.
Use $d=2$ in the diagonal order above. Here $M-r=\lfloor s/2\rfloor$.
Take the rows $x_2-x_1=j$ for $0\le j\le M-r$. Every position
of a row with $j<M-r$ starts a successful run. It may cross into
the next row. In that case, writing $u$ for the length taken from
the end of row $j$, the smallest first coordinate in that suffix
is $M-j-u\ge r+1-u$. The largest first coordinate taken from
the next row is $r-u-1$. The separation is at least two, so even
adding the row indices gives distinct second coordinates across
the two pieces. This yields at least $r\lfloor s/2\rfloor$ starts.

For the upper bound, positive windows with at least one singleton
give at most $65r(1+s)$ starts by [tracking partners](mates.md).
The key observation is that the singleton weights of the first
window, with one possible exception, span less than the lightest
weight. Later windows that are far apart cannot use the same atoms
as their partners.

A positive window without singletons has at least $r-s$ subsets
of size two. Write them as edges $(i,j)$ with $1\le i<j\le k$
in increasing atom order. They must be nested. Indeed if $i<i'$
and $j<j'$, the intermediate edge $(i,j')$ is strictly between
$(i,j)$ and $(i',j')$ in weight and violates disjointness. Hence
in the increasing list of the $2m$ vertices of these $m$ edges,
the first pairs with the last, the second with the penultimate,
and so on. At most $k-2m\le3s$ atoms are absent from this list.
In particular each edge obeys
$$
                            |i+j-(k+1)|\le3s .
$$
There are at most $k(6s+1)$ candidate edges, each in at most $r$
windows, while each window uses at least $r-s\ge r/2$ of them.
This proves (3).

~~~sh
python3 -IB regime.py
~~~


The check sorts all subset sums for 1,676 small strict input lists.
It checks the spacing and nesting restrictions, tests the exact
examples through twelve atoms, and verifies 682 diagonal starts
and 126 further starts across boundaries. The latter need enough
slack. With $M=4$ and $r=3$, crossing from the end of a row of
length exactly $r$ gives $(2,3),(0,2),(1,3)$, repeating the
second coordinate.
