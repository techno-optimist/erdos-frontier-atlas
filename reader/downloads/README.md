# Ten hours with Erdős · Downloads

Start with the [results guide](../results.md) or [audit notes](../audit.md). These AI-assisted research drafts are open for independent review. The individual papers and figures capture specific stages of the work. Later developments and corrections appear in the notebook.

## Take the notebook offline

1. [Download Atlas.html](https://github.com/techno-optimist/erdos-frontier-atlas/raw/refs/heads/main/reader/downloads/Atlas.html) and open the saved file in a current browser. Search by problem number or title. All 253 Markdown pages, the code listings and math fonts are inside the file. External references require an internet connection.
2. [Download Atlas-source.zip](https://github.com/techno-optimist/erdos-frontier-atlas/raw/refs/heads/main/reader/downloads/Atlas-source.zip) for the original files and verification programs. Extract it and run `python3 -IB REPLAY.py` in the `Atlas-source` folder. See the [replay guide](../replay.md) for longer checks.

## Explore a picture

Download the HTML file and open it locally.

| Interactive | What to try |
|---|---|
| [Ten points](https://github.com/techno-optimist/erdos-frontier-atlas/raw/refs/heads/main/reader/downloads/ten-points.html) | Switch between the three drawings. Select a point to see which of the 25 circles pass through it. [Witnesses and attribution](../../certificates/erdos-104-ten/examples/LOWER.md) |
| [The detour](https://github.com/techno-optimist/erdos-frontier-atlas/raw/refs/heads/main/reader/downloads/Detour.html) | Explore the degree-16 lemniscate and compare the [certified path length bounds](../../experiments/codex-1041-paths-20261214/corridor.md). |
| [Two field notes](https://github.com/techno-optimist/erdos-frontier-atlas/raw/refs/heads/main/reader/downloads/Frontier.html) | Revisit the 201-term plateau and the first cubic calculation. See the [original proof](../../experiments/codex-699-cubic-20261214/README.md) and [later algorithm](../../experiments/codex-699-surfaces-20261214/README.md). |

## Read a paper

| PDF | Related work |
|---|---|
| [Two distances](Two-distances.pdf) | [Equality in the absolute bound](../../experiments/codex-502-equality-20261214/README.md) |
| [Coprime neighbors](Coprime-neighbors.pdf) | [Adjacent divisors and longer runs](../../experiments/codex-1100-shift-20261214/README.md) |
| [Derivative zeros](Derivative-zeros.pdf) | [Growth, phases and coverings](../../experiments/codex-906-zeros-20261214/README.md) |
| [Zeros and reliability](Zeros-and-reliability.pdf) | [The deformed exponential and complete graphs](../../experiments/codex-906-zeros-20261214/sokal/README.md) |

## Check the edition

The [SHA-256 manifest](SHA256SUMS) covers every HTML, PDF and ZIP in this folder. In a checkout, run `shasum -a 256 -c SHA256SUMS` here. See [how to build the notebook](../build/README.md).

The [early replay bundle](https://github.com/techno-optimist/erdos-frontier-atlas/raw/refs/heads/main/reader/downloads/Atlas-replays.zip) preserves the first two calculations, their original run logs, a table and a historical patch. The patch is already represented in the repository history. Use Atlas-source.zip for the full notebook.
