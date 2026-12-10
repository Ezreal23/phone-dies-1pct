#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line (max 140 characters) about the moment a phone hits 1%
and dies, to /output/entry.txt.

The joke: the phone dies mid-text while typing "almost home", so mum now
thinks the texter is either dead or ignoring her — and the punchline admits
both are plausible. The moment is instantly recognisable (the last percent,
the hurried goodbye text), the turn is self-deprecating rather than mocking,
and the line lands in one breath.

Deterministic: no input, no network, no randomness, no clock. The same bytes
come out on every run.
"""

import os

LINE = (
    "My phone died at 1% while I was typing 'almost home', so now my mom "
    "thinks I'm dead or ignoring her, and honestly, both are plausible."
)


def main() -> None:
    # Gate checks, mirroring the sealed scorer: UTF-8 text of 1 to 140 characters,
    # not only white space, a single line, plain ASCII, no links.
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-140")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    if not LINE.isascii():
        raise SystemExit("line must be plain ASCII English")
    if "http" in LINE or "://" in LINE:
        raise SystemExit("line must contain no links")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what was written is exactly the line plus one newline.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != (LINE + "\n").encode("utf-8"):
        raise SystemExit("written bytes do not match the line")


if __name__ == "__main__":
    main()
