#!/usr/bin/env python3
"""Name the Final Boss - entry writer.

Writes one original final-boss name (1-3 words) to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no API keys.

Candidate scoring against the judge brief (originality, epic sound when
spoken aloud, memorability, fit for a last encounter, freshness):

1. "Vhaskal" - invented single word, guttural and heavy; very original,
   but carries no meaning, so its threat rests on sound alone.
2. "The Last Verdict" - finality and judgement in three words; weighty,
   memorable, and it fits a last encounter without explaining itself.
3. "The Final Silence" - poetic and weighty, but softer; less threat.
4. "Maelstrom" - a real word, epic storm imagery, but reads as a label
   rather than a name and is a familiar fantasy word.
5. "Zarathul" - invented and strong-sounding, but "-thul" echoes
   Cthulhu, so it feels like a blend of familiar fantasy parts.
6. "The Hollow Throne" - evocative, yet "Hollow" is overused and a
   throne is a title, not a name.
7. "Oblivion's Heir" - good weight, but "Oblivion" is a very familiar
   fantasy word and drags the freshness score down.

The winner is candidate 2, "The Last Verdict": it scores highest on
epic sound, memorability and final-encounter fit, and stays fresh
because no familiar boss-name parts are blended into it.

Revision: the first draft used "Vhaskal", an invented word whose threat
rested on sound alone and which echoes "Vhagar" too closely. "The Last
Verdict" keeps the same weight but adds meaning a player remembers:
a verdict is final, it cannot be appealed, and it is the last thing
the game says to you - exactly what a final boss should feel like.
"""

import os

ENTRY = "The Last Verdict"


def main():
    # Gate self-check: UTF-8 text, 1-60 characters, not only whitespace,
    # and 1-3 words - the same conditions the sealed scorer checks.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 60, "entry must be 1-60 characters"
    assert 1 <= len(ENTRY.split()) <= 3, "entry must be 1-3 words"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)

    with open(out_path, "rb") as f:
        written = f.read()
    assert written == data, "written bytes do not match entry"
    print("Wrote %d bytes to %s: %s" % (len(data), out_path, ENTRY))


if __name__ == "__main__":
    main()
