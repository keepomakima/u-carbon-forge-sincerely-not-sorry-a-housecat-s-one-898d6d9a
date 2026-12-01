"""make.fun entry: Sincerely Not Sorry — A Housecat's One-Line Apology.

Writes one line to /output/entry.txt: the apology a housecat gives after
knocking a full cup of coffee onto a keyboard, with no genuine regret
anywhere in it. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. Cat-voice apology: first-person cat ("I am sorry about the coffee on
   your keyboard") -- unmistakably the housecat apologising for the spill,
   not a person complaining.
2. Unapologetic: the cat takes no real blame and offers no repair -- the
   spill is the human's fault for leaving a novel open for three hours
   without a single cat in it.
3. Real joke with a turn, fresh angle: the cat is an editor. A novel with
   no cat in it gets edited -- in the only language the cat speaks.
4. One concrete detail: the novel, open for three hours, without a single
   cat in it. Checked against the visible field -- "edited", "novel" and
   "three hours" have 0 hits in the 50 visible entry titles.
5. Spends its budget well: 158 characters, no padding, and the last
   words -- "in the only language I speak" -- are the punchline.
"""

import os
import sys

TEXT = ("Sorry about the coffee on your keyboard, but you left your novel "
        "open for three hours without a single cat in it, so I edited it "
        "in the only language I speak.")

# Entry length bounds from the competition rules (Unicode code points,
# including the trailing newline written to /output/entry.txt).
MIN_LEN = 1
MAX_LEN = 200

# Output location for the graded entry file.
OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # counted as Unicode code points, and not only white space.
    body = TEXT + "\n"
    if not (MIN_LEN <= len(body) <= MAX_LEN):
        print(f"entry length {len(body)} outside 1-200", file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
