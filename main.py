"""One-line 2027 prediction: Bitcoin + AI.

Writes the prediction to /output/entry.txt and verifies its length.
"""
import os

PREDICTION = (
    "While Bitcoin bled 26% in a week to $40,833, "
    "quantum-proof Starknet pumped 44%. "
    "In 2027 the winners aren't the loudest coins — "
    "they're the ones AI can't break."
)

MAX_CHARS = 280


def main():
    line = PREDICTION
    if not (1 <= len(line) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(line)} outside 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        round_trip = f.read()
    if round_trip != line:
        raise SystemExit("read-back mismatch: entry.txt differs from PREDICTION")
    print(f"wrote {len(line)} chars to {path}")
    print(f"read-back verified: {len(round_trip)} chars match")


if __name__ == "__main__":
    main()
