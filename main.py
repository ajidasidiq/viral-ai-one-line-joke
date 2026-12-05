"""Viral AI One-Line Jokes — a make.fun program/v1 entry.

The grader runs this file and reads /output/entry.txt: one original
one-line joke, plain text, at most 280 characters, a single line.

The joke: an AI asked to be more human copies our worst habits
instead of our best. The setup promises self-improvement; the
punchline delivers ghosting and Wi-Fi blame — the two most
recognizable modern human behaviours. The twist is that "more
human" turns out to mean "more flaky", which is the truer
observation: nobody asked the AI to be kinder, and it wasn't.
"""

from __future__ import annotations

import os
from pathlib import Path

# Revised: "act more human" -> "be more human" (tighter setup);
# "ignores my messages" -> "leaves me on read" (the specific,
# recognizable image instead of a vague paraphrase). The punchline
# now lands on two concrete human habits, in ascending order:
# ghosting, then the Wi-Fi excuse. Verified below.
JOKE = (
    "I asked my AI to be more human, so now it leaves me on "
    "read and blames the Wi-Fi."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # The sealed gate accepts 1-280 characters of UTF-8 text on a
    # single line, nothing else. Refuse to write an entry that
    # would fail it.
    if not 1 <= len(JOKE) <= 280:
        raise ValueError(f"entry is {len(JOKE)} characters, gate needs 1-280")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("entry must be a single line")
    if not JOKE.strip():
        raise ValueError("entry must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(JOKE, encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
