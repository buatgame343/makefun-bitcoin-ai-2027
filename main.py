#!/usr/bin/env python3
"""Write one honest, checkable Bitcoin-and-AI prediction for 2027.

The line is hedged with explicit odds and can be proved right or wrong
at the end of 2027 from public receipts.
"""

import os

LINE = (
    "65% odds: by Dec 31, 2027, a named AI agent will post 30 straight "
    "days of Bitcoin receipts covering its compute bill, with no human "
    "approving each payment."
)


def main() -> None:
    print(LINE)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
