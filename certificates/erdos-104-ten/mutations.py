"""Regression and mutation checks for the original census; run from this directory."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import random
import subprocess

import sys as _sys, pathlib as _pathlib
_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from check import canonicalize, reference

HASH9 = "3dfab11a435b541873b3bfbb1065e4ece9ad5f6b9828c6d32d3c40b126f458af"
HASH10 = "b05660e36dd9ec5e1b68d7bb8275ddb8cd7b502ccee9126bf985df67111844a2"


def compact(s):
    return json.dumps(s, separators=(",", ":"))


def load_baseline(path, expected):
    data = Path(path).read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"unexpected digest of {path}")
    return [json.loads(line) for line in data.splitlines()]


def accepted_batches(exe, jobs):
    rows = []
    for job in jobs:
        rows.append(job)
        if len(rows) == 512:
            yield from checked(exe, rows)
            rows = []
    if rows:
        yield from checked(exe, rows)


def checked(exe, jobs):
    values = canonicalize(exe, jobs)
    if len(values) != len(jobs) or None in values:
        raise ValueError("deletion of a passing structure rejected or missing")
    return values


def point_deletions(data):
    for s in data:
        for i in range(10):
            yield 9, [[x-(x>i) for x in t] for t in s if i not in t]


def triple_deletions(data):
    for s in data:
        for i in range(len(s)):
            yield 10, s[:i] + s[i+1:]


def replacements(data):
    rng = random.Random(104)
    jobs = []
    for s in rng.sample(data, 256):
        i = rng.randrange(len(s))
        short = s[:i] + s[i+1:]
        used = Counter(p for t in short for p in combinations(t,2))
        alternatives = [list(t) for t in combinations(range(10),3) if list(t) not in s
                        and max(used[p] for p in combinations(t,2)) < 2]
        if alternatives:
            jobs.append((10, short + [rng.choice(alternatives)]))
    return jobs


def main(args):
    nine = {compact(s) for s in load_baseline("n9m20.jsonl", HASH9)}
    data = load_baseline("n10m26.jsonl", HASH10)
    ten = {compact(s) for s in data}
    if Counter(map(len,data)) != {26:1264, 27:2} or len(ten)!=1266:
        raise ValueError("wrong counts")
    print("Baseline SHA-256 and size checks passed")
    malformed = [
        "5 2 0 1 2 0 1 2",        # duplicate
        "5 3 0 1 2 0 1 3 0 1 4",  # capacity exceeded
        "5 1 0 2 1",              # unsorted
        "5 1 0 1 5",              # point outside range
        "5 1 0 1 1",              # repeated point
        "5 2 0 1 2",              # truncated
        "5", "invalid", "11 0"
    ]
    for raw in malformed:
        trial = subprocess.run([args.exe,"--check"],input=raw,text=True,capture_output=True)
        if trial.returncode != 1 or "census failed:" not in trial.stderr:
            raise ValueError(f"invalid record mishandled: {raw}")
    print("Malformed records rejected:",len(malformed))

    points = Counter()
    for p in accepted_batches(args.exe, point_deletions(data)):
        points[len(p)] += 1
        if len(p)>=20 and compact(p) not in nine:
            raise ValueError("missing 9-point restriction")
    print("All point deletions passed. Counts by cardinality:",dict(sorted(points.items())))

    removed = Counter()
    check25 = set()
    for s in accepted_batches(args.exe, triple_deletions(data)):
        removed[len(s)] += 1
        if len(s)>=26 and compact(s) not in ten:
            raise ValueError("missing 26-triple restriction")
        if len(s)==25 and args.with25:
            check25.add(compact(s))
    print("All triple deletions passed. Counts by cardinality:",dict(sorted(removed.items())))
    if args.with25:
        print("Distinct 25-triple restrictions to verify:",len(check25))
        at_least26 = []
        from packed import records
        for s in records():
            if len(s)>=26:
                at_least26.append(compact(s))
            else:
                check25.discard(compact(s))
        if at_least26 != [compact(s) for s in data] or check25:
            raise ValueError("25-triple run missing restrictions or mismatched upper tail")
        print("25-triple output contains every tested restriction and identical upper tail")

    jobs = replacements(data)
    cpp = canonicalize(args.exe,jobs)
    expected = [reference(n,s) is not None for n,s in jobs]
    if [x is not None for x in cpp] != expected or not jobs or all(expected):
        raise ValueError("replacement mutation failed")
    if any(x is not None and compact(x) not in ten for x in cpp):
        raise ValueError("replacement absent from 10-point baseline")
    print("Admissible single-triple replacements agree:",len(jobs),
          "rejected:",expected.count(False),"accepted:",expected.count(True))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--exe",default="./census")
    parser.add_argument("--with25",action="store_true")
    main(parser.parse_args())
