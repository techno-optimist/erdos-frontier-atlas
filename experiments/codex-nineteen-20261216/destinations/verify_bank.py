"""Replay order-15 destinations from the P743 parity proof and its extensions."""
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


def bank_from_stream(module, source, reference):
    rooted, shapes = module.catalogue(15)
    blocks, arcs, language = module.parse(source, 15, rooted, shapes)
    tops = [(i, b) for i, b in enumerate(blocks) if b.k == 15]
    # The parity replay expects the half graph at the end. That duplicate
    # serves as a sentinel and gives no additional destination.
    if len(tops) != len(reference) + 1 or tops[0][1].adj != module.half(15):
        raise ValueError("incorrect number or order of order-15 destinations")
    keys = set()
    for expected, (i, block) in zip(reference, tops[:-1]):
        if not language.accepts(15, (i,)):
            raise ValueError("incomplete lower language")
        adj = block.adj
        if adj != expected:
            raise ValueError("transcript disagrees with destination list")
        for j in range(7):
            if (adj[j] & 127) != (127 ^ (1 << j)) or bin(adj[j]).count("1") != 14 - j:
                raise ValueError("invalid clique")
        key = tuple(sorted(adj[7:]))
        if not 8 <= len(key) <= 10 or key[-1] > 127 or key in keys:
            raise ValueError("invalid or repeated independent sides")
        keys.add(key)
    return len(blocks), arcs


def replay(folder, extra, reference, scratch):
    program = scratch / "odd-lower"
    subprocess.run(["c++", "-std=c++17", "-O3", "-I", str(folder), str(HERE / "bank_stream.cpp"), "-o", str(program)],
                   check=True)
    cmd = [str(program), str(folder / "hosts15.txt"), str(folder / "extra17.txt"),
           str(extra)]
    module = checker(folder)
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as process:
        try:
            counts = bank_from_stream(module, process.stdout, reference)
        except BaseException:
            process.kill()
            raise
        if process.wait():
            raise ValueError("lower generator failed")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="certificates/erdos-743-parity")
    parser.add_argument("instructions", type=Path)
    parser.add_argument("bank", type=Path)
    args = parser.parse_args()
    reference = [tuple(map(int, s.split())) for s in args.bank.read_text().splitlines()]
    with tempfile.TemporaryDirectory() as tmp:
        blocks, arcs = replay(args.folder.resolve(), args.instructions.resolve(), reference, Path(tmp))
    print(f"PASS {len(reference)} order-15 destinations with {blocks} blocks and {arcs} injections")


if __name__ == "__main__":
    main()
