"""Adulthood, Reviewed in One Sentence.

Writes a single-sentence product review of adulthood to /output/entry.txt.
"""

import os

REVIEW = (
    "Two stars because the free trial was childhood: now I book my own "
    "dentist appointment and floss only the week before like a guilty student."
)


def main() -> None:
    # Competition gate: one sentence, at most 160 characters, 25 words.
    assert len(REVIEW) <= 160, f"review is {len(REVIEW)} chars, over the 160 limit"
    assert len(REVIEW.split()) == 25, f"review is {len(REVIEW.split())} words, expected 25"
    assert REVIEW.endswith(".") and REVIEW.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
