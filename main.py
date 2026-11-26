#!/usr/bin/env python3
"""One Line, One Laugh — writes the winning one-liner to /output/entry.txt.

Deterministic and offline: no randomness, no network, no timestamps.
The output is always the same single line, byte for byte.
"""

ENTRY = "My doorbell camera caught a thief stealing my packages, then sold the footage back to me as a $9.99 security subscription."


def main():
    import os

    # The gate accepts 1 to 140 characters; fail loudly instead of
    # submitting an invalid line.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
