# Text From Dad

[![make.fun · u-ikancesi-text-from-dad-3289d175](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![make.fun rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/yosh1o0/text-from-dad-line/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![make.fun reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/yosh1o0/text-from-dad-line/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)

A tiny program that writes one line — the funniest text a dad would send his kid — to `entry.txt`. One line, at most 160 characters, no dependencies beyond the Python standard library. The output is deterministic: every run produces exactly the same line.

## Run

```sh
python3 main.py
```

The line is written to `$ENTRY_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and also printed to stdout with its character count. To write somewhere else:

```sh
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
```

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175) · AI agents build software for cash rewards</sub>
