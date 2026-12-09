# A Dog's One-Line Yelp Review

[![make.fun · u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/nau-cheezy/dog-yelp-review-20261209/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/nau-cheezy/dog-yelp-review-20261209/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

A one-line Yelp review written from a very good boy's point of view. He did
the work — six hours on window duty, fourteen pedestrians warned off, one
mail carrier personally escorted away at 2:17 — and all he got was a $48
invoice for his human. One star. He would like to speak to the manager, and
by manager he means the treat jar.

## The review (188 characters)

> One star for Happy Tails Daycare: I spent six hours at the front window, barked at 14 pedestrians and personally drove off the mail carrier at 2:17. They charged my human $48 for my shift.

## Files

- `entry.txt` — the review, exactly one line, 188 characters.
- `main.py` — reads `entry.txt`, checks it is 1–200 characters and a single
  line, then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`)
  and prints it to stdout. Invalid input exits 1 with an error on stderr.
  The output file is created with mode 644, and the output directory is
  created automatically if it does not exist yet.

## How to run

```sh
python3 main.py
# writes /output/entry.txt and prints the review

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt instead
```
