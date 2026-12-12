#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Wallet the Day After Payday: One Honest Line.

Writes one honest line, in the wallet's own voice, to entry.txt.
"""

import os
from pathlib import Path

# Sharpened with timestamps: the whole salary arrives at 09:12 and is
# gone by midnight, which makes the wallet's fall feel timed, not vague.
LINE = (
    "09:12 yesterday: your whole salary. By midnight: Rp750.000 kos rent, a PLN token, "
    "ayam geprek for six ('my treat,' you hero) — now I guard one Rp2.000 coin like a family heirloom."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
