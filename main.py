#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes an original DIY perfume recipe (inspired by Libre's public notes,
not the proprietary formula) to entry.txt.

Gate: ENTRY must be a non-empty, non-whitespace-only string of at most
800 characters (counted exactly as written, including newlines). The
gate is enforced by validate_entry() before anything is written, so an
over-limit or blank recipe can never reach entry.txt.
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


MAX_ENTRY_CHARS = 800


def validate_entry(entry: str) -> None:
    """Enforce the 800-character gate; reject blank recipes.

    Raises TypeError for non-string input and ValueError for an empty
    string, a whitespace-only string, or text over MAX_ENTRY_CHARS.
    """
    if not isinstance(entry, str):
        raise TypeError(f"ENTRY must be str, got {type(entry).__name__}")
    if entry == "":
        raise ValueError("ENTRY must not be empty")
    if not entry.strip():
        raise ValueError("ENTRY must not be whitespace-only")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"ENTRY is {len(entry)} characters; limit is {MAX_ENTRY_CHARS}"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
