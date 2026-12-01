#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry program.

Writes a single-line, under-160-character 1-star review of Planet Earth
to /output/entry.txt, the way the grader expects it.
"""
import os

REVIEW = (
    "One star. The owners flooded the basement, set the attic on fire, "
    "and still charged the tenants extra for the view."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = REVIEW.strip()
    assert 1 <= len(text) < 160, f"review must be 1-159 chars, got {len(text)}"
    assert "\n" not in text, "review must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
