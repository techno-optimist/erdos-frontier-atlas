"""Integer checks for the prescribed-activity construction. Python 3.9+."""


if not __debug__:
    raise RuntimeError("These controls need assertions. Run without -O.")


def seed(m):
    assert m >= 1
    digits = []
    while m > 1:
        if m % 2 == 0 and m >= 4:
            digits.append(2)
            m = m // 2 - 1
        else:
            digits.append(1)
            m -= 1
    return digits[::-1]


def all_seeds():
    for m in range(1, 4097):
        digits = seed(m)
        value = 1
        for q in digits:
            value = q * (1 + value)
        assert value == m
        assert 2 * sum(digits) <= 6 * (m.bit_length() - 1) + 4
        assert all(sum(digits[i:i+3]) >= 4 for i in range(len(digits)-2))
    print("seed values: 4096")


def join(activity, *children):
    """Exact (vacant weight, occupied weight, order) without division."""
    a, b, n = 1, activity, 1
    for x, y, k in children:
        a *= x + y
        b *= x
        n += k
    return a, b, n


def base(activity, d, j):
    def J(*trees):
        return join(activity, *trees)

    edge = J(J())
    g0 = J(J(J(J(), J(edge))))
    assert g0[2] == 7
    comp, t = edge, 2
    for _ in range(j):
        comp = J(J(*([comp] * d)))
        t = 1 + t**d
    cost = 2 + comp[2]
    assert cost == 2 + 2 * (d**(j+1) - 1) // (d - 1)
    return g0, edge, comp, t, cost


def terminals(R, d, j):
    activity = R*(1+R)**2
    g0, edge, comp, t, cost = base(activity, d, j)
    # theta = 1/5. Compute the logarithmic floor by comparison of powers.
    power, k = 1, 0
    while (power*t)**5 <= R**4:
        power *= t
        k += 1
    assert k > 0
    m = ((t-1)*R - t*(power-1)) // ((t-1)*power)
    assert m >= 2
    ends = []
    for i, start in enumerate((m-1, m+2)):
        tree = g0
        digits = seed(start)
        for q in digits:
            step = join(activity, tree) if q == 1 else join(activity, tree, edge)
            tree = join(activity, step)
        ideal = start
        for _ in range(k):
            tree = join(activity, join(activity, tree, comp))
            ideal = t*(1 + ideal)
        a, b, order = tree
        assert order == 7 + cost*k + 2*sum(digits)
        assert power <= abs(ideal-R) <= 2*power
        assert abs(ideal*a-b) < a
        assert (b > R*a) == bool(i)
        ends.append(tree)
    (a, b, _), (c, e, _) = ends
    # A constant-times R^(-1/5) relative error, tested directly.
    assert R * (e*a-b*c)**5 <= (5*b*c)**5
    return tuple(ends)


def branch(activity, R, left, right):
    """Combine nonidentical bracketing pairs along one monotone sequence."""
    ratio = lambda pair: (pair[1][1]*pair[0][0], pair[1][0]*pair[0][1])
    options = [join(activity, left[i], right[j]) for i, j in ((0, 0), (1, 0), (1, 1))]
    assert options[0][1] >= R*options[0][0]
    assert options[2][1] <= R*options[2][0]
    i = int(options[1][1] > R*options[1][0])
    pair = (options[i+1], options[i])
    assert pair[0][1] <= R*pair[0][0] and pair[1][1] >= R*pair[1][0]
    num, den = ratio(pair)
    x, y = ratio((left, right)[i])
    assert den <= num and num*y <= den*x
    return pair


def check():
    all_seeds()
    examples, joins = 0, 0
    for R in [2**22-5, 2**24+21, 2**28-3, 2**32+127, 2**42-101]:
        for d, j in ((2, 0), (2, 1), (2, 2), (3, 1), (3, 2), (5, 1), (4, 2)):
            pair = terminals(R, d, j)
            examples += 1
            if R < 2**23:
                activity = R*(1+R)**2
                shapes = [pair]
                for i in range(5):
                    other = shapes[-1] if i % 2 == 0 else shapes[0]
                    shapes.append(branch(activity, R, shapes[-1], other))
                    joins += 1
    print("prescribed odds:", examples, "terminal pairs,", joins, "binary joins")


if __name__ == "__main__":
    check()
