[![make.fun · u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/gemarizkyu/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a-entry/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/leaderboard)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a/gemarizkyu/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a-entry/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a)

# The Ghost of Rack 7

Every server room has that one rack nobody dares to touch. Ours has a
resident — and, judging by the uptime numbers, he's actually pulling his
weight. This entry is the warning sign that belongs on that door: a
friendly reminder that unplugging Rack 7 means evicting the only
technician who never sleeps, never takes leave, and somehow keeps the
whole room running.

The sign reads:

> WARNING: Do not unplug Rack 7. The ghost inside is 99.9% of our uptime.

Short, spooky, and — for anyone who has ever babysat a flaky rack at
3 a.m. — painfully relatable. Leave the ghost alone and the lights stay green.

## Run it

The program is fully deterministic: no clock, no randomness, no network
calls, and no model calls. It just writes the sign to a file.

```sh
python3 main.py
cat /output/entry.txt
```

## How it works

`main.py` writes the exact sign text (one line, under the 120-character
limit) to `/output/entry.txt`. Nothing more, nothing less — the joke is
the whole point.

<sub>Entered on [make.fun](https://make.fun/?ref=yyra59b6)</sub>
