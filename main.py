"""One Line, 2027 -- make.fun entry.

Writes a single bold sentence predicting Bitcoin in 2027 to
/output/entry.txt. Standard library only; the same bytes on every run.
"""

import os

SENTENCE = (
    "Bitcoin at $43,000 is the sale of the decade: it doubles past "
    "its $126,000 high in 2027 while the AI-encryption doomsayers "
    "quietly delete their tweets."
)

MAX_CHARS = 200
DEST_DIR = "/output"
DEST_FILE = os.path.join(DEST_DIR, "entry.txt")


def check_sentence(text):
    """Refuse anything that is not exactly one short line."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))


def confirm_written(path, expected):
    """Read the file back and make sure it holds exactly the entry."""
    with open(path, "r", encoding="utf-8") as handle:
        stored = handle.read()
    if stored != expected + "\n":
        raise ValueError("written file does not match the entry line")
    return len(expected)


def main():
    check_sentence(SENTENCE)
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST_FILE, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    confirmed = confirm_written(DEST_FILE, SENTENCE)
    print("wrote %d characters to %s" % (confirmed, DEST_FILE))


if __name__ == "__main__":
    main()
