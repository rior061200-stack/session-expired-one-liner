#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single short line to /output/entry.txt: the
"your session has expired, please log in again" notice, rewritten
to be as funny and as painful as possible.

Chosen line (judged against the judge brief: comic timing first,
then originality, economy of words):

  V1 (chosen): concrete scene (2:47 a.m., one word before the end
  of a 3,000-word essay) + one object (the login screen) + twist
  in the last clause (the system kept the wrong thing).
  V2 (rejected): "...saved your place at the login screen" — the
  twist is weaker than V1's, and "job application" is less
  universal than an essay at 2:47 a.m.
  V3 (rejected): three-part list dilutes the punch; "the timer
  starts again" is vague and lands soft.
"""

import os

LINE = (
    "Your session expired at 2:47 a.m., one word before the end of "
    "your 3,000-word essay \u2014 don't worry, I kept the login screen "
    "exactly as you left it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
