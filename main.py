#!/usr/bin/env python3
"""Write one excuse for replying "k" to /output/entry.txt.

The excuse is specific and vivid: a heartfelt three-paragraph message
read at 3 a.m. with one eye open, where the other eye answers before
conscience can object. The punchline lands on the final word.
"""

import os

EXCUSE = (
    "Sorry, I read your three paragraphs at 3 a.m. with one eye open, "
    "and the other eye voted k before my conscience could filibuster."
)


def main():
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"
    assert "\n" not in text, "entry must stay on one line"
    assert text.strip(), "entry must not be only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
