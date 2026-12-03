#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entry generator.

Writes the duel-winning forecast text to entry.txt in OUTPUT_DIR.
Deterministic, Python standard library only, no network access.
"""

import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class EntryConfig:
    """All entry parameters in one place: text, length limits, output name."""

    text: str
    min_length: int = 1
    max_length: int = 280
    filename: str = "entry.txt"

    def validate(self):
        """Check the entry text fits the competition's 1-280 character rule."""
        length = len(self.text)
        if not self.min_length <= length <= self.max_length:
            raise ValueError(
                f"entry text is {length} characters, "
                f"must be {self.min_length}-{self.max_length}"
            )
        return length


ENTRY = EntryConfig(
    text=(
        "$51,400: Dip buyers step in above the $50,914 pivot and short covering "
        "pushes price to $51,400; the rally fades into thin weekend liquidity. "
        "Invalid below $50,084."
    )
)


def write_entry(config, output_dir):
    """Validate the text, then write it exactly to entry.txt."""
    length = config.validate()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, config.filename)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(config.text)
    return path, length


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path, length = write_entry(ENTRY, output_dir)
    print(f"wrote {path} ({length} characters)")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
