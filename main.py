"""Write a one-sentence developer horror story to /output/entry.txt."""

import os

STORY = (
    "On Friday night I deleted the production database, smiled at the "
    "backup's green checkmark, and watched the restore open to eleven "
    "months of perfectly preserved emptiness."
)


def main() -> None:
    assert 1 <= len(STORY) <= 200, len(STORY)
    assert STORY.endswith(".") and STORY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(STORY + "\n")
    # Read back and verify exactly what the grader will see.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == STORY
    assert 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
