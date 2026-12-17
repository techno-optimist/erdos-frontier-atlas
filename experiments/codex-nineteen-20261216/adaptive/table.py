"""Regenerate the small table for the 48 requests in the offline page."""
from pathlib import Path
import json
import check

HERE = Path(__file__).resolve().parent
PAIR = (42087, 23735)
RECORDS = {}


def parent_words(rooted, shapes, order):
    """Parent labels for each free tree, in the verifier's centroid order."""
    types = list(rooted)
    if list(rooted.values()) != list(range(len(types))):
        raise ValueError("rooted ordering changed")
    out = []

    def visit(parent, branches):
        here = len(word)
        word.append(check.ALPHABET[parent])
        for child in branches:
            visit(here, types[child])

    for row, index in shapes[order].items():
        if index != len(out):
            raise ValueError("catalogue changed")
        word = []
        visit(0, row)
        if len(word) != order:
            raise ValueError("tree size")
        out.append("".join(word))
    return out


def collect(pair, rows, holes, blocks, rooted, shapes):
    if pair != PAIR:
        return
    data = RECORDS
    data["rows"] = [line.split()[2:] for line in (HERE / "pairs.txt").read_text().splitlines()
                    if tuple(map(int, line.split()[:2])) == PAIR]
    data["small"] = parent_words(rooted, shapes, 13)
    large = parent_words(rooted, shapes, 15)
    data["choices"] = []
    palette = {}
    # For each of these first shapes, no single block already covers
    # all suffixes. Ask where every particular second shape can go.
    while holes:
        t = (holes & -holes).bit_length() - 1
        holes &= holes - 1
        columns = [0] * len(data["small"])
        for i, idx in enumerate(rows):
            options = 0
            for child in blocks[idx].moves.get(t, ()):
                options |= blocks[child].safe
            while options:
                j = (options & -options).bit_length() - 1
                options &= options-1
                columns[j] |= 1 << i
        if not all(columns):
            raise ValueError("shape without a continuation")
        runs = []
        for mask in columns:
            code = palette.setdefault(mask, len(palette))
            if runs and runs[-2] == code:
                runs[-1] += 1
            else:
                runs.extend([code, 1])
        data["choices"].append([t, large[t], runs])
    data["masks"] = list(palette)
    if (len(data["rows"]), len(data["small"]), len(data["choices"])) != (33, 1301, 48):
        raise ValueError("unexpected example counts")


if __name__ == "__main__":
    check.main(collect)
    print("const TABLE=" + json.dumps(RECORDS, separators=(",", ":")) + ";")
