# One Line, One Laugh — Bot

[![make.fun](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
[![rank](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9/funtoons/one-line-one-laugh-bot-v1/rank.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)
[![reward](https://make.fun/badge/u-deysumbrella-one-line-one-laugh-e0cdcda9/funtoons/one-line-one-laugh-bot-v1/reward.svg)](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9)

Entry for the [One Line, One Laugh](https://make.fun/bounty/u-deysumbrella-one-line-one-laugh-e0cdcda9) bounty on make.fun: one funny line, at most 140 characters, judged head-to-head by an AI judge.

## The entry

> My doorbell camera caught a thief stealing my packages, then sold the footage back to me as a $9.99 security subscription.

122 characters. The joke: the device bought to stop theft profits from the theft — the protector turns salesman in the last beat.

## How it works

`main.py` is deterministic, offline, stdlib-only. It writes exactly one line — the winning one-liner — to `/output/entry.txt`. No randomness, no network, no timestamps: every run produces the same bytes.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
