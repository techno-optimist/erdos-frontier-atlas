# Alternative checks for the ten-point upper bound

From the repository root, run

```sh
python3 -IB certificates/erdos-104-ten/review/audit.py
```

This optional replay uses Python 3.9+ with assertions enabled and a C++17 compiler supporting 128-bit integers and the bit-count intrinsics in the primary code. It compiles in a temporary directory and requires no packages or network access. The `--source` argument accepts a local copy of the certificate directory when running from a different location.

The checks share the census generator in pair-subset mode and the linear reductions in `exact.py` with the main proof. They also read the same signed permutations and proof data. For the 1,266 incidence systems, the checker substitutes a different algorithm for the angular sweep. It fixes a first label, enumerates signs, and constructs permutations by requiring each row prefix to fit one of the four allowed six-letter words. A repeated label appends two equal signs at once. At each step, the permitted words are read directly from their bits. Only the last system with a full order uses `order.cpp`, to compare sorted lists and establish the order numbering for the remaining checks.

The final system receives four further checks.

1. Reconstructs the equations from the 35 point pairs used twice plus one translation constraint. Their coefficient matrix has rank 26. The supplied coordinate forms span the full ten-dimensional nullspace.
2. Enumerates the 51 sextuples by testing each six-element subset of 20 labels with every relative sign assignment. It reconstructs 1,004 ordered signed pairs whose difference cannot vanish and verifies that the four signed maps preserve them and the linear relations.
3. Independently expands the logarithmic certificates. To sum the coefficients on a block, add the sums for its two maximal proper subblocks, subtract the sum for their intersection, then add the coefficient on the pair of endpoints. This checks the signs and strictness of all required block sums for 24,980 orders and the affine certificate for the remaining class.
4. Reconstructs all 481 sector leaves using rational rows. After imposing the first vertical coordinate, each supplied support has a **one-dimensional** space of dependencies. Rational Gauss–Jordan elimination recovers a strictly positive combination, which the replay checks against the original projected columns. At least one inequality in each support must be strict.

The separate `verify.py --audit` additionally checks the raw census decisions with an alternate matrix filter. The main replay includes the lower constructions, which are outside this optional review.
