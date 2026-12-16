# Many places to land after two trees

After removing a 19-vertex tree and a 17-vertex tree from the 90 edges of the half graph, 56 edges remain. A useful destination is any graph on those edges that supports **every** choice of trees of orders 15, 13, 11, 9, 7, 5 and 3. A destination may use more than 15 vertices. The labels of the unused isolated vertices do not affect packing.

The first destination is the half graph of order 15. On these labels the adjacency masks are

```text
32766 16381 8187 4087 2031 991 447 127 127 63 31 15 7 3 1
```

One other destination replaces masks 991 and 127 at positions 5 and 8, counting from zero, by 1759 and 95. It also replaces the mask 31 at position 10 by 63. This moves one edge from the pair (5, 8) to (5, 10). It changes two vertex degrees while preserving the high-degree clique. The two 56-edge graphs cover the same requested sequences, and different placements can reach them.

## From 250 to 505

The [505 destinations](bank505.txt) keep the earlier 250 in order and add 255 more. Across the entire bank, 87 graphs have 15 incident vertices, 410 have 16 and eight have 17. The 250 graphs use 59 distinct nonzero masks below the clique. The 505 use 62. Only masks 5, 45 and 67 were new. Keeping this number small lets the [joint search](../products/direct.cpp) track all mask choices, including zero, in one machine word.

The first 54 additions already had complete coverage in the lower search. For graphs with gaps, we tried to place particular 15- and 13-trees together, leaving a certified host for the 11-tree and below. Taking just the first tree away supplies a new candidate graph for order 13. Testing these candidates on other requests and increasing the search limits provided another 210 successes. We left nine out to keep the number of masks small.

The [second increment](extra505.xz.txt) keeps only the new destinations, their required children and the children of those records. It adds 9,967 blocks at order 11, 68,254 at order 13 and 255 at order 15. Its 12,685,447 uncompressed bytes have SHA-256 `094b6881c3391ab5b00b9e935b22858f3fb3d1416b41030c26dd6b2161ce999c`. The full merged text has 22,725,994 bytes and SHA-256 `7b1c5ca35e202a901d1cc2b68709361e35781763eef60a1717283e85cec14b67`. The replay checked **135,581 blocks and 40,573,671 injections**. Every destination accepts every suffix. The number of top pairs that can reach this bank is a separate question.

~~~sh
set -o pipefail
python3 -IB merge_extensions.py data120.txt extra250.xz.txt extra505.xz.txt |
  python3 -IB verify_frontier.py ../../../certificates/erdos-743-parity - bank505.txt
~~~

## From 120 to 250

The [larger list](bank250.txt) includes the [first 120](bank120.txt) in their original order. There are 47 graphs on 15 vertices, 196 on 16 and seven on 17. Each of the 250 graphs works with all smaller odd requests. The proof allows the placement of a tree to depend on later requests.

The [additional records](extra250.xz.txt) use ordinary Base64 around an XZ stream. [The merger](merge_extensions.py) decodes them and appends each level to its older records, keeping a single final marker. It sends the result down a pipe. The expanded additional records occupy 6,521,238 bytes with SHA-256 `80d0086cd4a605a252f924113f1dfe77382efeb1145342fd405d12eb34117b71`. The SHA-256 of the full merged text is `2cc9f88db3f9345c5a0f810b2a0fab0463812370f3527310c3ebf251a1f37309`. The optional [packing utility](archive.py) round-trips this format.

Run the following in this directory with Bash or Zsh, Python 3.9 or later with LZMA support and a C++17 compiler.

~~~sh
set -o pipefail
python3 -IB merge_extensions.py data120.txt extra250.xz.txt |
  python3 -IB verify_frontier.py ../../../certificates/erdos-743-parity - bank250.txt
~~~

The [generator](frontier_stream.cpp) and [separate reader](verify_frontier.py) checked **57,105 blocks and 18,918,629 injections**, in about nine minutes on the test machine. The reader checks all 250 entries against the stream, including their distinctness and the continuation condition. It can also test partial destinations by checking the claimed subset of possible 15-trees. No partial top-level destination is needed for this count. The earlier 120-graph replay below is still available on its own.

## Why the list is enough

Every line of the bank is a labelled graph. A bit in its adjacency mask is one edge to the vertex at that bit number. Each graph begins with a clique of seven vertices of degrees 14 down to 8. The remaining labels form an independent set. Thus the multiset of their masks determines the graph up to isomorphism. This format lets a placement search share the work of assigning the first seven vertices, then branch on the remaining masks.

The certificate extends the graph lists of the order-17 grouped proof. In a line of the extension the order comes first, then `U` or `P`, the adjacency masks, a separator `:`, and a list of zero-based graph numbers two orders below. Numbering in each order starts with the original hosts, continues with the earlier order-17 extras, then uses the extension in file order. A `U` row requests full coverage. A `P` row permits a partial language. The original order-15 graph is destination 0. Following order-15 rows give destinations 1, 2 and so on, except for a final copy of the original half graph required by the stream convention.

The producer finds injections of listed children into their parent. The leftover edges must be a tree of the current order. For each requested shape it may send several injections to partial children. It keeps enough to cover every choice of the next shape with all further requests. For example, two placements of the same order-15 tree can together cover every order-13 tree even if each placement fails on some requests. This is valid because the full request is given in advance.

The Python replay checks the actual injections using the independent centroid catalogue and continuation test in the original parity checker. It also compares every order-15 block against the corresponding bank row, tests the clique and independent set, rejects duplicates, and requires the entire language separately from each destination. No success label in the extension can certify a row by itself. This only certifies the bank. A separate proof must reach these destinations for every required top pair.

## Search notes

We screened candidate hosts by adding a fresh star centre to smaller ones. The neighbours of the centre can vary while the new number of edges is fixed. Restricting to the displayed clique speeds the search and may discard other useful graphs. A trie of child masks shared tests of many potential embeddings. At order 13 we tried 3,130 order-11 hosts and retained partial results. For difficult requests we tried further placements to several partial order-11 graphs whose combined continuations reach all order-9 shapes. This produced a working pool of 6,049 graphs at order 13, including 2,245 expected to cover all requests.

For a candidate at order 15, each missing first shape or pair of shapes became a targeted search. We tried to pack that pair simultaneously so that the remainder agreed with a known order-11 graph. Removing just the first tree leaves a new order-13 graph. We tested it on other order-13 shapes too. Such a graph may fail even on a star, yet help with a particular request. Greedy set cover reduced the surviving child lists. Search cutoffs, restricted families and failed placement attempts carry no negative conclusion. The replay regenerates the positive witnesses without these search heuristics.

## Replay the first 120 destinations

From this directory with Python 3.9 or later and a C++17 compiler, run

~~~sh
python3 -IB verify_bank.py ../../../certificates/erdos-743-parity data120.txt bank120.txt
~~~

The [producer](bank_stream.cpp) turns [child lists](data120.txt) into a stream of placements. The [reader](verify_bank.py) checks them against the [120 graphs in order](bank120.txt). The full stream contains 35,054 graph blocks and 8,466,038 injections, including lower levels. It goes through a pipe. No large proof file needs to be saved.

The producer shares code with the [base parity proof](../../../certificates/erdos-743-parity/README.md). The Python reader uses that proof's separate implementation of the tree catalogue and continuation test. This replay checks the lower graphs used here. Using a shortcut for an entire order-17 host or invoking the complementary order-18 result requires the previous proofs as well.
