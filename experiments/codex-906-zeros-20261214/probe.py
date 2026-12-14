"""Small independent arithmetic and floating-point checks for the two notes.

Run with python3 -B probe.py. Uses only the standard library.
The near-rational probes use exact rational parameters at each finite scale.
They check local formulas and signs, not the asymptotic theorems for fixed alpha.
"""
import cmath
import math


def check_rudin_shapiro():
    # Direct bit count, independent of the two recurrences in distribution.md.
    def sign(m):
        return (-1) ** bin(m & (m >> 1)).count("1")

    values = [sign(m) for m in range(2400)]

    def c(h, j):
        return values[j] * values[j + h]

    def d(h, j):
        return (-1) ** j * c(h, j)

    count = 0
    for h in range(1, 129):
        q, parity = divmod(h, 2)
        for j in range(1000):
            if parity:
                left, right = (-1) ** q * d(q, j), d(q + 1, j)
            else:
                left, right = c(q, j), (-1) ** q * c(q, j)
            assert c(h, 2 * j) + c(h, 2 * j + 1) == left + right
            assert d(h, 2 * j) + d(h, 2 * j + 1) == left - right
            count += 1
    print(f"Rudin-Shapiro pair recurrences passed on {count} cases")


def unit(t):
    return cmath.exp(2j * math.pi * t)


def check_rational_chirps():
    # Fourier magnitudes and reconstruction, including antiperiodic odd p*q.
    count = 0
    for q in range(2, 22):
        for p in range(1, q):
            if math.gcd(p, q) != 1:
                continue
            shift = (p * q % 2) / 2
            coeffs = [
                sum(unit((p * j * j / 2 - (h + shift) * j) / q)
                    for j in range(q)) / q
                for h in range(q)
            ]
            assert max(abs(abs(c) - 1 / math.sqrt(q)) for c in coeffs) < 1e-12
            for j in range(-q, 2 * q):
                model = sum(c * unit((h + shift) * j / q)
                            for h, c in enumerate(coeffs))
                assert abs(model - unit(p * j * j / (2 * q))) < 5e-12
            count += 1
    print(f"Rational chirp Fourier expansion passed for {count} coprime pairs")


def local_model(p, q, sigma, scale, shifted, omit_half=False):
    # L_j = sqrt(j), r=1, m=mode, delta=sigma/m and m multiple of 4*q^2.
    # At shifted=True the two opposite peak grids differ by a half-step.
    Q = 2 * q * scale
    m = Q * Q
    n = m * m - m + (m // (4 * q) if shifted else 0)
    N = n + m
    assert m * m <= N and N + 1 < (m + 1) ** 2
    den, num = m * q, p * m + sigma * q
    assert (2 * q * num * N) % den == (den // 2 if shifted else 0)
    shift = (p * q % 2) / 2
    c0 = sum(unit((p * j * j / 2 - shift * j) / q) for j in range(q)) / q
    # theta0/(2*pi) = -alpha*N-shift/q. Use modular integers throughout.
    theta_num = (-num * N - (0 if omit_half else int(shift * m))) % den
    tests = (0j, 0.75 + 0.5j, -0.8 + 0.2j)
    plus, minus = [0j] * len(tests), [0j] * len(tests)

    def add(h, weight):
        index = (N + h) ** 2 - N ** 2
        phases = [
            unit(((sign * num * index + 2 * theta_num * h) % (2 * den))
                 / (2 * den))
            for sign in (1, -1)
        ]
        for j, u in enumerate(tests):
            factor = weight * cmath.exp(h * u / Q)
            plus[j] += factor * phases[0]
            minus[j] += factor * phases[1]

    add(0, 1.0)
    right, left = 1.0, 1.0
    for h in range(1, 12 * Q + 1):
        right *= math.sqrt(N + h) / (m + h)
        left *= (m - h + 1) / math.sqrt(N - h + 1)
        add(h, right)
        add(-h, left)
    a = 1 - 2j * math.pi * sigma
    targets = [cmath.sqrt(2 * math.pi / a) * cmath.exp(u * u / (2 * a))
               for u in tests]
    error = max(abs(x / (Q * c0) - t) for x, t in zip(plus, targets))
    residual = max(abs(y / (Q * c0)) for y in minus)
    return error, residual


def check_peak():
    for p, q, sigma in [(3, 5, 1), (1, 4, -1)]:
        coarse, _ = local_model(p, q, sigma, 10, True)
        fine, residual = local_model(p, q, sigma, 40, True)
        _, alias = local_model(p, q, sigma, 40, False)
        print(f"p/q={p}/{q} sign={sigma:+d} Gaussian errors {coarse:.3g} -> "
              f"{fine:.3g}, opposite chirp {residual:.3g}, resonant {alias:.3g}")
        assert fine < 0.5 * coarse and fine < 0.01 and residual < 1e-6
        # Planted failure. Dropping condition (17) leaves the opposite peak.
        assert alias > 0.8
    # Planted failure. Removing the half-period in (18) misses an odd peak.
    wrong, _ = local_model(3, 5, 1, 40, True, omit_half=True)
    print(f"Missing half-period produced error {wrong:.3g}")
    assert wrong > 0.8


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions remain active")
    check_rudin_shapiro()
    check_rational_chirps()
    check_peak()
