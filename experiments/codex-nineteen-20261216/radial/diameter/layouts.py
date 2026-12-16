"""Render the upper placements, grouping repetitions only for display."""
from collections import defaultdict
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def edges(word):
    return tuple(sorted(tuple(sorted((x, int(y, 19))))
                        for x, y in enumerate(word) if y != "-" and x != int(y, 19)))


def data():
    sets = defaultdict(dict)
    for line, item in enumerate((HERE / "extra.txt").read_text().splitlines(), 1):
        a, b, r, s = item.split()
        red, blue = edges(r), edges(s)
        occupied = set(red + blue)
        if (len(red), len(blue), len(occupied)) != (18, 16, 34) or any(
                x + y >= 19 for x, y in occupied):
            raise ValueError(f"bad edge set at line {line}")
        record = sets[a + "/" + b].setdefault((red, blue), [r + s])
        record.append(line)
    if len(sets) != 179 or sum(map(len, sets.values())) != 4054 or line != 4061:
        raise ValueError("wrong table size")
    return {key: list(group.values()) for key, group in sorted(sets.items())}


if __name__ == "__main__":
    print("const layouts = " + json.dumps(data(), separators=(",", ":")).replace("],[", "],\n[") + ";")
