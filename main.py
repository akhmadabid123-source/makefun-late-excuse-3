"""Entry for the make.fun bounty 'The Funniest One-Line Excuse for Being Late'.

Writes one late excuse (1-140 characters) to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "Sorry I'm late — I carried Mrs. Alvarez's groceries up five flights, "
    "she paid me in homemade soup, and refusing soup felt illegal."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
