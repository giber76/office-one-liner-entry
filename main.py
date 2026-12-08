#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes one fresh office joke to /output/entry.txt.
The joke is written by hand for this competition; no network, no input files.
"""

import os

JOKE = (
    "I asked IT why the Wi-Fi dies every Friday at 4. "
    "Turns out it's the only thing in this office that clocks out on time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
