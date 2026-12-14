# A327909 has a plateau of exactly 201 terms

**A327909(2003..2203) = 1575356265925.** The last 200 of these terms extend the [earlier atlas result](https://github.com/techno-optimist/erdos-frontier-atlas/tree/165f845a061c73c104a639efa9dce0a531b7d602/certificates/erdos-962/a2003_ford). We also get **A327909(2204) ≥ 1576356268089**. These are finite, computer-checked results. The growth question in [Erdős #962](https://www.erdosproblems.com/962) remains open.

## One start, 201 thresholds

Write $P(m)$ for the greatest prime factor of $m$, with $P(1)=1$. [A327909](https://oeis.org/A327909) asks for the earliest start $a(k)$ of a block of $k$ consecutive integers with $P(m)>k$ throughout. Taking a prefix gives $a(k)\le a(k+1)$.

Let $S=1{,}575{,}356{,}265{,}925$. Three computations give the result.

1. Among the 2,203 integers starting at $S$, the minimum of $P$ is **2,311**. It occurs once, at $S+2107=2^9\cdot23\cdot107\cdot541\cdot2311$. Thus $a(2203)\le S$. Both neighbours have small greatest prime factors, 907 on the left and 911 on the right.
2. Among all integers from 1 through $S-1$ the longest block with $P>2003$ has length **2,002**. Both endpoints of this scan are 2003-smooth, so no block starting earlier can cross into the witness. Thus $a(2003)\ge S$. Monotonicity pins every intermediate term. The preceding term has an earlier witness in the atlas. The equality therefore starts at 2003.
3. Every start between $S$ and $S+2203$ would include the right-hand blocker in a 2,204-term block. From that blocker through one billion more integers, two sieves locate the same final 2204-smooth integer, **1,576,356,268,088**. The longest complete intervening run has length **1,488** and starts at 1,576,251,379,701. The 40 numbers after the final blocker are an unfinished run. The lower bound uses only the blocker.

Consequently, in the convention $k(N)=\max\{k:a(k)\le N+1\}$, the function jumps from 2,002 to 2,203 at $N=S-1$ and stays at 2,203 at least through $N=1{,}576{,}356{,}268{,}087$.

## Replay

Use Python 3.9+ and a C11 compiler named `cc`. Run from this directory. Every mode uses a temporary directory for compilation and reads the checked-in receipt.

```sh
python3 -I verify.py
python3 -I verify.py --bridge --jobs 3
python3 -I verify.py --full --jobs 5
```

* Default checks the factorization, repeated gcd tests, negative controls, piece coverage and the maximum recorded earlier gap. It reads the large scan totals without recomputing them.
* The bridge mode rescans from the smooth integer before the atlas's $a(2000)$, so its minimality conclusion uses that earlier term. It also recomputes the billion-integer forward check with both programs.
* Full mode recomputes all 80 intervals from 1, checks their exact records and recomputes the forward check. This is the standalone minimality replay. Allow several minutes on a multicore machine.

`factor_run.py` removes prime factors in a segmented sieve through the square root of the final integer. Independently, `verify.py` removes all factors shared with a factorial by repeated gcd. Shifted witnesses and an overlong run must fail. The prime-power product sieve [chunk.c](../erdos-962/chunk.c) is the atlas's original implementation, used unchanged for the forward check.

## Why a single byte per integer suffices

For $1\le m<2^{44}$ and threshold $1024\le k\le4096$, let $b=\lfloor\log_2 m\rfloor$. Give each prime $p\le k$ weight $w(p)=\lfloor\log_2(p^5)\rfloor$, computed by integer bit length. Add it once for every power $p^e$ dividing $m$, $e\ge1$. The score is always below 220.

* If $m$ is smooth, at most $b$ factors contribute, with multiplicities. Rounding loses at most $b$, so the score is at least $4b$.
* Otherwise the missing cofactor exceeds $2^{10}$. The score is less than $5(b+1-10)=5b-45<4b$.

Thus comparing to $4b$ is exact. Blocks end before a change in $b$. Each record in `RESULT.json` lists the inclusive low and high limits, number of smooth integers, first and last such integer, left endpoint of the earliest widest spacing, and that spacing. The summaries omit the first two fields. The intervening run length is the spacing minus one. The merge checks consecutive coverage and includes spacings across cuts, even across empty pieces.

**Correction during computation, 2026-12-14.** The first version of the byte comparison skipped the cutoff 128, affecting exactly $2^{32}\le m<2^{33}$. This created an impossible gap in piece 1. The fix handles 128 directly. Piece 1 was recomputed in full. Pieces 2–80 begin above that range and use the unchanged comparison. Controls compare against gcd near powers of two and exercise missing, overlapping and empty pieces. The original ordered probe and the separate bridge check agree with the corrected minimum. No formal proof or priority claim is made.
