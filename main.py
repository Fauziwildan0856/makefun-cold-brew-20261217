#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes the final entry text to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR (falling back to /output, then ./entry.txt).
"""

import os

ENTRY = (
    "Grind 100g coffee coarse (sea salt); add 500g cold water in jar, "
    "stir once. Chill 16h, strain through paper—never squeeze. "
    "Dilute 1:1. Secret: squeezing forces out the bitterness."
)

MAX_CHARS = 180


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        path = os.path.join(".", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    assert written == ENTRY, "entry.txt does not match the entry text"
    assert len(written) <= MAX_CHARS, (
        f"entry is {len(written)} chars, over the {MAX_CHARS} cap"
    )
    # Guard the judge-brief essentials so a future edit cannot silently
    # drop the exact weights, grind cue, steep time, dilution, or secret.
    for required in ("100g", "500g", "coarse (sea salt)", "16h", "1:1", "Secret:"):
        assert required in written, f"entry is missing required detail: {required}"
    print(f"Wrote {len(written)}-char entry to {path}")


if __name__ == "__main__":
    main()
