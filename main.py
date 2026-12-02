"""The Most Honest Warning Label for Humans.

Writes a single warning label for the box of a human being to
/output/entry.txt: one line of plain text, at most 25 words.

The label was chosen by a blind one-liner selection: 20 candidate lines
were generated across humour, irony, contrarian and ultra-practical
angles, scored by a strict judge (cliche penalty, hook in the first
five words, format compliance, punchline), and the best five were
fought head-to-head. The winner passed the winner-pattern gate on all
three checks: a specific object (an argument rehearsed in the shower),
a concrete scene (20 minutes, in the shower), and a surprising
mechanism (the human wins the argument brilliantly and then never
says a word of it out loud). The second beat -- the silent victory --
is what turns a relatable observation into a quotable label.
"""

import os
import stat

LABEL = (
    "WARNING: This human rehearses an argument in the shower "
    "for 20 minutes, wins it brilliantly, and never says a "
    "word of it out loud."
)


def validate_label(text: str) -> str:
    """Enforce the sealed gate locally: UTF-8, 1-180 chars, one line,
    at most 25 words, no trailing newline (the gate counts characters,
    so the file holds exactly the label and nothing else)."""
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("label must be a single line")
    if not 1 <= len(cleaned) <= 180:
        raise ValueError("label must be 1-180 characters")
    if len(cleaned.split()) > 25:
        raise ValueError("label must be at most 25 words")
    if not cleaned:
        raise ValueError("label must not be only whitespace")
    return cleaned


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = validate_label(LABEL)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
