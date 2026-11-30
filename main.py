"""Fortune in One Breath — a one-sentence fortune for a person living in 2026.

Writes the fortune to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt),
with no trailing newline, and prints it to stdout.
"""

import os

FORTUNE = "The algorithm knows your past; only you get to choose your future."
# One sentence, 66 characters: inside the gate of 1 to 80 characters.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)
    print(FORTUNE)


if __name__ == "__main__":
    main()
