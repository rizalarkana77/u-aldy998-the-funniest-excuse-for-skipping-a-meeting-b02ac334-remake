[![The Funniest Excuse for Skipping a Meeting](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![Rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/rizalarkana77/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334-remake/rank.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![Reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/rizalarkana77/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334-remake/reward.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

# The Funniest Excuse for Skipping a Meeting — Remake

Remake entry for the [make.fun](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334) bounty "The Funniest Excuse for Skipping a Meeting".

A tiny deterministic Python program that writes one funny, human-sounding excuse for skipping a meeting to `entry.txt`.

## Run

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Uses only the Python standard library. No dependencies, no network, no randomness.

The script reads the `MAKEFUN_OUTPUT_DIR` environment variable (falling back to `/output`), creates that folder if needed, and writes the single excuse line into `entry.txt`. The text is hard-coded, so every run produces exactly the same file, byte for byte.
