#!/usr/bin/env python3
"""Session-expired notice, rewritten to hurt.

The joke is a demotion: nearly an hour of real, unsaved work is
reclassified after the fact as a rehearsal, and the login screen
becomes an encore nobody asked for. The sting word is saved for
the very end, where a punchline belongs.
"""

from pathlib import Path

# One line, well under the 199-character cap. Economy is part of
# the brief, so the notice itself is compressed to two words and
# every remaining word is spent on the loss. No "please": after
# deleting someone's work, politeness would only soften the blow
# the joke is supposed to land.
NOTICE = (
    "Session expired: 47 minutes of unsaved work were just a rehearsal. "
    "Log in again and perform it all from memory."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199


def checked(line: str) -> str:
    """Return the line only if it obeys the one-line gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    return text


def main() -> None:
    text = checked(NOTICE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
