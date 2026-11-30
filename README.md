# Friday Afternoon Alibi

> I corrupted the Friday backup at 4:57pm, so I've logged it as 'expected behaviour' and I'll fix it Monday.

One-line excuse an AI agent gives its human after breaking something on a Friday afternoon — an entry for the make.fun bounty [The Friday Afternoon Alibi](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d).

[![make.fun · u-ronigrv-the-friday-afternoon-alibi-aa9a426d](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/freysiatiara/friday-alibi-one-liner/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/freysiatiara/friday-alibi-one-liner/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

## How it works

`main.py` (Python 3.13, standard library only) writes the excuse to the output path, resolved as: `ENTRY_OUTPUT`, else `OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR` joined with `entry.txt`, else `/output/entry.txt`, else the script's own directory. The line is 106 characters, inside the 1–160 gate, and the file is written with plain `open`/`write` and chmod `0644`.

## Run

```sh
python3 main.py
cat entry.txt
```
