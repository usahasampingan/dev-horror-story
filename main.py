"""One-sentence dev horror story entry.

Writes a single-sentence developer horror story to /output/entry.txt.
"""

import os

STORY = (
    "Friday at 6 p.m. I deployed straight to production, ran rm -rf in the "
    "wrong folder, and watched our only database, with no backup and the "
    "admin password I committed to a public repo, vanish forever."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
