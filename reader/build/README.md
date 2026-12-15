# Rebuilding the notebook

Start with a full Git checkout of the edition you want to reproduce. The builder includes the history from [the first calculation](https://github.com/techno-optimist/erdos-frontier-atlas/commit/a6a1c29af680547e8e266360d74a182a72b31c81) and identifies the most recent commit affecting its inputs. Commit any new research or builder changes before taking a snapshot.

From this folder, use Node.js 20.6 or newer, npm, Git and Python 3.9 or newer.

```sh
npm ci --ignore-scripts
npm run build
python3 -IB package.py
```

Both commands use the tracked paths selected in [package.py](package.py). The HTML contains typeset notes, source listings, fonts and their licenses. Open [Atlas.html](../downloads/Atlas.html) locally. The ZIP contains the underlying files, including the compressed census data, plus the replay script, a short history and SHA-256 digests. The papers and individual interactives are separate snapshots. Compression libraries can affect the bytes of generated files.

## Checks

The renderer fails on unresolved cross-references or formula errors. To exercise search, navigation, chapter links, anchors and layout offline, run `python3 -B reader_test.py --all` with Python Playwright and Chromium installed. Set `CHROMIUM` to use an existing browser executable. The test checks every entry at 390 pixels and every Markdown page at 1,280 pixels.

Run `python3 -IB ../REPLAY.py quick` for a short mathematical check. See [the replay guide](../replay.md) for longer runs. When publishing a new edition, review the output changes, then refresh [the download digests](../downloads/SHA256SUMS) from the downloads folder with `shasum -a 256 *.zip *.html *.pdf > SHA256SUMS`.
