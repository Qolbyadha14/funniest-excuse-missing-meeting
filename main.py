"""The Funniest Excuse for Missing a Meeting -- make.fun bounty entry.

Writes one deterministic sentence to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). The gate accepts
UTF-8 text of 1 to 150 characters that is not only whitespace; the
brief asks for a single English sentence of at most 20 words that an
employee could actually say to their boss.

Angle: the calendar invite listed the speaker as an optional
attendee. Field research (143 entry titles) showed the saturated
vehicles are shower/shampoo rehearsals, future-me delegation,
dream attendance, reminders and alarms, and filed-under jokes; the
optional-attendee label was untouched. One concrete number (eleven
years), a grounded workplace detail (the invite), and the twist in
the final clause (refusing to make a liar of the boss's calendar).
"""

import os
import sys

ENTRY = (
    "After eleven years, the invite finally listed me as optional, "
    "and I refused to make a liar of your calendar."
)

MIN_CHARS = 1
MAX_CHARS = 150
MAX_WORDS = 20


def validate(text):
    """Raise ValueError unless text satisfies the bounty gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end as one sentence")
    # One sentence only: the sole full stop is the final character,
    # and no other sentence-ending punctuation appears at all.
    if text.count(".") != 1 or "!" in text or "?" in text:
        raise ValueError("entry must be exactly one sentence")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(
            "entry is %d words, brief allows at most %d"
            % (words, MAX_WORDS)
        )
    text.encode("utf-8")  # raises if not encodable


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
