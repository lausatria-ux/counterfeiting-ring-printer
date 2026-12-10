"""Printer Excuse Open entry: writes one excuse line to /output/entry.txt."""

import os

# Concrete scene (8:58, deadline morning), specific number (47 copies
# of page 2), third-party adjudicator (security seizes the printer as
# a counterfeiting ring), irreversible consequence (the contract is
# evidence until Friday, so nobody can just reprint it).
ENTRY = (
    "At 8:58 the printer made 47 copies of page 2; security seized "
    "it as a counterfeiting ring, and my contract is evidence until Friday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
