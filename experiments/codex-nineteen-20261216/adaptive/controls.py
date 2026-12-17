"""Fast placement checks before doing the full lower replay."""
from pathlib import Path
import check


def reject(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("accepted damaged input")


lines = (Path(__file__).parent / "pairs.txt").read_text().splitlines()
rows = list(check.placements(lines))
if len(rows) != 593 or {pair for pair, _ in rows} != check.REQUIRED:
    raise ValueError("missing placements")
if len(set(lines)) != 589 or len({key for _, key in rows}) != 484:
    raise ValueError("unexpected distinct placement counts")
r, b, red, blue = lines[0].split()
for fields in (
        ("76893", b, red, blue),
        (r, "10741", red, blue),
        (r, b, red[:-1], blue),
        (r, b, red, blue.replace("-", "0", 1)),
        (r, b, "01" + red[2:], blue),
        (r, b, "10" + red[2:], blue),
        (r, b, red[:-1] + "H", blue),
        (r, b, red, blue[:-1] + "?")):
    reject(lambda: list(check.placements([" ".join(fields)])))

# Vertex relabeling and isolated padding preserve the mask key.
g = [sum(1 << j for j in range(15) if i != j and i+j < 15) for i in range(15)]
f = [0]*19
for i in range(15):
    f[18-i] = sum(1 << (18-j) for j in range(15) if g[i] >> j & 1)
if check.key(g) != check.key(f):
    raise AssertionError("renaming changed a graph")
reject(lambda: check.key(f[:8]))
f[6] |= 1 << 5
f[5] |= 1 << 6
reject(lambda: check.key(f))
print("PASS 593 placements, renaming and ten rejection controls")
