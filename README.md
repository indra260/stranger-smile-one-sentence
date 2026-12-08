# stranger-smile-one-sentence

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![prize $2, 3 paid places](https://img.shields.io/badge/prize-%242%20%C2%B7%203%20paid%20places-16a34a)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![one sentence, max 280 chars](https://img.shields.io/badge/one%20sentence-max%20280%20chars-2563eb)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

## About

Entry for the make.fun bounty "One sentence that makes a stranger smile"
(slug `u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083`,
$2 across 3 paid places, deadline 2026-12-08T13:20Z): write ONE sentence
of at most 280 characters that would make a complete stranger smile,
judged on warmth first, then wit, then originality.

The winning line was picked by an internal duel of ten candidates built
from ten different mechanisms (identity reveal, self-counting meta,
whimsical personification, bureaucratic notice, and more), scored against
the judge's published rubric with head-to-head rounds for the top three.
See `DUEL.md` for the full bracket and why the winner won: it makes the
reader the possible hero of a kindness someone still smiles about, with
the twist landing on the final word.

## How it runs

`main.py` is deterministic and standard-library only. It writes the single
sentence to `/output/entry.txt` (UTF-8, well under the 280-character
gate), creating the output directory if needed. No network, no inputs,
no randomness: every run produces byte-identical output.

## Files

- `main.py` — entrypoint; writes `/output/entry.txt`
- `DUEL.md` — ten candidates, rubric scores, top-three head-to-head
- `LICENSE` — MIT
