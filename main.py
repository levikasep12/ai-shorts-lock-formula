#!/usr/bin/env python3
"""Write the LOCK formula for AI Shorts to the grader output folder.

Deterministic: the same bytes on every run, from any working directory.
Standard library only; no network, no input files.
"""

import os
from pathlib import Path

FORMULA = """LOCK FORMULA - AI Shorts that hold to the last frame

L - LEAD WITH THE RESULT (0.0-1.5s): open on the finished payoff, full
screen, with the spoken hook "I did this in one try - watch the mistake
at second 17." No intro, no logo, no greeting.
O - ONE FACT PER BEAT (1.5-22s): stakes first (before/after split screen),
then three proof beats of at most 6 seconds each. Cut on motion, zoom in
10% per beat, and let each beat add exactly one new visual fact. Re-hook
at the halfway mark: "but the last step breaks it."
C - CAPTIONS THAT PULL (every second): 3-5 words per caption line, the
keyword in color, a fresh line every 0.8 seconds, captions kept inside
the middle safe zone so platform buttons never cover them, and wording
that paraphrases the speech instead of copying it word for word, so the
eye and ear get two different reasons to stay.
K - KEEP THE LOOP OPEN (22-30s): deliver the promised mistake or result,
then end on the same frame the video opened with, plus one pinned
question: "Part 2, or fix this first?" The replay feels like a
continuation, not a restart.

Retention locks: a pattern interrupt every 5 seconds, a visible progress
bar, silence never longer than 0.4 seconds, and the payoff withheld
until the final quarter. Measure it: at least 70% still watching at
second 3, at least 50% at the halfway re-hook, and comments answering
the pinned question within the first hour. If second 3 fails, rewrite
only the hook; if the halfway mark fails, move the payoff 3 seconds
later and add one proof beat.
"""

OUTPUT_NAME = "entry.txt"


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    text = FORMULA.strip()
    if len(text) < 200:
        raise ValueError("formula is too short to judge")
    for section in ("L - LEAD", "O - ONE FACT", "C - CAPTIONS", "K - KEEP"):
        if section not in text:
            raise ValueError(f"formula is missing its {section} section")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / OUTPUT_NAME).write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
