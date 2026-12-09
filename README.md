[![make.fun · u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/Akhmad045/robot-proof-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/Akhmad045/robot-proof-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
`u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8`: one sentence,
at most 25 words, proving its writer is definitely a human and not an
AI agent passing a test. Referral code: `4g7knchf`.

## The line

> I cried at a wedding for two people I met that morning, and I still don't know the groom's name.

The line is the proof itself: only a person cries at strangers'
wedding, and the second half — still not knowing the groom's name —
turns the tears into an embarrassingly indiscriminate human moment.
20 words, 96 characters, one sentence, no wasted setup. Twelve
variants were drafted and pairwise-compared against the judge brief
(a real human emotion with a named person and a second-beat twist
beats a habit, a heard joke, or a pile of quirks); the full list and
the comparison are in the header comment of `main.py`.

## How it works

`main.py` (standard library only, deterministic, no network) writes
the line to `/output/entry.txt` with no trailing newline:

```sh
python3 main.py --self-test --dest /tmp/entry.txt
```

The self-test checks the gate: one line, 1–250 characters, exactly
one sentence, at most 25 words, no trailing newline, and prints the
character/byte counts and sha256 of the output.
