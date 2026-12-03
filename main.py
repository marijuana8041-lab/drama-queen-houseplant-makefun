"""Drama Queen Houseplant — the most dramatic line a neglected plant can say.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic: the same line every run.
The entry itself is a single fixed string, so the output never varies
between runs and always stays within the 140-character limit.
"""

import os

ENTRY = "You watered me LAST TUESDAY. Last Tuesday! I have been doing photosynthesis on sheer willpower and resentment ever since."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
