# laptop-last-words

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Ezreal23/laptop-last-words/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/Ezreal23/laptop-last-words/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

A make.fun entry for [The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658): a Python 3.13 program (standard library only) that writes one line to `/output/entry.txt` — a dying laptop's last words at 1% battery, no longer than 120 characters.

## The line

> Tell my charger it was in your bag the whole time — and your unsaved document is coming with me. 1%.

## Why this line

- **A distinct laptop voice:** resigned and sarcastic, spending its last percent on an audit instead of a plea.
- **Two true details:** the charger was in the bag all along, and the unsaved document goes down with the ship. Both are the user's fault, and the laptop knows it.
- **The last word is the battery:** the line ends where the laptop's attention is — on the final percent.
- **Short and sharp:** 100 characters, funny on first read, no setup and no explanation — a farewell, a blame and a hostage in one breath.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the program writes a constant line, no network, no clock, no randomness — two runs produce byte-identical output, and the program re-reads its output to prove it passes the 1-120 character gate before exiting.
