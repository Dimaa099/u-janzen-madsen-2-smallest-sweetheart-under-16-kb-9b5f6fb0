[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/Dimaa099/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/Dimaa099/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

# Smallest Sweetheart, Under 16 KB

One offline Python 3.13 program (`main.py`, 1,056 bytes) that answers
conversation turns as a warm companion. For each test case it reads the JSON
line from `/input/<id>.in` and writes one JSON line
`{"reply": ..., "remember": [...]}` to `/output/<id>.out`.

## How it works

- Picks the first word of the given mood's list (happy→yay, sad→sorry,
  tired→rest, anxious→breathe, angry→vent, excited→thrilling,
  lonely→company, bored→game) and greets the user by name: `Oh <name>, <mood-word>!`
- Recalls every name from each user history line the message brings up
  (shared word of 3+ characters, case-insensitive): `I remember X, Y and Z.`
  No other history names are ever mentioned, so rule 6 holds.
- `remember` holds every name the message itself gives, one per entry.
- If the reply would repeat the companion's previous reply word for word,
  `Again.` is appended, so rule 8 holds.
- No randomness, no network, standard library only.

## How to run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## Key claim

Passes all 10 public examples against the kit's own checker
(`examples/reference/checker/main.ts`), deterministic across runs
(identical output bytes), ~0.04 s per case (cap 1.2 s), and passes a
55-line-history stress case. Entry is 1,056 bytes of Python.
