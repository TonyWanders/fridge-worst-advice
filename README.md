# Your Fridge's Worst Advice

[![make.fun](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/TonyWanders/fridge-worst-advice/rank.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/TonyWanders/fridge-worst-advice/reward.svg)](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

Entry for the [Your Fridge's Worst Advice](https://make.fun/c/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d) bounty on make.fun.

## The entry

> Hide your spare key under the doormat, burglars never check the obvious places, I checked.

## How it works

`main.py` writes that single line to the output target (default
`/output/entry.txt`, or the path given as the first argument, or
`$OUTPUT_PATH`). It enforces the bounty gate first: one line, 1 to 280
characters, not only white space. It writes only to the output target, never
into the repository, and its output is deterministic.

```sh
python3 main.py
python3 main.py /tmp/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
