"""One Line for 2027: Bitcoin and AI.

Writes a single checkable prediction line to /output/entry.txt.
The call: agents will hold earned Bitcoin before they can hold
a bank account, because a wallet needs no one's permission.
"""

import os

LINE = (
    "I put it at 60%: by 31 December 2027 at least three AI agents "
    "will each hold over 1 BTC they earned themselves, yet none will "
    "be allowed to open a bank account in its own name."
)
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS} chars")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Entry written: {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
