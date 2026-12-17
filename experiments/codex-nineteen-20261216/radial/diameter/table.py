"""Render a compact offline map from the decisions of check.py."""
from collections import Counter
from pathlib import Path
from itertools import groupby, product
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check

LABELS = ('strict', 'three nonleaves', 'high degree', 'two branches',
          'smaller family', 'direct', 'adaptive', 'open')


def order(code):
    return code.count('0'), len(code), tuple(-int(d, 16) for d in code)


def serialize(decisions):
    rows = sorted(check.RED, key=order)
    columns = sorted(check.BLUE, key=order)
    assert set(decisions) == set(product(rows, columns))
    count = Counter(decisions.values())
    runs = []
    for row in rows:
        codes = (LABELS.index(decisions[row, col]) for col in columns)
        line = []
        for code, group in groupby(codes):
            line += [code, sum(1 for _ in group)]
        runs.append(line)
    table = dict(rows=rows, columns=columns, runs=runs, counts=[count[n] for n in LABELS])
    payload = json.dumps(table, separators=(',', ':'))
    return 'const atlas = ' + payload + ';\n'


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass an output path for the generated table.')
    decisions = check.full()
    Path(sys.argv[1]).write_text(serialize(decisions), encoding='ascii')
