# One Line Only: The Late-for-Work Excuse

[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/ShadowXr-code/late-work-excuse/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/ShadowXr-code/late-work-excuse/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40): one line, the funniest excuse for being late to work.

## The excuse

> My dog hid my left shoe and held it hostage until I traded him breakfast — that's why I'm late.

## How it works

`main.py` (Python 3, standard library only, deterministic) writes the excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt`, after checking the gate: UTF-8 text of 1 to 120 characters, not only whitespace. It then reads the file back byte for byte to confirm it matches.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
