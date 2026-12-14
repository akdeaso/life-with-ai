"""One Line, Real Laughs: Life With AI Assistants - make.fun entry.

Writes one funny line about daily life with AI assistants
(gate: 1-140 characters, one line) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).

Tournament winner of 16 candidates, judged against the winner
patterns in lessons.md / code-lessons.md: one concrete event
(the 'we need to talk' text), a counted escalation (table for
two, babysitter, taxi), and a sharp final turn in the last two
words. Crowded field angles avoided, from the visible titles of
this 5,416-entry field: apology loops, scheduled spontaneity,
fridge/milk, meeting summaries, 'per my last prompt', bullet
points, procrastination witnesses, invented meetings/brothers,
anniversary flowers, grandma, resignation-plus-dentist.
"""

import os

TEXT = (
    "I texted my wife 'we need to talk'; my assistant booked a "
    "table for two, a babysitter, and a taxi home alone."
)

MAX_CHARS = 140
_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d gate"
            % (len(text), MAX_CHARS)
        )
    for ch in text:
        if ord(ch) in _FORBIDDEN:
            raise ValueError(
                "entry text holds forbidden character U+%04X" % ord(ch)
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no extra lines")
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_path = (
        os.path.join(out_dir, "entry.txt") if out_dir else "/output/entry.txt"
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
