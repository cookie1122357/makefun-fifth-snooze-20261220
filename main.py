"""Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Final (v2): replaced the off-topic radiator draft with the clock's own
voice — blanket, meeting, done negotiating. 128 of under 140 characters.
"""

import os

TEXT = (
    "Fifth snooze. It's your alarm clock: the blanket is on the floor, "
    "your meeting starts in four minutes, and I'm done negotiating."
)

LIMIT = 139


def check(text):
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
