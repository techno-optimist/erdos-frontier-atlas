"""Check odd tree-packing destinations, including partial order-15 coverage."""
import argparse
import importlib.util
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def checker(folder):
    spec = importlib.util.spec_from_file_location("odd_lower", folder / "stream.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ordinal_labels(module, rooted, shapes):
    """Translate first-appearance leaf-addition order to centroid labels."""
    layer = [(0,)]
    for k in range(2, 16):
        new = {}
        for parent in layer:
            for v in range(k - 1):
                child = list(parent)
                child[v] |= 1 << (k - 1)
                child.append(1 << v)
                label = module.tree_shape(child, k, rooted, shapes)
                new.setdefault(label, child)
        if sorted(new) != list(range(len(shapes[k]))):
            raise ValueError("incomplete leaf-addition catalogue")
        layer = new.values()
    return list(new)


def validated_key(adj):
    if not 15 <= len(adj) <= 17:
        raise ValueError("wrong vertex count for destination")
    for j in range(7):
        if (adj[j] & 127) != (127 ^ (1 << j)) or bin(adj[j]).count("1") != 14 - j:
            raise ValueError("invalid clique")
    key = tuple(sorted(adj[7:]))
    if key[-1] > 127:
        raise ValueError("independent side contains an edge")
    return key


def bank_from_stream(module, source, reference, partial, gaps):
    rooted, shapes = module.catalogue(15)
    labels = ordinal_labels(module, rooted, shapes) if partial else []
    blocks, arcs, language = module.parse(source, 15, rooted, shapes)
    tops = [(i, b) for i, b in enumerate(blocks) if b.k == 15]
    if not reference or len(tops) != len(reference) + len(partial) + 1:
        raise ValueError("wrong number of order-15 destinations")
    if tops[0][1].adj != module.half(15) or tops[-1][1].adj != module.half(15):
        raise ValueError("wrong end markers")
    if len(partial) != len(gaps):
        raise ValueError("missing partial declarations")
    keys = {}
    partial_shapes = 0
    for j, (i, block) in enumerate(tops[:-1]):
        key = validated_key(block.adj)
        if j < len(reference):
            if key in keys:
                raise ValueError("repeated universal destination")
            keys[key] = (block.adj, set())
            if block.adj != reference[j] or not language.accepts(15, (i,)):
                raise ValueError(f"invalid universal destination {j}")
        else:
            p = j - len(reference)
            if block.adj != partial[p]:
                raise ValueError(f"wrong partial destination {p}")
            missing = gaps[p]
            if (missing != sorted(set(missing)) or len(missing) >= len(labels)
                    or any(x < 0 or x >= len(labels) for x in missing)):
                raise ValueError(f"malformed omitted-shape list for {p}")
            # A later pass may strengthen an earlier partial row of this
            # same labelled graph. Both proofs are checked independently.
            if key in keys:
                adj, previous = keys[key]
                if adj != block.adj or not set(missing) < previous:
                    raise ValueError("repeated destination with no strict improvement")
            keys[key] = (block.adj, set(missing))
            wanted = language.all[15]
            for x in missing:
                wanted ^= 1 << labels[x]
            if block.safe & wanted != wanted:
                raise ValueError(f"unsupported shape claimed at partial destination {p}")
            partial_shapes += len(labels) - len(missing)
    return len(blocks), arcs, partial_shapes


def replay(folder, extra, reference, partial, gaps, scratch):
    program = scratch / "odd-destinations"
    subprocess.run(["c++", "-std=c++17", "-O3", "-I", str(folder),
                    str(HERE / "frontier_stream.cpp"), "-o", str(program)], check=True)
    cmd = [str(program), str(folder / "hosts15.txt"), str(folder / "extra17.txt"), str(extra)]
    module = checker(folder)
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as process:
        try:
            counts = bank_from_stream(module, process.stdout, reference, partial, gaps)
        except BaseException:
            process.kill()
            raise
        if process.wait():
            raise ValueError("lower generator failed")
    return counts


def hosts(path):
    return [tuple(map(int, s.split())) for s in path.read_text().splitlines()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="certificates/erdos-743-parity")
    parser.add_argument("instructions", type=Path)
    parser.add_argument("bank", type=Path)
    parser.add_argument("--partial", type=Path, nargs=2, action="append", metavar=("HOSTS", "OMISSIONS"))
    args = parser.parse_args()
    reference = hosts(args.bank)
    partial, gaps = [], []
    for names, mask in args.partial or ():
        partial.extend(hosts(names))
        gaps.extend(list(map(int, s.split())) for s in mask.read_text().splitlines())
    with tempfile.TemporaryDirectory() as tmp:
        blocks, arcs, safe = replay(args.folder.resolve(), args.instructions,
                                    reference, partial, gaps, Path(tmp))
    print(f"PASS {len(reference)} universal and {len(partial)} partial destinations, "
          f"{safe} partial first shapes, {blocks} blocks, {arcs} injections")


if __name__ == "__main__":
    main()
