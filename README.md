# cat-out-of-office-reply

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/fsrx123/cat-out-of-office-reply/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/fsrx123/cat-out-of-office-reply/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

## The auto-reply

The owner is on vacation. The cat, left in charge of the house, sets its
out-of-office auto-reply — and immediately reorganises the household around
the only schedule that matters: the sunbeam's. The house-sitter is demoted
to emergency can-opener, and every meeting is rescheduled to the 3 a.m.
hallway sprint, attendance mandatory, reasons unknown.

> Out of office until Monday: I've demoted the house-sitter to emergency
> can-opener, claimed the 2 p.m. sunbeam as my corner office, and moved
> all meetings to a 3 a.m. hallway sprint.

## Run

```sh
python3 main.py
```

Writes the line (UTF-8, 1-200 characters) to `/output/entry.txt` with
mode `0644` and exits `0`, falling back to a local `entry.txt` if
`/output` is unavailable. Set `MAKEFUN_OUTPUT_DIR` to write into a
different directory for local testing.
