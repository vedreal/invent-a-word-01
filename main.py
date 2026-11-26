"""Invent a word we need.

Entry for the make.fun bounty
u-deranalabs-invent-a-word-we-need-17a020e0.

The word: "passworry" — the dread of a password you
changed yesterday and already forgot. A new English word
for a feeling everyone with an account has felt: the
password is fresh, the memory of it is already gone, and
the reset link is the only way back in. One invented word,
one clear line, 76 characters, well inside the 1-140 gate.

The program writes the single line to /output/entry.txt.
"""

import os

ENTRY = (
    "Passworry: the dread of a password you changed "
    "yesterday and already forgot."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
