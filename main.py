"""Gravity Lesson, Attendance Mandatory.

One line: the text an alarm clock sends after the fifth snooze. The
cat is about to demonstrate physics on a mug, and the clock would
like the sleeper awake for the lesson.
"""

import os

ENTRY = (
    "Fifth snooze: the cat is giving your mug a gravity lesson and "
    "attendance is mandatory, so class is in session."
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
