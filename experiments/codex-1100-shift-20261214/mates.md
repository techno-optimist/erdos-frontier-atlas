# Tracking partners of old singleton atoms

**Lemma.** Let $s=\max(0,k-2r)$. In a strict order of subset sums
of $k$ positive weights, there are at most $65r(s+1)$ positive
length-$r$ windows with pairwise disjoint subsets and at least
one singleton. Here positive means the window excludes the empty set.

This removes a logarithmic loss from counting different sizes of the
singleton block separately. Together with the nested pairs and the
crossing construction in [the growing-length estimates](regime.md),
it gives $g_r(k)\asymp k(1+s)$ as $k/r\to2$.

## 1. Two counts

It suffices to prove that a collection of these windows disjoint
as intervals of positions has size at most $65(s+1)$. Indeed group
starts by residue modulo $r$.

A window with $a$ singleton subsets leaves at most $a+s$ unused
atoms. In fact if $u$ atoms are unused, then
$$
       u+\sum_{|S|\ge3}(|S|-2)=k-2r+a\le a+s,
$$
summing over its large subsets. The number of atoms **not in a
pair** is therefore at most $a+3(a+s)=4a+3s$.

All singleton atoms of later windows are unused by this window.
If any had been used earlier, its singleton would already have
occurred. Thus all later singleton counts together sum to at most
$a+s$.

Let $w>0$ be the lightest weight. At most $s+2$ of the disjoint
windows fit in an interval of values of length less than $w$.
Indeed none of their singleton atoms can occur again there,
since a nonsingleton using it weighs at least $w$ more. For two
or more such windows let $a_1,a_m$ be the first and last singleton
counts, and $b$ the sum of the intervening counts. Applying the
unused-atom bound to both ends gives
$$
                 b+a_m\le a_1+s,\qquad a_1+b\le a_m+s .
$$
It follows that $b\le s$, as claimed.

## 2. Three later windows cannot all reuse the same block

Let $X$ be the first window and $a$ its singleton count. If
$a<64(s+1)$ the second count already gives the result. Assume
$a\ge64(s+1)$. In $X$ mark every singleton atom except the globally
lightest atom if present. There are at least $a-1$ marks. Their
weights span less than $w$. Otherwise adding the lightest atom
to the least marked singleton would produce a pair within $X$
meeting a singleton, since the order is strict.

Among later windows at most 32 have more than $a/32$ singletons
since the sum is at most $a+s\le65a/64$. If there were at least
$2s+9$ others, choose numbers $1,s+5,2s+9$ in this latter list,
in order. Call them $Y,Z,V$. The value gap between each chosen
window and the next is at least $w$, since $s+3$ intervening
windows cannot fit into a shorter interval.

In each chosen window at most $4a/32+3s\le11a/64$ atoms are
outside pairs. In $Y$ record all partners of marked atoms which
occur in pairs. Do the same in $Z$. Each record is a set of at
least $52a/64$ distinct atoms. The two sets are disjoint, since
the sums of two pairs with the same partner and marked other ends
differ by less than $w$.

At least $(104-11)a/64$ of these recorded atoms occur in pairs
in $V$. Each of their new partners is heavier than **every** marked
atom. Indeed the weight increases by at least $w$ compared with
the old marked partner. All the new partners are distinct. They lie
strictly after the heaviest singleton in $X$, and therefore are
unused by $X$. Otherwise their own singleton would lie in $X$
before an entry containing them, violating disjointness. This contradicts the limit of $a+s\le65a/64$ such
atoms. Consequently there are at most $1+32+2s+8$ windows in this
case, completing the proof.

## Finite checks

Run `python3 -IB mates.py`. In a fixed sample on four to ten atoms
the program sees 4,828 starts with a singleton, checks 45,681
pairs of nonempty partner records at the required spacing and
31,721 partner replacements. Dropping the spacing permits 2,690
conflicts. The first two positive entries for weights $1,4,8$
also show why the lightest atom is excluded from the marking.
