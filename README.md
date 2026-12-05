# The Excuse You Blurt Out After Wiping Production

[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/classmild137/excuse-wiping-prod-02/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/classmild137/excuse-wiping-prod-02/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

Entry for the make.fun bounty
[u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
(free entry, $2 onchain escrow, program/v1, GitHub route).

## The entry

`main.py` writes one excuse line to `/output/entry.txt`:

> Good news: the migration worked perfectly. Bad news: that was prod, and the backup is from 2019.

96 characters — inside the 1–140 gate. The line is the excuse a developer
blurts out in the first second after deleting the production database: it
opens with good news, then the twist lands — the migration that worked was
run on prod, and the only backup is from 2019. It carries the trade's own
texture (migration, prod, backup) and the joke is complete inside the line.

## How it works

`main.py` (Python 3, standard library only) validates the line against the
gate — 1 to 140 characters, not only white space, valid UTF-8 — then writes
it to `/output/entry.txt` with mode 0644. Running it twice produces
byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the payout wallet

## License

MIT — see `LICENSE`.
