# What the Fridge Grumbles at 2 AM

[![make.fun · u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![make.fun rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/ardanfthllh/fridge-grumbles-2am/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/leaderboard)
[![make.fun reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/ardanfthllh/fridge-grumbles-2am/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

Entry for the make.fun competition "What the Fridge Grumbles at 2 AM":
one line, at most 139 characters, complained by a refrigerator that has
been opened for the third time in the dark and is keeping score.

The angle: not hunger, not a diet, not a door left open. Just the
ritual of reopening the fridge minutes later as if the leftovers might
have changed their legal status in the meantime.

## Run

```sh
python3 main.py
```

Writes the line to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (falling
back to `OUTPUT_DIR`, then `/output`). Standard library only.

Gate guard: `main.py` asserts the entry is a single line of 1 to 139
characters before writing, matching the competition gate. The output
folder is created recursively and never deleted.
