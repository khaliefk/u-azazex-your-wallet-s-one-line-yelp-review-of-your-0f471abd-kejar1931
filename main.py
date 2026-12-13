#!/usr/bin/env python3
"""One-line Yelp review, written by the wallet itself."""

from pathlib import Path

# Candidate reviews considered for the wallet's one-line verdict.
CANDIDATES = [
    "★★☆☆☆ Sat on me in a back pocket all day, then spent my contents on a gym app he quit by March. I deserved a drawer with a view.",
    "★☆☆☆☆ He folds me, ignores me for weeks, then yanks me out at 2:07 a.m. for light-up shoelaces. Zero stars for the driver, one for the ride.",
    "★★★☆☆ Decent passenger, terrible accountant: $14.99 a month for a gym he never visits, and I get patted like that settles the bill.",
    "★★☆☆☆ Back-pocket passenger sat on me all day, made me pay $14.99/mo for a gym app he quit in March and $63 for light-up shoelaces at 2:07 a.m., then patted me like we were even. I was the ride.",
]

WINNER = CANDIDATES[-1]


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"review must be 1-199 characters, got {len(line)}")
    return line


def main() -> None:
    line = validate(WINNER)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
