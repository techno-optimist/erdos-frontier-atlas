# The last forty diameter-four pairs

Consider the diameter-four trees formed by joining the centre to several hubs, giving each hub a positive number of leaves, and allowing leaves attached directly to the centre. After the initial diameter-four search, 179 ordered pairs still lacked a continuation. Taking its last forty in reverse order gave this test of the non-clique method. All IDs use the zero-based parity catalogue. In each hub code a positive digit counts leaves on a hub, and each trailing zero stands for one leaf adjacent directly to the centre.

| Order-17 ID | Hub code | Order-19 IDs | Placements |
|---:|---|---|---:|
| 13246 | 4440 | 71548, 71560, 71778, 71822, 76893, 76895, 98342 | 268 |
| 13247 | 4431 | 15860, 31296, 40087, 71545 | 159 |
| 13249 | 4422 | 15097, 15860, 40087, 71778 | 168 |
| 13262 | 4332 | 15097, 15860 | 89 |
| 23735 | 3333 | 5541, 5839, 5840, 5847, 10686, 12451, 12452, 15075, 15078, 15097, 15860, 27350, 27351, 27358, 27363, 28068, 28560, 31236, 32059, 32060, 32084, 40087, 71778 | 995 |

The first pass tested candidates in 115 classes according to which one or two edges are missing among the seven distinguished vertices. It found 5,220 upper placements while keeping at most two per class per pair. For 26 pairs the existing order-13 library already sufficed. Thirteen more closed after targeted additions at order 13.

For the remaining pair, 28068 and 23735, the red code is 444000. The three red hubs each support four leaves, with three more at their centre. The blue hubs each support three. The first 46 upper placements left 128 shapes of order 15 unresolved, more than the first pass allowed for targeted work. A second search changed the candidate order and allowed nine hits per class. Its 79 placements left 44 shapes. A further 139 order-13 blocks sufficed to finish those.

The proof retains 1,679 placements using 919 partial destinations. Among the seven distinguished vertices, 358 destinations lack one edge and 561 lack two. One destination uses 15 non-isolated vertices, 475 use 16 and 443 use 17. Together with the repeated universal hinge proof, the supplement adds 42 records of order 11, 920 of order 13 and 920 of order 15, followed by the root marker.

Run the [replay command](README.md#replay) with `d4tail.xz.txt` as the final argument. The printable file has 133,818 bytes and SHA-256 `235a6031768d98d4e0708f542677f482265a12c938ec1c97a474b00889f082c1`. The pruned continuation stream has 1,754,078 bytes and SHA-256 `aeddac2d6e8b8cd6ca01770043dad9f5b0b2ab84e305a15a53072a4c091cbde3`.

The independent reader accepted all forty pairs, checking 34,077 graph blocks and 6,518,943 child injections. For each pair the smaller odd trees are unrestricted. Even requests continue to use the earlier parity certificate.
