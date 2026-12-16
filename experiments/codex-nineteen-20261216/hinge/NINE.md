# A universal destination scoring nine

The [505 destinations](../destinations/BANK.md) all satisfy $2a+b\ge11$, where $a$ and $b$ count low and high degrees among the twelve vertices outside their seven-clique. Here is a split graph with **$2a+b=9$** that still accepts every sequence of odd trees of orders 15, 13, 11, 9, 7, 5 and 3.

## Four transfers

Start with the 15-vertex half graph on labels 0 through 14. Add a fresh isolated label 15 and change four edges.

| Keep this endpoint | Remove its edge to | Add its edge to |
|---:|---:|---:|
| 4 | 8 | 11 |
| 5 | 8 | 15 |
| 3 | 9 | 12 |
| 2 | 12 | 15 |

The first seven labels still form a clique with degrees 14 down to 8. The nine other vertices are independent. For each of them, encode its neighbours in the clique as a bit mask. The masks are now 127, 79, 55, 31, 31, 11, 3, 1 and 36. Sort by decreasing degree and then decreasing mask to match the certificate.

Padding to order 19 with three isolates gives these degree counts outside the clique.

| Degree | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Count | 3 | 1 | 2 | 1 | 0 | 4 | 0 | 1 |

Hence $a=3+1=4$ and $b=0+1=1$.

## Discovery

Start with a library of order-13 graphs and add a new centre of degree 14, joining the six existing clique vertices and eight vertices on the independent side. This guarantees a move for the order-15 star whenever the child is universal. The search favoured frequently used masks while looking for low scores.

This host was among the candidates of score nine with sixteen live vertices. The search tried each of the 7,741 shapes of order 15, allowing continuations on a library of 6,049 order-13 graphs. There were 313 unresolved shapes. For 174 the library gave no move, and for the remaining 139 the recorded moves still omitted some order-13 requests.

For each unresolved shape, the search tried different residual graphs and, where needed, placed the order-15 and order-13 trees together, leaving a known universal order-11 graph. The search added 1,591 order-13 records. After including earlier dependencies outside the published 505-host bank, the supplement contains 35 records of order 11, 1,595 of order 13 and one of order 15, followed by the root marker.

## Replay

Run the [replay command](README.md#replay) with `nine.xz.txt` as its final argument. No order-19 placements are required. The independent reader accepted the universal graph after checking 27,162 blocks and 3,518,162 child injections.

The printable file has 105,981 bytes and SHA-256 `8603304e4119453e15a7b6708e6e268ebb29b47158c22681e68abbd7455fef92`. The pruned continuation stream has 718,311 bytes and SHA-256 `ef25cd3ac7b926304b53e2d1af563ce37fe3cd783bb472ccd661201a4ae0a8d2`.

## What the score misses

The score breaks the threshold from the 505-host bank. The full profile still fails the [clique degree test](../fusion/cut/cut.py) on all eight radial pairs originally excluded by the bound. From this directory, check that claim as follows.

```sh
python3 -IB - <<'PY'
import runpy
c = runpy.run_path('../fusion/cut/cut.py')
p = (3, 1, 2, 1, 0, 4, 0, 1)
for r, b in sorted(c['BOUNDS']):
    R = c['records'](c['radial'](r, 19))
    B = c['records'](c['radial'](b, 17))
    profiles = {q for _, q in c['scan'](R, B, True)}
    if p in profiles:
        raise ValueError((r, b))
    print(r, b, len(profiles), "other profiles survive")
PY
```

This establishes an attainable value. A matching lower bound remains open here.
