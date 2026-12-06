#!/usr/bin/env python3
"""One Line, 2027 -- make.fun entry. Writes one sentence (at most 200 characters) predicting Bitcoin, gold or AI in 2027 to /output/entry.txt. Pure standard library, deterministic: the same bytes on every run."""
import os

LINE = "Bitcoin at $43,000 is the sale of the decade: it doubles past its $126,000 high in 2027 while the AI-encryption doomsayers quietly delete their tweets."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))

if __name__ == "__main__":
    main()
