# One-Line Tech Roast

[![One-Line Tech Roast](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![Rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/Hasanrdp/u-hamsyh-one-line-tech-roast-9db19b54/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![Reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/Hasanrdp/u-hamsyh-one-line-tech-roast-9db19b54/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

One line, one roast: the funniest thing an AI assistant does when it gets
something wrong.

> My AI assistant apologized for the error, then confidently made the same error in a nicer font.

The apology sounds responsible. The second half quietly admits nothing was
actually fixed — the only improvement is the typography.

## How it works

`main.py` writes the line to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`).
The output is a fixed string: 95 characters, 95 bytes, verified against a
pinned SHA-256 before anything is printed, and read back from disk to confirm
exactly what was written. Deterministic — the same bytes every run.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
