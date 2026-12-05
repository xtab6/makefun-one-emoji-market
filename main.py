#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun program/v1 entry.

Writes exactly one emoji to /output/entry.txt: U+269B ATOM SYMBOL.

Why the atom: today (6 Dec 2026) the market did not fall on earnings, a
bank, or a hack — it fell on physics. The NSA quantum-cryptography warning
(2 Dec) put the cryptography under Bitcoin in doubt, BTC printed ~$41,666
— its lowest since February 2024 — $3.6B+ of positions were liquidated in
a day, and the Fear & Greed Index sat at 6/100. The atom is the cause of
the crash, not just its direction: the whole market got liquidated by a
physics press release.

Stdlib only. Deterministic: no network, no clock, no randomness.
"""
import os
import sys

EMOJI = "\u269b"  # ATOM SYMBOL
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> int:
    if len(EMOJI) != 1 or EMOJI.isspace():
        print("entry must be exactly one non-space character", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(OUT_PATH, 0o644)
    # Verify what landed: exactly the one emoji, readable by the grader.
    with open(OUT_PATH, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        print("entry.txt does not hold exactly the one emoji", file=sys.stderr)
        return 1
    if os.stat(OUT_PATH).st_mode & 0o777 != 0o644:
        print("entry.txt is not mode 0644", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
