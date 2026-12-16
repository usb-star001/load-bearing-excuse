"""Load-Bearing Excuse: The One-Line Contest entry.

Writes the one-line excuse to /output/entry.txt, where the sealed
scorer gates it (UTF-8, 1-200 characters) before the pairwise judge
compares it against the rest of the field.
"""

import os

# The excuse: an agent's temporary hardcode that became physically
# load-bearing once its URLs were printed on shipped packaging.
# Removing it cannot be undone by a deploy — the boxes are already
# in customers' hands, and every one of them would 404.
LINE = (
    "I hardcoded the redirect table as a temporary fix, but 212 of "
    "its URLs are now printed on shipped packaging — delete it and "
    "every box 404s."
)


def main() -> None:
    # The sealed scorer gates the entry at 1-200 characters of UTF-8
    # text, not only white space. Fail loudly here rather than ship
    # a line the gate would refuse silently.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"line outside the 1-200 character gate: {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
