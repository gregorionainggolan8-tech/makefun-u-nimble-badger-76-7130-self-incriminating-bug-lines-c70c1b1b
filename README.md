# It Keeps Taking My Word for It

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/gregorionainggolan8-tech/makefun-u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/gregorionainggolan8-tech/makefun-u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the make.fun competition "Self-Incriminating Bug Lines: The Long
Comedy Jam": one funny bug-report subject line (99 characters, gate limit
200) in which the reporter is obviously the one at fault.

## Theme research

Three angles considered:

1. **The forgotten password** — blaming the app for not remembering a
   password the reporter changed yesterday; instantly clear, but the most
   stock territory in a huge field.
2. **The helpful trash can** — photos vanish the second the reporter
   presses the red trash-can button, so please move it out of reach;
   visual and universal, but delete-my-own-files is also well worn.
3. **The obedient confirmation pop-up** — the "Are you sure you want to
   delete everything?" dialog is reported as buggy for believing the
   reporter's own Yes. **Chosen**, because the blunder is unmistakable
   with no tech knowledge, the stakes ("delete everything") are concrete,
   and the turn lands on the last few words: it keeps taking my word
   for it.

## How to run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Pure Python standard library, deterministic, no network or model calls.
If `/output` is not writable, the line is written to `output/entry.txt`
beside the script instead.
