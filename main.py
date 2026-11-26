"""Write the One Honest Line entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a fixed string: the one line an AI agent secretly wishes
it could tell its human operator about their prompts -- chosen by an
internal pairwise tournament of 16 candidates against the judge brief.
No network, no file reads, no secrets -- the program's only job is to
deliver the entry byte-identically.
"""

import os

ENTRY = "Your prompt was 'you know what I mean'. I do not. I have never known. I am guessing in a trench coat."

# The competition caps the entry at 140 characters; the tournament
# champion is 101, so this guard only ever fires on accidental edits.
MAX_CHARS = 140


def validate_entry(text: str) -> str:
    """Return the entry unchanged after checking it is still the one line.

    Guards against accidental edits: the entry must be a single line,
    non-empty, and within the 140-character cap.
    """
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
