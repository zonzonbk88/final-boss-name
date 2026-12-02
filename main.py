#!/usr/bin/env python3
"""Entry for 'Name the Final Boss' (u-shino-name-the-final-boss-bba81f6d).

Writes one original final-boss name to /output/entry.txt.
Gate: UTF-8 text, 1-60 characters, not only whitespace.
Judge wants one to three words and nothing else.
"""

import os

NAME = "The Last Autosave"

def main() -> None:
    # Self-check against the gate before writing: 1-60 chars, not blank.
    assert 1 <= len(NAME) <= 60, f"name is {len(NAME)} chars, gate is 1-60"
    assert NAME.strip(), "name must not be only whitespace"
    assert 1 <= len(NAME.split()) <= 3, "judge wants one to three words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)

if __name__ == "__main__":
    main()
