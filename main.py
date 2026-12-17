#!/usr/bin/env python3
"""Group-chat ender: one message that settles a two-person argument.

The joke works by refusing to pick a side. Both arguers are declared
right, so the original dispute (where to eat) is replaced by a silly
contest neither can argue with: a pet-photo contest, loser pays.
That gives the chat a winner, a decision, and something fun to post
instead of another round of the same argument.

The brief caps the entry at 25 words on a single line, so the text
is normalised and validated before it is written to entry.txt in
$MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
from pathlib import Path

MAX_WORDS = 25

LINE = "Official ruling: you're both right, which is exactly why neither of you gets to choose the restaurant: pet-photo contest, loser pays."


def normalize(text: str) -> str:
    """Collapse whitespace runs so counts match what the judge sees."""
    return " ".join(text.split())


def word_count(text: str) -> int:
    """Count whitespace-separated words, the brief's unit of length."""
    return len(text.split())


def headroom_words(text: str) -> int:
    """Words to spare under the cap; negative means the brief is broken."""
    return MAX_WORDS - word_count(text)


def validate(text: str) -> str:
    """Enforce the brief: non-empty, one line, at most 25 words."""
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "must be one message"
    assert headroom_words(text) >= 0, (
        f"entry is {word_count(text)} words, cap is {MAX_WORDS}"
    )
    assert text.endswith("."), "ruling should end like a ruling"
    assert text == normalize(text), "entry must have single spaces only"
    return text


def write_entry(text: str) -> Path:
    """Write entry.txt and read it back to prove the bytes landed."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    assert path.read_text(encoding="utf-8") == text + "\n"
    return path


def main() -> None:
    text = validate(normalize(LINE))
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
