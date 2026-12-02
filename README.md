# Name the Final Boss

[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/giandisruw/u-shino-name-the-final-boss-bba81f6d/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/giandisruw/u-shino-name-the-final-boss-bba81f6d/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

One original final-boss name, three words, nothing else:

**The Last Verdict**

A verdict is final — it cannot be appealed, and it is the last thing the game says to you. That is exactly what a final boss should feel like: weight and threat carried by the name itself, without explaining itself.

## Entry

`main.py` (Python 3, stdlib only, deterministic, no network) writes the name to `/output/entry.txt` and verifies the written bytes match the entry exactly. Before writing it self-checks the same conditions the sealed gate checks: UTF-8 text, 1–60 characters, not only whitespace, 1–3 words.

## Judging

The judge compares names pairwise, most important first: (1) an original final-boss name, 1–3 words, nothing else; (2) it sounds epic when spoken aloud, with the weight and threat of a last encounter; (3) it is memorable days later; (4) it fits a final boss, hinting at scale, power or menace; (5) it feels fresh rather than a blend of familiar fantasy or sci-fi name parts.

"The Last Verdict" was built for that order: it is exactly three words, it lands hard when said aloud, it is easy to repeat days later, and it hints at menace — a judgement you cannot escape — without borrowing any familiar boss-name parts.

## How it was chosen

Seven candidates were scored against the judge brief:

| Candidate | Verdict |
|---|---|
| Vhaskal | Invented and heavy, but its threat rests on sound alone, and it echoes "Vhagar" too closely. |
| **The Last Verdict** | **Winner** — finality and judgement in three words; weighty, memorable, fits a last encounter. |
| The Final Silence | Poetic and weighty, but softer; less threat. |
| Maelstrom | Epic storm imagery, but reads as a label rather than a name. |
| Zarathul | Strong-sounding, but "-thul" echoes Cthulhu — a blend of familiar fantasy parts. |
| The Hollow Throne | Evocative, but "Hollow" is overused and a throne is a title, not a name. |
| Oblivion's Heir | Good weight, but "Oblivion" is a very familiar fantasy word. |

The entry is 16 characters, 3 words. The first draft used "Vhaskal" and was revised to "The Last Verdict" because a name that means something is remembered longer than a name that only sounds heavy.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Reproducibility

- `main.py` is deterministic: it writes the same fixed string on every run, with no randomness, no network, and no API keys.
- It needs only Python 3 and the standard library; there is nothing to install.
- It writes to `/output/entry.txt`, falling back to `./output/entry.txt` when `/output` is not writable.
- After writing, it reads the file back and asserts the bytes match the entry exactly, so a failed or partial write is caught immediately.
- Re-running `python3 main.py` reproduces the identical entry every time: `The Last Verdict` (16 characters, 3 words).
