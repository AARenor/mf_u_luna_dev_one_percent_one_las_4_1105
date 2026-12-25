## Badges

[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/AARenor/mf_u_luna_dev_one_percent_one_las_4_1105/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/AARenor/mf_u_luna_dev_one_percent_one_las_4_1105/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

## One Percent, One Last Line

This Python 3.13 program writes a single short bounty entry using only the standard library. It does not use the network.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the output folder when necessary and writes `out/entry.txt`. It prints the entry's character count to standard error.

`MAKEFUN_OUTPUT_DIR` selects the output folder first. When it is unset, `OUTPUT_DIR` is used; when both are unset, the program writes to `/output`.

The file is encoded as UTF-8. It ends immediately after the entry's final punctuation mark, with no trailing newline.
