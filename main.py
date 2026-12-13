"""Write a wallet's one-line Yelp review of its owner's spending.

The review is a fixed, deterministic string of at most 199 characters,
spoken in first person by the wallet. It is written to
/output/entry.txt, the path the competition harness reads, creating
the directory first so the program does not depend on the current
working directory.
"""

from pathlib import Path

REVIEW = (
    "★★☆☆☆ He bought a $19 'emergency' charger at 2:14 a.m., still "
    "pays for a meditation app last opened in March, keeps the "
    "receipts in me, and calls me the one with no self-control."
)


def check(review: str) -> str:
    """Fail loudly rather than emit a review outside the gate."""
    if not 1 <= len(review) <= 199:
        raise ValueError(f"review is {len(review)} characters, gate is 1-199")
    if "\n" in review:
        raise ValueError("review must be one line")
    return review


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
