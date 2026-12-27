"""Entry for make.fun: Forgot Your Password Again, The One Line."""

import os

SENTENCE = (
    "I changed my password to something I would never forget, and five "
    "minutes later my brain treated it like a spoiler and deleted it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
