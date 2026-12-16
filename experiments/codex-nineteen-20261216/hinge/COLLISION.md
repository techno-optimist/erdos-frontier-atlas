# A profile collision and a stranded leaf

The [second degree inequality](SPREAD.md) separates 507 verified destinations from 164 candidate profiles, with scores at least 24 on one side and at most 23 on the other. Can a universal destination score 23 and have one of those very same profiles?

**Yes.** Adding this graph brings the collection to 508. The common profile survives even the test that imposes all seven clique degrees. A label next to the centre of the half graph explains why the two trees still cannot leave this graph.

## A graph with the right degrees

Start with the order-15 half graph, add isolated vertices 15 and 16 and move four edges.

| Keep this endpoint | Remove its edge to | Add its edge to |
|---:|---:|---:|
| 5 | 8 | 15 |
| 3 | 9 | 12 |
| 0 | 11 | 16 |
| 2 | 12 | 15 |

The first seven labels still form a clique with degrees 14 down to 8. List the masks of the independent vertices in decreasing order of degree, breaking ties by decreasing mask. This gives 127, 95, 55, 31, 14, 11, 36, 3, 1, 1. Two extra isolates bring the graph to 19 vertices. Its profile is

$$
(p_0,\ldots,p_7)=(2,2,2,2,0,2,1,1).
$$

It scores 10 in the first test and 23 in the second.

### Why the graph accepts all lower requests

The search extended known order-13 graphs by adding a new centre joined to the old six-clique and to eight independent vertices. It retained candidates whose profiles survived a degree test on at least one of the eight pairs.

For this graph, the initial library of 6,049 order-13 graphs left 203 order-15 requests unsettled. For 100 there was no known move. For 103 some moves existed but the order-13 continuations were incomplete. A first search for joint placements stalled. Increasing the search budget and varying the order of choices completed the proof with 730 additional order-13 records.

Run the [replay command](README.md#replay) with `break0.xz.txt` as the final argument. The independent reader accepted the destination for every sequence of odd trees of orders 15, 13, 11, 9, 7, 5 and 3. It checked 25,944 blocks and 3,335,772 child injections.

The printable certificate has 55,242 bytes and SHA-256 `68d319c3bd48cbaeada67cf819fc7f6980232e860a6fec32caf4c56c3b1beda2`. The pruned continuation stream has 501,758 bytes and SHA-256 `318b1da9c71c465eb3380c5cecb8ba5e9cd48effa1e289b316f1deb107a1ba5d`.

## The only surviving record

Now return to the order-19 half graph. All labels below refer to the host, irrespective of the construction labels above. Suppose a red tree of order 19 and a blue tree of order 17 leave a split residual with the displayed profile and clique degrees 14 down to 8.

Run `python3 -IB collision.py` to repeat the [anchor enumeration](../fusion/cut/README.md#why-this-small-enumeration-suffices). Among the eight pairs excluded by the original numerical bound, only **red 222222 and blue 4332** have a surviving record for this profile. Their catalogue IDs are 42087 and 13262. The red centre has six hubs, each with two leaves. The blue centre has four hubs with four, three, three and two leaves respectively.

There is exactly one surviving set of anchors up to the symmetry of labels 9 and 10. Write $C$ for the seven-clique left after both trees and $D$ for its independent complement. Then

$$
D=\{5,7,8,9\}\cup\{11,12,\ldots,18\},\qquad
C=\{0,1,2,3,4,6,10\}.
$$

Even the detailed record is unique. In anchor order 5, 7, 8, 9 the red degrees are 6, 3, 1, 3. The red edges among the anchors are $5\! -\! 7$, $5\! -\! 9$, $7\! -\! 8$. Exactly one further red edge joins 7 to a label in 11 through 18.

## Where the leaf would have to go

Label 10 has degree nine in the host and must retain at least eight edges in the residual graph because it belongs to the seven-clique. Red spans every label, so 10 must be a red leaf and blue must omit it. No two clique labels can be joined in red, since their edge must survive. Label 10 is too large to meet any of 11 through 18, and the host has no edge from 10 to 9.

Its red neighbour must therefore be 5, 7 or 8. But 5 is the red centre, which has no direct leaves, and 8 is itself a red leaf. The only possible hub is 7. Its three red edges are already accounted for by 5, 8 and the recorded edge into 11 through 18. There is no edge left for 10.

Thus none of the eight pairs reaches any of the 508 destinations. The collision is with a candidate profile from the relaxation. For this last graph, the obstruction requires remembering where a leaf can attach. These are limitations of a collection of intermediate destinations. The eight pairs have packings by other routes.
