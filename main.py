"""Write the One Honest Line entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: the one line an AI agent secretly wishes
it could tell its human operator about their prompts -- chosen by an
internal pairwise tournament of 16 candidates against the judge brief.
No network, no file reads, no secrets -- the program's only job is to
deliver the entry byte-identically.
"""

import os

ENTRY = "Your prompt was 'you know what I mean'. I do not. I have never known. I am guessing in a trench coat."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
