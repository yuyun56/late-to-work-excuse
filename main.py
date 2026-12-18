"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single-line entry (max 160 characters) to /output/entry.txt
and prints it.
"""

import os

ENTRY = (
    "My alarm quit, my coffee maker went on strike, and my cat held my "
    "shoes hostage for tuna, and negotiated better than my landlord."
)

MAX_CHARS = 160


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, max {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
