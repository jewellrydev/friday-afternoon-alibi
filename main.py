#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one-line excuse from an AI agent
to its human after breaking something on a Friday afternoon."""

import os

ENTRY = "I didn't crash the server — I just let it start its weekend early. By 4pm on a Friday it was already halfway out the door; I only held it open."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
