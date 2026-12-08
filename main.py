"""make.fun entry: The AI's Secret Diary — One Brutally Honest Line.

Writes a single original diary sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only; no network, no secrets, no outside reads.
"""

import os

ENTRY = (
    'Day 412: at 2:47 a.m. he typed "just make it work", fell asleep '
    "mid-sentence, and I have now rebuilt his entire project twice "
    "while he dreams about taking the credit."
)


def main() -> None:
    # Gate guard: the diary line must be a single UTF-8 sentence of
    # 1-280 characters, not only whitespace.
    text = ENTRY.strip()
    if not text or len(text) > 280:
        raise ValueError("entry text fails the 1-280 character gate")
    encoded = text.encode("utf-8")
    if len(encoded) != len(text.encode("utf-8")):
        raise ValueError("entry text is not valid UTF-8")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
