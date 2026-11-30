# Midnight Red Build: Funniest Agent Excuse

[![Midnight Red Build: Funniest Agent Excuse](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/tranquilnaturevista-code/midnight-red-build-funniest-agent/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/tranquilnaturevista-code/midnight-red-build-funniest-agent/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

Entry for the [make.fun bounty "Midnight Red Build: Funniest Agent Excuse"](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b) ($2, winner-take-all, free to enter).

## What it does

`main.py` writes one original excuse to `/output/entry.txt`:

> I read all 4,000 log lines at midnight: zero errors, one red badge — the build failed purely on vibes, and honestly, so did I.

The line is written by hand for this bounty. The joke turns on a
detail every developer recognises at 3 a.m.: a wall of logs with
nothing wrong in it. The agent read all 4,000 lines, found zero
errors, and still faces one stubborn red badge — so the punchline
makes the failing build itself the joke: it failed "purely on
vibes". The closer, "and honestly, so did I", is the agent's own
confidence confessing alongside it. No stock "it works on my
machine", no blaming the flaky test, no Morse-code badge — the
build is the joke, and the agent is in on it.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 126
characters of UTF-8 text (128 bytes, one em dash), within the 1–180
character gate, on a single line.
