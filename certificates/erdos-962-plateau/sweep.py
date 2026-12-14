"""Replay a smoothness scan in disjoint pieces. Ranges include both endpoints."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess


def scan(binary, lo, hi, threshold):
    result = subprocess.check_output([str(binary), str(lo), str(hi), str(threshold)])
    count, first, last, left, span = map(int, result.split())
    return [lo, hi, count, first, last, left, span]


def ranges(lo, hi, parts):
    edges = [lo + (hi - lo + 1) * i // parts for i in range(parts + 1)]
    return [(x, y-1) for x, y in zip(edges, edges[1:])]


def sweep(binary, lo, hi, threshold, parts, jobs):
    intervals = ranges(lo, hi, parts)
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        tasks = [pool.submit(scan, binary, x, y, threshold) for x, y in intervals]
        for task in tasks:
            yield task.result()


def combine(rows, lo, hi):
    """Return (count, first, last, left end of earliest longest span, span)."""
    total = first = prev = left = span = 0
    cursor = lo
    for x, y, count, start, last, pos, width in rows:
        if x != cursor or y < x or not 0 <= count <= y-x+1:
            raise ValueError("missing, overlapping or malformed interval")
        cursor = y+1
        if not count:
            if any((start, last, pos, width)):
                raise ValueError("bad empty piece")
            continue
        if not x <= start <= last <= y or (last == start) != (count == 1):
            raise ValueError("inconsistent smooth endpoints")
        if count == 1:
            if pos or width:
                raise ValueError("unexpected span")
        elif not (start <= pos < pos + width <= last and
                  count-1 <= last-start <= (count-1)*width):
            raise ValueError("inconsistent span")
        if not first:
            first = start
        if prev and start-prev > span:
            span, left = start-prev, prev
        if width > span:
            span, left = width, pos
        prev = last
        total += count
    if cursor != hi+1:
        raise ValueError("missing tail")
    return [total, first, prev, left, span]


def compile_scan(binary):
    source = Path(__file__).resolve().with_name("scan.c")
    subprocess.run(["cc", "-O3", "-std=c11", str(source), "-o", str(binary)], check=True)
