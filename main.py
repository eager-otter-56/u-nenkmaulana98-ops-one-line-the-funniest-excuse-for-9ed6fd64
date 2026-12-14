"""Tax Bracket, 9 A.M. — one-line excuse for being late.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output), as the program/v1 harness expects.
"""

import os

ENTRY = "The devil woke me up at 9:00 AM to discuss my tax bracket."


def main():
    # Gate self-check: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
