#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes an original DIY perfume recipe (inspired by Libre's public notes,
not the proprietary formula) to entry.txt.
"""

import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired-by Libre (original, not the proprietary formula)
One small 10g bottle. All weights in grams; use a 0.01g scale.
Top: lavender oil 0.30g, mandarin oil 0.25g, blackcurrant fragrance oil 0.15g, petitgrain oil 0.20g
Heart: lavender oil 0.30g, orange blossom fragrance oil 0.35g, jasmine fragrance oil 0.25g
Base: musk fragrance oil 0.40g, vanilla fragrance oil 0.35g, cedar oil 0.20g, ambergris fragrance oil 0.15g
Solvent: perfumer's alcohol 7.10g
Method: 1) Add base, then heart, then top oils to a clean glass vial; swirl 30 seconds. 2) Add alcohol slowly, cap, shake gently 1 minute. 3) Macerate in a cool dark cupboard 7 days, shaking daily; rest 24h before use. Spray lightly.
Safety: patch-test on inner elbow for 24h; stop if irritation occurs."""


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be empty")
    if len(ENTRY) > 800:
        raise ValueError(f"ENTRY is {len(ENTRY)} characters; limit is 800")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
