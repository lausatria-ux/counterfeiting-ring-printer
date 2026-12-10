"""Printer Excuse Open entry: writes one excuse line to /output/entry.txt.

The line stays under the 160-character gate and lands in one breath:
a deadline-morning printer, a counted stack of page 2, and security
treating the whole thing as a counterfeiting ring.
"""

import os

# Concrete scene (8:58, deadline morning), specific number (47 copies
# of page 2), third-party adjudicator (security seizes the printer as
# a counterfeiting ring), irreversible consequence (the contract is
# evidence until Friday, so nobody can just reprint it).
SCENE = "At 8:58 the printer made 47 copies of page 2; "
CONSEQUENCE = (
    "security seized it as a counterfeiting ring, "
    "and my contract is evidence until Friday."
)
ENTRY = SCENE + CONSEQUENCE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
