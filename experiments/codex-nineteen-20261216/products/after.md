# Six more searches on the remaining pairs

**Replay result.** The full product check agreed on the identity of every one of the 190,615 starting pairs. Both readers also agree on the complement after each search below. See [the combined count](union.md) for what other arguments add. The remaining gaps are undecided.

## What changed

Each instruction gives the parent word of one tree. Subtract its edges from the host, try other embeddings of the middle graph, then remove the second tree while leaving a [verified destination](../destinations/BANK.md) for orders 15 down to 3. As in the [original proof](README.md), a middle graph combines many possible first trees with many possible second trees. A copy of the ordinary 17-vertex half graph after placing the 19-tree is enough for every choice at order 17.

The [first](sweep505.xz.txt) and [fourth](ordinary2.xz.txt) batches use the ordinary odd host. The [second](changed.xz.txt) and [third](deeper.xz.txt) use a different host on the same labels. Start with distinct labels of sum less than 19, delete the edge from 0 to 17 and add the edge from 2 to 17. Reverse the labels of its complement by $i\mapsto18-i$. This gives the [changed even graph](../escape3/finish.md), now verified for every even request. The choice of host can depend on the pair. Both choices allow arbitrary smaller requests. The [fifth](third.xz.txt) and [sixth](third2.xz.txt) batches use [move III](../escape3/finish3.md), replacing 0–17 by 3–17 in the ordinary odd host. The newly verified complementary graph takes all the even requests.

A useful first instruction for the changed host is `0000000000000000020`. It takes a star centered at 0 and routes one leaf through vertex 2. The remaining graph is the ordinary 17-vertex half graph and two isolates. Searching all embeddings of this remainder tests much more than the one example.

| Host | Starting pairs | Instructions | Products | First injections | Second injections | Still open |
|---|---:|---:|---:|---:|---:|---:|
| Ordinary | 190,615 | 50,433 | 50,265 | 76,060 | 97,805 | 77,640 |
| Changed | 77,640 | 17,960 | 8,551 | 12,526 | 23,610 | 53,032 |
| Changed, deeper | 53,032 | 6,923 | 6,866 | 7,911 | 9,040 | 43,214 |
| Ordinary, deeper | 43,214 | 4,777 | 4,774 | 5,665 | 6,258 | 36,206 |
| Move III | 36,206 | 4,599 | 4,502 | 7,763 | 10,448 | 22,410 |
| Move III, deeper | 22,410 | 998 | 998 | 1,198 | 1,337 | 20,938 |

The third batch uses a deeper simultaneous search. It prioritizes pairs whose row and column still have many gaps, then tries to place the two trees against one of the same 505 destinations. Its search bound was 79,000 nodes per trial, reduced to two thirds for the most populated groups. Both readers give 302,251 complete rows and 42,913 complete columns on this input after the third batch.

The fourth batch returns to the ordinary host with the same search and a budget of 99,000 nodes per trial, again reduced to two thirds for the most populated groups. It gives **303,503 complete rows and 43,405 complete columns**. The readers agree on all 36,206 gaps and thus on 15,461,797,489 covered pairs.

The fifth batch was discovered on the **33,624** still missing after applying the separate proofs to the previous list. The replay applies the instructions to all 36,206 pairs, before taking any credit from those separate proofs. A 35,000-node bound (again reduced to two thirds for the most populated groups) left 20,743 pairs in discovery. Include the strict starter `0000000000000000030`, placing all leaves at 0 apart from 17, which goes on 3. Re-embedding its remainder picks up another 494 of these pairs. The combined count after the fifth batch is 20,249 gaps. The two-reader step on its own has 308,380 complete rows and 44,643 complete columns.

The sixth batch uses a different traversal and 59,000 nodes per trial, with the same reduction in the busiest groups. It was discovered on the 20,249 gaps just described. The readers check all 22,410 pairs before the separate arguments. They give 308,808 complete rows and 44,780 complete columns. Of the 1,472 pairs removed, 1,458 were still missing after the previous combination. For the latest count see [the union](union.md), which also includes subsequent proofs.

In discovery the second search started from a partially completed first search. The replay starts it only after the entire first batch. It also includes the 17-vertex shortcut. The two readers close a further 835 pairs compared with the combined discovery list of 53,867. Discovery scores and the order in which we generated the instructions have no role in the proof.

## How to check

Run these commands here after checking the [parity certificate](../../../certificates/erdos-743-parity/README.md), the [high-degree columns](../../codex-tree-lab-20261216/packing/branches19.md) and the changed even graphs for [move I](../escape3/finish.md) and [move III](../escape3/finish3.md). The ordinary extension up to 77,640 does not depend on the changed even graph. See [the main replay](README.md#replay) for memory and compiler requirements.

~~~sh
python3 -IB test_after.py
python3 -IB after.py --threads 4 --write-start initial.xz --write-final remaining.xz
~~~

[The driver](after.py) runs the lower destination check and the two full readers on the extended list of 816,526 words. It then compares the identities of every uncovered pair and checks their digest. To repeat only the last stages after verifying the initial list and the destinations, use

~~~sh
python3 -IB after.py --threads 4 --from-start initial.xz --products-only
~~~

An input cache is an explicit assumption. The full run needs no cache. The optional output files use XZ compression, with one line per pair in increasing lexicographic order of numeric IDs. They must have fresh filenames.

[One reader](after.cpp) indexes the outstanding pairs from both sides. On each positive injection it checks the edge sets and crosses out just the covered pairs. [The other reader](after_check.cpp) gets the initial questions independently in its own numbering. It reads the actual vertex maps, subtracts edges, checks the tree shapes by centroid rank and updates its own sets of column indices. It does not receive the first reader's decisions on which pairs to credit. The driver demands agreement on injection counts and the exact remaining sets, checking the conversion of every input in both directions. Both programs use the same verified graph list. The [small controls](test_after.py) include a host mismatch, repeated input, a damaged image, truncation and trailing data.

### Digests

Hash the **uncompressed** ASCII lines, each consisting of two unsigned decimal catalogue IDs separated by one space and terminated by LF.

| Pairs | SHA-256 |
|---:|---|
| 190,615 | `833bec81d7b7783256db2ceaefc7c3eb36c4a4b94c762dc993a24f5997de3911` |
| 77,640 | `d686b8f948f2138506d90ee6bfdcb89f1d2e41650a01dd73201db092d6cd8990` |
| 53,032 | `a51517f074e2be37e8dc9f6a78e8f9672fd6c4cac0a0098a17426ef6f49327c0` |
| 43,214 | `7905dab5c761d8ef08d85e0b0b0eed2ffd1a5d0b2970ea31c321116a29afac40` |
| 36,206 | `22e91455d6865ede52959db8404a1c0d9d376708a801ff1fb30dc7435328a335` |
| 22,410 | `5e660484a36ef1213a666ac60124dc23043c9ed1ccbc0290cb83d576827cc995` |
| 20,938 | `5aaf0fe16e5d1303331179da734436ea2eea9ff05408edfc72a3c3d7b4178771` |
