"""High-precision diagnostics for shifted.md. These are not interval bounds."""
from decimal import Decimal as D, localcontext


def check(ok):
    if not ok:
        raise ArithmeticError("diagnostic failed")


def test(k, precision):
    with localcontext() as ctx:
        ctx.prec = precision
        k = D(k)
        b = D(2).ln()
        c0 = b / 3
        length = k + 2 / k.sqrt()
        slope = k - 1 / k.sqrt()
        w = (-c0 * length).exp()
        scale = k**4 * w**3
        base = 1 - 2 * w / b
        correction = (4 / b**2 + 2 / b + 4 * length / (3 * b)
                      - slope**2 / 9) * w**2
        prediction = base + correction

        def equations(c):
            g = 2 * (-c * length).exp()
            r = c * slope * g / (1 + g)
            diamond = b - 3 * c + (1 + g).ln() + r**2 / (12 * c)
            # Directly recompute the cover criterion for a repeated split.
            x = (r / (3 * c)).exp()
            y = 1 / x.sqrt()
            z = k / (x * y)
            leaf = 1 / z.sqrt()
            branch = (-c * z).exp() * 2 * (-2 * c * leaf).exp()
            gain = 2 * (-c * x).exp() * (-2 * c * y).exp()
            return diamond, gain * (1 + branch) - 1

        residuals = []
        for i in range(2):
            # Both equations have slope tending to -3 in this interval.
            c = c0
            for _ in range(100):
                err = equations(c)[i]
                if abs(err) < scale * D("1e-14"):
                    break
                c += err / 3
            else:
                raise ArithmeticError("iteration did not converge")
            check(c0 < c < c0 + w)
            check(equations(c - scale * D("1e-10"))[i] > 0)
            check(equations(c + scale * D("1e-10"))[i] < 0)
            ratio = c0 / c
            residuals.append((ratio - prediction) / scale)
            check(abs(residuals[-1]) < D("0.01"))
            # Negative control. Reverse the last sign in the formula.
            changed = prediction + 2 * (slope * w)**2 / 9
            check(abs(ratio - changed) > D("0.01") * scale)
        return residuals


if __name__ == "__main__":
    print("K   normalized residual for W and for the repeated split")
    for k in (32, 64, 96, 128, 192, 256, 384, 512):
        a = test(k, 185)
        b = test(k, 215)
        check(max(abs(x-y) for x, y in zip(a, b)) < D("1e-12"))
        print("%3d" % k, *(f"{v:+.10f}" for v in b))
    print("PASS 8 parameters, two precisions, sign-reversal controls")
