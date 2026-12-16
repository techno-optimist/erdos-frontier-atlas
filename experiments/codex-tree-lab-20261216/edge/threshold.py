"""Check the contraction threshold and activity-125/8 mean certificate."""
from fractions import Fraction as Q
import json
from pathlib import Path
from runpy import run_path


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


ACTIVITY = Q(125, 8)
GOAL = Q(1677, 2000)
TABLE = (
    [1554092, 1797404, 1846880, 1859462, 1840317, 1821153,
     1765551, 1669064, 1572556, 1476029, 1379481, 1183097,
     986693, 790270, 593826, 397362, 0],
    [7, -2360, -157616, -312891, -468187, -623502, -817905,
     -1014309, -1210733, -1407177, -1786010, -2213040,
     -2722064, -3336227, -4461993, -5903005, -7344037],
)


def h(t):
    lower = sum(t**j/j for j in range(1, 41))
    return lower, lower+t**41/(1-t)


def derivative_bracket(t):
    a, b = h(t)
    y = (t**2+t)/(1-t)
    return y-2*b, y-2*a


def threshold():
    l, r = Q('0.4546'), Q('0.4547')
    require(derivative_bracket(l)[1] < 0, 'left sign')
    require(derivative_bracket(r)[0] > 0, 'right sign')
    t = h(l)[0]/r**2
    term = total = Q(1)
    for j in range(1, 21):
        term *= t/j
        total += term
    require(l/(1-l)*total > ACTIVITY, 'strict threshold')


if __name__ == '__main__':
    threshold()
    edge = run_path(str(Path(__file__).with_name('edge.py')))
    slope = run_path(str(Path(__file__).with_name('slope.py')))
    result = edge['check'](ACTIVITY, GOAL, TABLE)
    result['second_proof_intervals'] = slope['certify'](ACTIVITY, TABLE)
    result['activity'] = str(ACTIVITY)
    result['threshold_above_activity'] = True
    print(json.dumps(result))
