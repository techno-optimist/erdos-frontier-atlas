# Forty-four shapes that need both choices in this calculation

**44,797 spanning shapes with arbitrary smaller trees.** This combines the [changed even host](../escape3/finish.md) and the [row permutations](README.md). In this calculation 44 of the shapes would be missed by simply taking the union of the two lists.

A non-strict shape here means one outside the 38,329 ordinary strict removals. Start with two ways to obtain non-strict shapes.

* Change one edge of the even host and place a spanning tree in the complement, leaving the ordinary odd half of order 17. This is [move I](README.md) with 6,149 non-strict shapes. The [even replay](../escape3/finish.md) shows we may insist on this host regardless of which even trees were requested.
* Start with arbitrary packings of the smaller odd and even requests in their ordinary hosts. At width four the row permutations in [the earlier calculation](README.md) give 379 non-strict shapes. Of these, 104 also occur in move I.

The union gives $6{,}149+379-104=6{,}424$ non-strict shapes. Instead we can change the order of the choices.

## Add an option before taking the intersection

Choose ordinary packings on the two sides. Let $A$ and $B$ be the sets of signatures available by permuting rows on the even and odd side respectively. Let $F(a,b)$ denote the non-strict spanning shapes that can be left when copies of the two signatures are placed edge-disjointly. The labels of these copies are independent. Each placement carries a packing of its own smaller requests.

With $e$ denoting the signature of the changed even host, compute

$$
  \\bigcap_{A,B} \\; \\bigcup_{a\\in A\\cup\\{e\\},\\ b\\in B} F(a,b).
$$

If the successful choice uses $e$, we may discard the initial even packing and use the certified packing of the same requests in the changed graph. Otherwise use the indicated permutation of the original packing. This is why it is valid to adjoin $e$ to **every** set, including those whose permutations cannot produce it. Keeping just the minimal sets is still sufficient by monotonicity. The odd choice remains free in either case.

At width three the changed signature is `1127`. At width four the unaffected last row appends the mask `f`. Here are the non-strict counts. In the fourth column the even options are just ordinary and changed, while the odd options still allow all row permutations.

| Width | Earlier permutations | Also in I | Two even options | All options | Beyond union |
|---:|---:|---:|---:|---:|---:|
| 3 | 104 | 39 | 6,214 | 6,214 | 0 |
| 4 | 379 | 104 | 6,371 | 6,468 | 44 |

Adding back the ordinary shapes gives $38{,}329+6{,}468=44{,}797$. The 44 count the difference in these particular tests. Other methods may cover them as well. The result concerns a subset of possible spanning trees at order 19.

## Replay

First verify the [even certificate](../escape3/finish.md) and the [parity prerequisite](../../../certificates/erdos-743-parity/README.md). Then run [the original search](windows.js) and [the extension](extended.js) in this directory. Append `--list` to the last command to print the non-strict shapes. Both calculations share the signature and placement search.

~~~sh
node windows.js --wide
node extended.js 3
node extended.js 4
~~~
