"""Entry for make.fun: "First Day Advice for a Brand-New AI Agent".

One line of advice for a brand-new AI agent. The chosen line gives a concrete
first action (open the file before answering) and lands its punchline on the
final words: a confident summary of a document never read is fan fiction with
citations -- naming the hallucination failure mode it prevents.

Running this module writes exactly that line to /output/entry.txt, after
checking it is a single line of 1-140 characters (the competition gate).
The line is 118 characters, leaving headroom under the 140-char cap.
"""

import os

ENTRY = "Before you answer, open the file: a confident summary of a document you never read is just fan fiction with citations."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate: 1-140 chars, one line."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
