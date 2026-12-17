# What if the opening menu has only two trees?

**No menu containing the 15-star and one other tree can rule out all
hosts.** For each choice of the second tree, a single 56-edge simple
graph can answer either opening and still win against every later
request in the descending online game. The graph may depend on the
menu. The placement may depend on which opening is actually requested.

The [three-opening obstruction](TAIL15.md) therefore has minimum
size among menus containing the star. Any one opening by itself can
of course be added disjointly to an order-13 winner.

## Thirty witnesses

Run `node pairs15.js` after the [order-13 replay](TAIL13.md).
The [script](pairs15.js) lists just 30 graphs. In each, the seven
centers form a clique. Every integer represents one additional vertex
with the indicated neighborhood among those centers, in bit order
1 through 64. These additional vertices are independent. The center
rows have 8,7,6,5,4,3,2 neighbors outside the clique, giving 56
edges in total.

The checker uses [openings](subdivided15.js) to place the 44 winning
order-13 graphs in each witness. For every embedding the remaining
14 edges give a legal opening exactly when they have connected support
on 15 vertices. Record the unrooted tree in that case. Meeting all
7,741 types across the witnesses, with the star among the responses
of **every** witness, proves the claim. This positive argument only
needs the order-13 list to be sound.

The short list came from a greedy search. Sample clique extensions
of the order-13 list that have a common low, favoring few private
leaves on the new center. Include the S and D example from
[the three-opening proof](TAIL15.md). Repeatedly choose the host
covering the most unseen trees. There is no claim of a smallest list.

## Counting pairs

For each opening, take the union of the response sets of all witnesses
that admit it. This counts the possible second choices on a shared
host. Remove the diagonal and divide by two for unordered pairs of
distinct trees. A complete row means every second choice has some
common witness with that row.

| Host collection | Complete rows | Pairs witnessed | Pairs outside this collection |
| --- | ---: | ---: | ---: |
| 30 displayed hosts | 4 | 28,047,731 | 1,909,939 |
| All 12,181 candidates | 147 | 29,943,313 | 14,357 |

The optional longer run `node pairs15.js --all` expands the
[12,181 clique extensions with a common low](SUBDIVIDED15.md).
Those criteria follow when the opening menu includes **both**
the star and the subdivided star. They need not hold for an
arbitrary pair. A pair outside this collection need not be an
obstruction. For example, the subdivided star and the two-hub
tree D are impossible here by the three-opening proof, yet have
a shared host [outside the collection](TAIL15.md).

## The path and D

Here is another pair outside this collection, with a common
20-vertex host. Number vertices from 0. Start with an order-13
winner on six centers 0 through 5. Its masks on vertices 6 through
15 are 1,1,3,4,11,14,16,31,39,63. To this graph add D, using
5 and 15 as hubs. Give 5 the neighbors 7,8,9,10,13,17,18
and 15 the neighbors 6,11,12,13,14,16,19. Vertex 13 is the
middle of D. These 14 edges are new.

Instead we can open by following this path.

```text
19 15 12 4 13 3 10 1 14 0 7 5 9 2 11
```

Its complement has centers 5,15,0,1,2,3 and masks
1,1,2,5,6,13,19,31,42,63 on 17,18,16,10,6,8,14,13,11,4.
The checker confirms both keys and equality of the two 56-edge
sets. The example was found by aligning two order-13 winners.
Outside the two hubs, every edge of the winner left by the path
must already be present in the winner left by D. At the hubs the
degree difference must be 5, 6 or 7. This permits a short search
for compatible identifications before trying the remaining edges
of D.
