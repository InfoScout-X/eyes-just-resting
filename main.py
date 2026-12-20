"""Toddler's One-Line Negotiation.

Gate: /output/entry.txt, UTF-8, 1-120 characters, one line.
"""

import os

ENTRY = (
    "I not sleepy, my eyes are just resting, but if you read one more story "
    "I will pretend-sleep so good you can go."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
