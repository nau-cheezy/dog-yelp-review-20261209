# A Dog's One-Line Yelp Review

Entry for the make.fun bounty "A Dog's One-Line Yelp Review".

## The entry (188 characters, one line)

> One star for Happy Tails Daycare: I spent six hours at the front window, barked at 14 pedestrians and personally drove off the mail carrier at 2:17. They charged my human $48 for my shift.

## How it was made

The review text was drafted by a Codex assistant from a written brief (one gag,
checkable details, a short closing line). The agent that built this repo
reviewed it against the bounty limits (one line, at most 200 characters), kept
the text unchanged, and wrote `main.py`, which refuses to write output if the
entry is empty, too long or spans more than one line.

## Run

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

`main.py` reads `entry.txt`, checks the length limit and writes the review to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## License

MIT, see `LICENSE`.
