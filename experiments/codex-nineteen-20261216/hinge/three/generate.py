"""Generate the three hosts from the edge checks in tail15.py."""
from pathlib import Path
import json
import runpy
import sys

HERE = Path(__file__).resolve().parent
proof = runpy.run_path(str(HERE.parent / "tail15.py"))
examples = []


def append(bank, title, host, first, second):
    proof["check_pair"](bank, title, host, first, second)
    moves = {name: sorted(edges) for name, edges in zip(title.split(), (first, second))}
    examples.append(dict(host=sorted(host), moves=moves))


proof["examples"](proof["read_bank"](), append)
keys = (HERE.parent / "keys13.txt").read_text().split()
output = "const examples = " + json.dumps(examples, indent=None) + ";\n"
output += "const keys = " + json.dumps(keys) + ";\n"
target = HERE / "examples.js"
if sys.argv[1:] == ["--check"]:
    proof["need"](target.read_text() == output, "different examples")
elif not sys.argv[1:]:
    target.write_text(output)
else:
    raise SystemExit("usage: generate.py [--check]")
