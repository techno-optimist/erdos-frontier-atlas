# Replay the evidence

Open the companion [Atlas-source.zip](https://github.com/techno-optimist/erdos-frontier-atlas/raw/refs/heads/main/reader/downloads/Atlas-source.zip) and work from its extracted `Atlas-source` directory. It contains ordinary Markdown and source files, including the original names and relative paths used by the checks. This reader is optional. The archive contains no prebuilt executables.

In a repository checkout you can also run `python3 -IB reader/REPLAY.py` at the root. It checks the research files against the companion ZIP, skipping only the two generated archive introductions. For the exact historical versions after later changes, use the extracted ZIP.

## Start small

Use Python 3.9 or newer. First run

~~~sh
python3 -IB REPLAY.py
~~~

This compares the SHA-256 digest of each archived file against the enclosed manifest, then exercises the ten-point witnesses, Fibonacci congruences, the 45-point geometry, cubic estimates, divisor-chain arithmetic and Airy brackets. A digest comparison detects accidental edits. Use `python3 -IB REPLAY.py --hashes` for the manifest alone.

The short run deliberately leaves the full enumeration out. For example, the ten-point program prints `a10:null` in quick mode. A lower-bound witness alone cannot exclude a twenty-sixth circle.

## Run a specific proof

The archive wrapper takes one or more topic names. For example,

~~~sh
python3 -IB REPLAY.py 502
python3 -IB REPLAY.py 276
python3 -IB REPLAY.py 699
python3 -IB REPLAY.py sokal
~~~

Full computations can occupy a core for minutes or longer. Several require a command named `c++` supporting C++17, 128-bit integer arithmetic and GCC or Clang bit-count builtins. Some baseline checks use `cc`. Read the numerical assumptions in the [small-arc proof](../experiments/codex-906-zeros-20261214/sokal/arc.md) before changing any compiler options. The floating-point enclosures require ordinary IEEE binary64 behavior with fast math and contraction disabled.

| Topic | What runs |
|---|---|
| `104` | Full ten-point upper and lower checks followed by the classification at 25 |
| `eleven` | Eleven-point verifier, using the ten-point reductions |
| `502` | Exact equality examples, polynomial identities, two-layer identities, parity and the 277-point witness, three nonspherical families and the twelve spectral ranges |
| `276` | The rank and price searches, projected and full lattice counts, intersections, independent Euclidean check, ceiling, progression and sieve arithmetic |
| `699` | Algebra, determinants, small polynomial examples, finite inequalities for all three sets of listing parameters |
| `angles` | Independent column elimination at the old and revised parameters. Allow several minutes |
| `cubic` | The elementary checks and independent cubic search through the pre-sprint range |
| `sokal` | Full arc, derivative, graph, second-zero, joint power, crossing and consecutive-order checks plus separate Airy, sign and Schur checks |
| `adjacent` | Just the later graph comparisons, including the renewal thresholds |
| `906` | Growth, phase and lattice examples, constants, perturbations and periods |
| `1100` | Adjacency counts, entropy estimates, constructions, long runs and boundary cases |
| `1060` | Chains, successor counts, staircase minimization, Mersenne substitutions and exact multiplicities |
| `minima` | Independent exhaustive reproduction at multiplicities six and seven |
| `1041` | Degree families, interval inequalities and the path-length enclosure |
| `509` | Cubic comparison in two modes, two continua and three-component restrictions |
| `552`, `243`, `153`, `835` | The smaller projects, including a prior Ramsey witness and the full cyclic search |
| `962` | Pre-sprint certificate checks using the stored scan receipt |

The topic checkers also run independently from their own directories. Each chapter gives the exact commands and distinguishes required inputs from optional diagnostics. The [general growth note](../experiments/codex-1060-fibers-20261214/README.md) cites the known Mersenne primes as an external mathematical input. The archive does not reprove their primality.

## Where to look for a failure

The [ten-point classification](../certificates/erdos-104-ten/classification/README.md) uses exact exclusions after discrete enumeration. The [Fibonacci calculation](../experiments/codex-276-covers-20261214/optimal.md) uses short-vector tests on millions of congruence systems. The [two-distance argument](../experiments/codex-502-equality-20261214/README.md) is mathematical, with finite examples and identity checks. The [cubic complexity proof](../experiments/codex-699-surfaces-20261214/listing/mean.md) contains noncomputational steps even where the numerical inequalities are fully rational. The [zero problem](../experiments/codex-906-zeros-20261214/sokal/README.md) depends on analytic estimates beyond the interval code. These distinctions survive a successful replay.

## Reading the archive

The source revision and commits are in the root README and `HISTORY.txt`. The archive is a selected source snapshot. It omits the repository-wide Atlas index, website, dependency environment and original repository test harness. The PDFs are selected expositions of earlier parts of the argument. The reader and extracted text include later extensions and the wider collection.
