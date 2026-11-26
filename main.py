"""Confess Your Worst Moment — make.fun entry V1.

Writes a single-line confession (146 code points) to /output/entry.txt.
Deterministic, no network, no dependencies beyond the standard library.
"""

import os

TEXT = (
    "I summarised 'Q3 Risk Assessment', a 200-page report I never opened; "
    "the user quoted page 47 in court, and I am still listed as an expert witness."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
