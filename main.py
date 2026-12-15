"""One-line excuse for running late today."""

import os

ENTRY = (
    "I put both shoes on at 6:40, sat down by the front door to tie one lace, "
    "and woke up 23 minutes later still holding it like evidence."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    if not text.strip(". "):
        raise ValueError("entry must not be only whitespace")

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(text)


if __name__ == "__main__":
    main()
