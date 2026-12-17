"""Check the online placement format and reject invalid strategies."""
import base64
import lzma
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
d = runpy.run_path(str(HERE / "online.py"))
runner = Path(sys.argv[1]).resolve()
read, replay = d["read_maps"], d["replay"]
data = lzma.decompress(base64.b64decode((HERE / "online11.xz.txt").read_bytes()))
records = data.splitlines(keepends=True)
first = records[0]
sample = read(b"".join(records[::max(1, len(records)//8)]))
replay(sample, runner, 5)
a, b, word = first.split()
valid = read(first)


def reject(why, action):
    try:
        action()
    except ValueError as exc:
        d["need"](why in str(exc), "wrong failure")
        print("Rejected", exc)
        return
    raise RuntimeError("accepted a damaged proof")


reject("repeated pair", lambda: read(first + first))
reject("noncanonical", lambda: read(b"0" + first))
reject("outside catalogue", lambda: read(b"-1 " + b + b" " + word))
reject("outside catalogue", lambda: read(a + b" 48629 " + word))
reject("bad placement", lambda: read(first[:-2]))
reject("bad placement", lambda: read(first[:-2] + word[-2:-1]))
reject("no placements", lambda: replay({}, runner, 5))
reject("invalid upper assignment", lambda: replay(
    dict.fromkeys(valid, word[:19] + word[19:38]*2), runner, 5))
# Rename the first two centers in the destination alone. The upper two
# placements still partition the host. The specified star order is wrong.
renamed = word[:19].translate(bytes.maketrans(b"AB", b"BA")) + word[19:]
reject("no strategy", lambda: replay(dict.fromkeys(valid, renamed), runner, 5))
print("PASS nine negative controls")
