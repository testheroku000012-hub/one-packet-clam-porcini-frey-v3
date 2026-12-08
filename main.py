#!/usr/bin/env python3
"""Write the One Packet entry sentence to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Stir 70–130% of a clam, porcini and yuzu dashi sachet into the noodles "
    "in 240–360 ml hot water; gold broth tastes briny, woodsy and "
    "citrus-bright, like a seaside-forest simmer."
)


MAX_CHARS = 180


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
