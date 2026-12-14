"""Independent exact controls for the P699 counting note. No third-party packages."""
from math import comb, gcd
from pathlib import Path
import runpy

cover = runpy.run_path(str(Path(__file__).with_name("cover.py")))
recover = cover["reconstruct"]


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def odd_blocks(m):
    while m % 2 == 0:
        m //= 2
    p = 3
    while p <= m:
        P = 1
        while m % p == 0:
            P *= p
            m //= p
        if P > 1:
            yield p, P
        p += 2


def labels():
    count = checked = 0
    for n in range(8, 401):
        blocks = [(t, p, P) for t in (0, 1, 2) for p, P in odd_blocks(n - t)]
        for j in range(4, n // 2 + 1):
            coeff = comb(n, j)
            count += 1
            for t, p, P in blocks:
                require((comb(n, 3) % p == 0) == (P != 3), "activation")
                if coeff % p:
                    require(j % P + (n - j) % P == t, "Kummer residue")
                    checked += 1
    print("Direct binomial checks:", count, "pairs,", checked, "no-carry cases")


def quotient_controls():
    # Positive examples for the n-1 and n-2 labels from Plasma AI's cubic follow-up.
    # Both fail the label from n. Dropping that label would give a false positive.
    for n, j in ((76672, 26775), (175492, 60606)):
        M = n // 2 - 1
        B = gcd(M, j - 1)
        A = M // B
        u = n // (n & -n)
        v = u // gcd(u, 3)
        r, rem1 = divmod(3 * j * (n - j), A * (n - 1))
        s, rem2 = divmod(3 * (j - 1) * (n - j - 1), B * B * (n - 1))
        require(not rem1 and not rem2 and A * r == B * B * s + 3, "two quotient identity")
        require(r % (v * v) and j % v, "omitted row label must fail")
    print("Two quotient controls accepted, both rejected by the row label")


def synthetic():
    # Force (3) by solving a congruence rather than by approximating a cube root.
    # H may be any positive integer here. These tuples test the lemma, not bad rows.
    count = 0
    for v in (65, 81, 127, 129, 255, 257, 511, 1025, 65537, 2**53 + 1):
        V = 1 << (v.bit_length() - 1)
        for a in (1, 2, 3, 11):
            for delta in (1, 5, 7, 11):
                B = a * v * v + delta
                mod = a * v**3
                if gcd(B, mod) > 1:
                    continue
                s = (-a * v * v - 3 * B) * pow(B**3, -1, mod) % mod + mod
                H, rem = divmod(s * B**3 + 3 * B + a * v * v, mod)
                require(rem == 0 and (H * v - 1) % B == 0, "independent tuple")
                require(recover(H, V, a, s) == (B, v), "reconstruction")
                require(recover(H + 1, V, a, s) != (B, v), "planted wrong H")
                count += 1
    require(count > 50, "nonempty positive control")
    print("Reconstructed", count, "synthetic tuples and rejected every altered H")


def box_controls():
    # Compare full shells against direct scans. Solutions are rare, so the
    # synthetic checks above independently exercise successful reconstruction.
    # For each tuple, compare recovery to direct enumeration over denominators,
    # finding B via monotonicity of s*B**3 + 3*B. No continued fractions here.
    count = 0
    for V in (64, 128):
        for H in (V**3, 3 * V**3, 7 * V**3):
            expected = set()
            a = 1
            while a*a*V**3 < 27*H:
                for s in range(1, (27 * H - 1) // (V**3 * a**2) + 1):
                    count += 1
                    for v in range(V, 2 * V):
                        rhs = a * v*v * (H * v - 1)
                        lo, hi = 1, H * v
                        while lo < hi:
                            b = (lo + hi) // 2
                            if s*b**3 + 3*b < rhs:
                                lo = b + 1
                            else:
                                hi = b
                        if s*lo**3 + 3*lo == rhs and a*v*v < 3*lo and (H*v-1) % lo == 0:
                            expected.add((v, lo, a, s))
                a += 1
            require(set(cover["shell"](H,V)) == expected, "shell equality")
    print("Direct denominator scan agrees on", count, "parameter boxes")


if __name__ == "__main__":
    labels()
    quotient_controls()
    synthetic()
    box_controls()
    print("PASS")
