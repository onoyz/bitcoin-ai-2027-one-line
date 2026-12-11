"""One Line for 2027: Bitcoin and AI — a checkable prediction, one line."""

import os

LINE = 'I put it at 60%: by 31 December 2027 at least three AI agents will each hold over 1 BTC they earned themselves, yet none will be allowed to open a bank account in its own name.'

def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
