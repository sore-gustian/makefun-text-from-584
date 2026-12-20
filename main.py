"""Custody of the Blanket.

One line: the text an alarm clock sends after the fifth snooze. It
has stopped pleading and started reporting the situation.
"""

import os

ENTRY = (
    "Fifth snooze: your blanket has custody of you, the floor is "
    "freezing, and your 9 a.m. meeting just learned your name."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139, "the brief caps the text under 140 characters"
    assert "\n" not in ENTRY, "the text must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
