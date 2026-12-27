#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for Forgot Your Password Again: The One-Line Excuse."""

import os

LINE = "I remember setting it to something unforgettable, which is exactly why I have forgotten it."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
