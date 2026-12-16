"""Count the shape-only restrictions on the first three rows."""
from collections import Counter
import importlib.util
from pathlib import Path
import sys


def free_trees(reader):
    rooted, shapes = reader.catalogue(18)
    types = {v: k for k, v in rooted.items()}
    for root in shapes[18]:
        tree = [[] for _ in range(18)]
        pos = 0

        def attach(children, parent=None):
            nonlocal pos
            here = pos
            pos += 1
            if parent is not None:
                tree[parent].append(here)
                tree[here].append(parent)
            for i in children:
                attach(types[i], here)

        if root[0] == -1:
            # Join the roots of the two equal halves.
            attach(types[root[1]])
            attach(types[root[2]], 0)
        else:
            attach(root)
        if pos != 18:
            raise ValueError("wrong tree size")
        yield tree


def marks(tree):
    # The three bits are moves II, III and IV respectively.
    mask = 0
    for a, row in enumerate(tree):
        if len(row) != 1:
            continue
        s = row[0]
        for b in tree[s]:
            if len(tree[b]) != 2:
                continue
            t = next(v for v in tree[b] if v != s)
            for v in tree[s]:
                if v not in (a, b):
                    if len(tree[v]) == 1:
                        mask |= 1
                    if len(tree[v]) == 2:
                        mask |= 2
            for v in tree[t]:
                if v != b:
                    if len(tree[v]) == 1:
                        mask |= 2
                    if len(tree[v]) == 2:
                        mask |= 1
            if any(w != a and len(nbrs) == 1 and nbrs[0] not in (s, t)
                   for w, nbrs in enumerate(tree)):
                mask |= 4
    return mask


if __name__ == "__main__":
    parity = Path(__file__).resolve().parents[4] / "certificates/erdos-743-parity"
    if len(sys.argv) > 1:
        parity = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("parity", parity / "stream.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    counts = Counter(marks(g) for g in free_trees(module))
    print("Masks", dict(sorted(counts.items())))
    if counts != {0: 2764, 3: 7, 4: 5260, 5: 32638, 6: 4929, 7: 78269}:
        raise ValueError("shape counts changed")
    print("I or IV suffices for", counts[0] + counts[4], "shapes")
