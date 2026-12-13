"""A wallet reviews its owner's spending, Yelp-style, in one line.

Bounty limit: 199 characters. The joke is the gap between the owner's
saving speech and the scene only the wallet can report: it is already
open, card halfway out, before the speech even ends at the checkout.
"""

from pathlib import Path

# One star up front for Yelp energy; the withheld detail is physical,
# not financial -- an open wallet and a card already halfway out.
REVIEW = "1 star: He delivers his 'we're saving this month' speech with me already open and his card halfway out at the checkout."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Print the review and save it as the single entry line."""
    assert 1 <= len(REVIEW) <= 199, f"review length {len(REVIEW)} out of range"
    assert "\n" not in REVIEW, "review must be exactly one line"
    print(REVIEW)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
