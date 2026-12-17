# A universal split graph below the 505-bank threshold

The [degree test](../fusion/cut/README.md) proves that the original 505 destinations all have $2a+b\ge11$. Here is a split graph with **$2a+b=10$** that accepts every sequence of odd trees of orders 15, 13, 11, 9, 7, 5 and 3. Thus a universal split graph can score below eleven.

## A construction from the half graph

Start with the 15-vertex half graph on labels 0 through 14. The first seven labels form a clique. For each remaining label, record its neighbours in the clique by their bit mask. These masks are 127, 127, 63, 31, 15, 7, 3 and 1.

Add an isolated label 15. Make two transfers.

* Move the edge from 4 to 9 onto 4 and 15.
* Move the edge from 0 to 12 onto 0 and 15.

This preserves the 56 edges and each of the seven clique degrees. The nine remaining masks are now 127, 127, 47, 31, 15, 6, 3, 1 and 17. Sort by decreasing degree and then decreasing mask to match the certificate.

Counting the three additional isolates that would pad the graph to order 19, the twelve degrees on the independent side have multiplicities

| Degree | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Count | 3 | 1 | 3 | 0 | 1 | 2 | 0 | 2 |

Hence $a=3+1=4$ and $b=0+2=2$.

## Discovery and replay

Of 1,800 split candidates retained from an earlier survey, 212 scored ten. For each, the search tried placing all 7,741 order-15 shapes and mapping the remainder to a library of 6,049 order-13 graphs. The strongest candidate had 102 unresolved shapes. Of these, 64 had no recorded move and the remaining 38 had some moves whose continuations did not yet cover all order-13 requests.

For each unresolved shape the search tried new residual graphs by placing the order-15 tree. Where necessary it placed the order-15 and an outstanding order-13 tree together, leaving a previously verified order-11 graph. This added 442 order-13 records. A move is useful even when only a subset of continuations works, provided that all the moves for a fixed order-15 shape cover every continuation between them.

Run the [replay command](README.md#replay) with `ten0.xz.txt` as its last argument. There are no order-19 placements in this test. The independent reader accepted the universal order-15 graph, checking 24,251 blocks and 2,735,631 child injections. The 32,547-byte printable file has SHA-256 `1926b3fd9a4947bc527e164fdf9cec2bc579bf802c4060d4f2aba47f1be5d21f`. The pruned continuation stream has 225,961 bytes with SHA-256 `7fd7015ec9ab62f6751204664bb1bfee427c00bc46798995ca81051c57058e32`.

## Limits

The score alone gives no guarantee that the two largest odd trees can leave this graph. In fact, its full profile fails the [clique degree test](../fusion/cut/cut.py) on all eight radial pairs originally excluded by the numerical bound. To check this, run the following from this directory.

```sh
python3 -IB - <<'PY'
import runpy
c = runpy.run_path('../fusion/cut/cut.py')
p = (3, 1, 3, 0, 1, 2, 0, 2)
for r, b in sorted(c['BOUNDS']):
    R = c['records'](c['radial'](r, 19))
    B = c['records'](c['radial'](b, 17))
    profiles = {q for _, q in c['scan'](R, B, True)}
    if p in profiles:
        raise ValueError((r, b))
    print(r, b, len(profiles), "other profiles survive")
PY
```

A further [four-transfer example](NINE.md) lowers the score to nine.
