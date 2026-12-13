"""A wallet files its one-star complaint about its owner.

Every month begins with a solemn savings speech, and every month
ends the same way: me already open, his card sliding halfway out
while the checkout queue watches. I have seen this film before.
"""

from pathlib import Path

# The whole review lives in one breath: rating first, verdict last.
REVIEW = (
    "1 star: He delivers his 'we're saving this month' speech with me "
    "already open and his card halfway out at the checkout."
)

# The judges read exactly this file, so the path is not negotiable.
OUT = Path("/output/entry.txt")


def main() -> None:
    # One line only: a second line would break the format outright.
    assert "\n" not in REVIEW, "the review must stay on a single line"
    # The bounty caps entries at 199 characters; ours lands well inside.
    assert 1 <= len(REVIEW) <= 199, f"review is {len(REVIEW)} chars, cap is 199"

    # Show the line so a human running this sees what was filed.
    print(REVIEW)

    # Create the output folder if the runner has not prepared it.
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # A trailing newline keeps the file friendly to plain text tools.
    OUT.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
