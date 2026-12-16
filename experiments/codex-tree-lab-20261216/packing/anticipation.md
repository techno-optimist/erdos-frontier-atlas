# How far ahead must the player see?

In the [rooted packing problem](rooted.md), ask for one arbitrarily rooted tree on $n$ vertices and a star of each smaller order, rooted at either its center or a leaf. A singleton takes the one remaining root label.

Give these requests in decreasing order. At a move the player sees the current tree and the next $h$ requests, or all remaining requests if there are fewer. The shape promise is known from the start. The player must commit immediately to the current tree, including its root label. Earlier placements cannot change. At order two there is just one rooted isomorphism type, so we treat its root as a center.

**Proposed theorem.** For $n\ge3$ the least lookahead that always suffices is exactly
$$
                     h=\left\lfloor\frac{n-3}{2}\right\rfloor.
$$
Thus one future request suffices at order six and fails at seven. Even this restricted problem needs unbounded lookahead. The lower bound also applies to the game with arbitrary smaller rooted trees.

## The board after every move

Draw the largest tree $T$ in any labeling. The active labels initially induce the complete graph minus $T$ in unused edges. On $m\ge3$ active labels, a star of order $m-1$ needs $m-2$ edges at its center. In the complement of a tree, its center $x$ must therefore be a **leaf of that tree**. Its edges are forced. They go to every other active vertex except the tree-neighbor $p$ of $x$. Delete $x$ from the active tree and repeat. This description applies to every play, including the final single edge by taking its root as center.

A label is **marked** if it has already been used as a root. An inactive label has no edges left. At most one inactive label can be unmarked, since only the singleton could ever use it. After placing the first tree, exactly one active label is marked. After any number of star moves there are just two possible situations in a successful play.

* **A.** One active mark. All inactive labels have been used as roots.
* **B.** Two active marks. One unmarked inactive label is reserved for the singleton.

This count follows because there is one root per tree already placed. A center-rooted request, written $C$, deletes an unmarked leaf as its center and uses that label as its root. A leaf-rooted request, written $L$, has to mark a label $y$ in the remaining tree other than $p$. In situation B it **must** delete a marked leaf as center.

## Why fewer cannot work

Let $d=\lfloor(n-3)/2\rfloor\ge1$. Root $T$ at the middle $r$ of a three-vertex path $u,r,v$. Distribute the remaining $n-3$ vertices as leaves at $u$ and $v$, at least $d$ at each.

Ask for an $L$ at order $n-1$, then $d-1$ consecutive $C$ requests. Two continuations agree through this prefix.

1. Every later request is $C$.
2. The very next request is $L$ and every later request is $C$.

That distinguishing star has order $n-1-d\ge3$. With lookahead below $d$ the player cannot distinguish these continuations when placing the first star. By symmetry of the argument, call its center $x$ a leaf at $u$, and let $y$ be the label chosen for its root. Since $r$ is internal, the player is now in B.

In continuation 1 both marks $r,y$ must survive every deletion until the final two active vertices. Those are adjacent in the tree. So $y$ must be $v$, since $u$ was excluded from the first star. But after at most $d-1$ center deletions neither $r$ nor $v$ can be a leaf. Making $v$ a leaf takes at least $d$ deletions at its end. Making $r$ a leaf takes at least the whole remaining $u$-branch of size at least $d$, since the marked $v$ cannot be removed. Continuation 2 is impossible. For $d=0$ the lower bound is automatic.

## A strategy with that much information

In A, handle $C$ by deleting any unmarked leaf. For $L$, if the mark is itself a leaf, take that leaf as center and use any allowed leaf label of the star as its root. We stay in A. If the mark $r$ is internal, take any leaf $x$ as center and enter B via the rule below.

In B we will reach each $L$ with a marked leaf $x$ available and the other mark $r$ **not a sibling leaf** of $x$. Delete $x$ as center. The rule below applies both here and on first entering B.

Let $U$ be the remaining tree and $p$ the former neighbor of $x$. We must choose $y\ne r,p$ **now** as the root of the current star. The new active marks will be $r,y$. If $r$ has degree one in $U$, its neighbor is not $p$. Indeed $p=r$ is harmless. Otherwise having only neighbor $p$ would mean that $r$ and $x$ were sibling leaves, which was excluded in B and impossible with an internal $r$ in A.

**If another $L$ is visible**, let $t$ count intervening $C$ requests. Choose a connected subtree $R$ of $U$ of order $|U|-t$ containing $r$. This order is at least four, because the next $L$ has order at least three.

* If $r$ has degree at least two in $U$, keep two of its neighbors in $R$. Start with those three vertices and grow until the required size. Take for $y$ any leaf of $R$ different from $p$. At most one of the leaves is forbidden and $r$ is internal.
* If $r$ is a leaf of $U$, take its neighbor for $y$. Grow $R$ from this edge. Now $r$ is the marked leaf and $y$ is internal in $R$.

Use the next $t$ center requests to prune $U$ down to $R$, removing only outside leaves. The next leaf request has the required marked leaf without a sibling conflict.

**If no further $L$ is visible**, choose any neighbor $y$ of $r$ in $U$ different from $p$. The two marks now form an edge. Cut this edge conceptually and prune the smaller side down to its endpoint using center requests. The number needed is at most
$$
             \left\lfloor |U|/2\right\rfloor-1
             \le\left\lfloor (n-3)/2\right\rfloor.
$$
There are enough consecutive center requests before any unseen $L$. After that, remove leaves outside the marked edge as long as center requests continue. This keeps a marked leaf and its internal neighbor available for any next $L$. If the list ends in centers, the marked edge simply survives to the last two active vertices.

At the end in A give the singleton the last unmarked active label. In B use its reserved inactive label. All edges and all root labels have been used exactly once.

## Replay

Run `python3 -IB anticipation.py` here. The [program](anticipation.py) generates the rooted spanning trees and all smaller root choices, checks the resulting edge sets and labels, and compares commitments made on identical visible prefixes. A separate adversarial search computes the exact minimum lookahead for small orders directly from legal placements. Through order nine the constructor passed all 22,958 plays. The game search gave minima $0,0,1,1,2,2,3$ for orders 3 through 9.
