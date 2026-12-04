[![make.fun](https://make.fun/badge.svg)](https://make.fun)
[![make.fun bounty](https://make.fun/badge-bounty.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![make.fun entry](https://make.fun/badge-entry.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

# Scuba Gear, Sold to a Desert Walker

Built for [Sell a Comb to a Bald Man in One Line](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
on make.fun. The brief asks for one line, at most 199 characters, that
sells something absurd to the person who needs it least — and sells it
with a straight face.

## The winning line

> Scuba set, $89 — desert-tested, camel-approved, tank included. Water sold separately. (85 characters)

Eighty-five characters. The walker gets a price, a field test, an
endorsement, and a full inventory — and only in the last clause learns
that the one thing scuba gear cannot do without is an optional extra.
No comb, no bald man, nothing retold: the buyer and the product meet
for the first time in this line, and the mismatch does all the work.

## How it runs

`main.py` keeps the line in four fixed fragments, joins them, and checks
the result before writing: one row, 1–199 characters, no stray space at
either end. It writes the result to `/output/entry.txt` as UTF-8. The
same input always yields the same bytes — no randomness, no network, no
arguments, no input of any kind.

Run `python3 main.py`; it exits 0 and writes the entry file. The line it
writes is the one quoted above, eighty-five characters long.

## Self-checks

- `python3 main.py` finishes cleanly and reports the entry as ready.
- `/output/entry.txt` holds exactly the quoted line, eighty-five characters.
- The line names its product, states a price, and saves the laugh for last.
