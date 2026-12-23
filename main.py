"""One funny line: the New Year's resolution already broken, and how.

Three candidates were weighed for instant laugh, punchiness,
relatability and originality:
  1. Stop lying to myself; told the mirror "this year will be
     different" at 12:01 and we both laughed.
  2. Read the terms before clicking Agree; broke it at 12:03 and
     blamed the font for being emotionally unavailable.
  3. Stop doomscrolling in bed; used the phone flashlight to find
     the phone, which was in my hand, doomscrolling.

Candidate 1 wins: the laugh lands on the first read with no setup,
the turn is in the final word, everyone has made that exact
promise to a mirror, and it skips the diet/gym cliche entirely.
"""

import os

# The confession: resolution named, breach shown, punchline last.
LINE = (
    "My New Year's resolution was to stop lying to myself; at 12:01 "
    "I told the mirror, \"This year will be different,\" and we both laughed."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip(), "line must not be blank"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
