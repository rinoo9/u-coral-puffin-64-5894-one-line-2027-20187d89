#!/usr/bin/env python3
"""One Line 2027 — round 3.

The entry: the quantum scare, deflated. For weeks the headlines said a
quantum computer would murder Bitcoin; the joke is that the machine is
still a lab experiment stuck in a fridge while the coin it was supposed
to kill quietly prints a new all-time high. Irony (the killer is
helpless) stacked with hyperbole (the victim thriving), punch word last.

This script writes that single line, exactly as-is, to
/output/entry.txt. No input, no network, no randomness — the same bytes
every time, using only the Python standard library. Verified locally:
161 characters, one line, no trailing newline.
"""
import os

LINE = (
    "By 2027 the quantum computer built to kill Bitcoin will still be "
    "stuck in a lab fridge, while the coin it was meant to murder "
    "quietly prints a new all-time high."
)


def write_entry():
    # Make sure the output folder exists, then write the line as UTF-8
    # with no trailing newline — the entry is the line, nothing more.
    destination_folder = "/output"
    os.makedirs(destination_folder, exist_ok=True)
    entry_path = os.path.join(destination_folder, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
