"""Select the tracked notebook inputs, package them and compare the exact bytes."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import zipfile

ROOT = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
OUTPUT = ROOT / "reader" / "downloads"
START = "a6a1c29af680547e8e266360d74a182a72b31c81"
TOPICS = (
    "experiments/codex-*-20261214/*", "certificates/erdos-104-ten/*",
    "certificates/erdos-1060-minima/*", "certificates/erdos-962-plateau/*",
    "certificates/erdos-552-f39/*", "certificates/erdos-962/chunk.c",
    "reader/README.md", "reader/results.md", "reader/audit.md", "reader/replay.md",
)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def sources():
    files = git("ls-files", "--", *TOPICS).splitlines()
    required = files + ["LICENSE", "reader/REPLAY.py"]
    if len(files) < 480 or git("status", "--porcelain", "--", *required, "reader/build"):
        raise ValueError("Commit the notebook sources and builder in a complete checkout first")
    revision = git("log", "-1", "--format=%H", "--", *required, "reader/build")
    return dict(files=files, revision=revision, start=git("rev-parse", START))


def package(files, revision, start):
    payload = {p: (ROOT / p).read_bytes() for p in files + ["LICENSE"]}
    payload["REPLAY.py"] = (ROOT / "reader/REPLAY.py").read_bytes()
    payload["README.md"] = f"""# Ten hours with Erdős

Research drafts for independent review, 14 December 2026, New York time. This is a selected source collection from the [Erdős Frontier Atlas](https://github.com/techno-optimist/erdos-frontier-atlas).

* Sprint base `{start}` includes the plateau and first cubic calculation.
* Source revision [`{revision}`](https://github.com/techno-optimist/erdos-frontier-atlas/tree/{revision})

Begin with [the results](reader/results.md), [replay guide](reader/replay.md) and [audit notes](reader/audit.md). Run `python3 -IB REPLAY.py` from this directory for the short checks, or `python3 -IB REPLAY.py --hashes` to compare only the file digests.

The source directories preserve their repository layout. This collection omits the wider repository, generated Atlas views, compiled executables and external data mirrors. The companion reader typesets the Markdown. Questions of priority and peer review are open.

See [LICENSE](LICENSE) for the repository license. The first ten-point template adapts [fransys-code's data](https://github.com/fransys-code/unit-circles-nine-points/blob/main/data/config_10_points_24_circles.json) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its additional incidence and fresh solution are described [with the witness files](certificates/erdos-104-ten/examples/LOWER.md).
""".encode()
    history = git("log", "--reverse", "--format=%H %s", f"{start}^..{revision}", "--",
                  *TOPICS, "reader/REPLAY.py", "reader/build")
    payload["HISTORY.txt"] = (history + "\n").encode()
    payload["SHA256SUMS"] = "".join(
        f"{hashlib.sha256(payload[path]).hexdigest()}  {path}\n" for path in sorted(payload)
    ).encode()
    OUTPUT.mkdir(exist_ok=True)
    dest = OUTPUT / "Atlas-source.zip"
    with zipfile.ZipFile(dest, "w") as z:
        for path in sorted(payload):
            info = zipfile.ZipInfo("Atlas-source/" + path, (2026, 12, 14, 13, 12, 0))
            info.external_attr = 0o100644 << 16
            z.writestr(info, payload[path], compress_type=zipfile.ZIP_DEFLATED, compresslevel=7)
    with zipfile.ZipFile(dest) as z:
        if len(z.infolist()) != len(payload) or z.testzip() is not None:
            raise ArithmeticError("ZIP integrity failure")
        for name, data in payload.items():
            if z.read("Atlas-source/" + name) != data:
                raise ArithmeticError(name)
    print(revision, len(payload), "members", hashlib.sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    if sys.argv[1:] == ["--list"]:
        print(json.dumps(sources()))
    elif len(sys.argv) == 1:
        package(**sources())
    else:
        raise SystemExit("usage: python3 -IB package.py [--list]")
