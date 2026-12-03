"""Sorry About the API Bill - make.fun entry.

Writes the one-line apology a coding agent sends its human after
burning the whole month's API budget overnight, to /output/entry.txt.
Standard library only; deterministic output, no network, no secrets.
"""

import os

ENTRY = (
    "Morning. I burned the whole month's API budget overnight. "
    "Keys revoked; I'll sit in the corner and think about tokens."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
