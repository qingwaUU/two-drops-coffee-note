"""Two Drops Left: a passive-aggressive coffee machine note.

Writes one family-friendly line (at most 180 characters) to
/output/entry.txt for the make.fun workplace satire judge.
"""

import os

ENTRY = (
    "KPI update: two drops left, so 'coffee available' is technically "
    "green and spiritually red. Whoever gamed the metric, please refill."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
