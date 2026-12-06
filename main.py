#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single original one-sentence review of the Moon as a
restaurant (112 chars, within the 240-char gate) to /output/entry.txt.

Quality gate (see improvement-notes.md): specific number ($400) +
concrete Moon-only detail (moon dust, billed air); second twist acted
by a human (the waiter charges extra) per Lesson 70; the joke needs
the Moon-restaurant frame (billing for air only bites where there is
no air) per Lesson 96; the speaker loses visible money at the final
beat, an action with a consequence, per Lessons 114/120; one scene,
one beat, <=~120 chars per Lessons 59/61; the complaint targets what
the Moon restaurant itself controls per Lesson 92, and the reviewer
is the one who pays per Lesson 105.
"""

import os

REVIEW = (
    "One star: I paid $400 for a bowl of moon dust, and the waiter "
    "charged me extra for the air I breathed eating it."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 240, f"review is {len(REVIEW)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
