#!/usr/bin/env python3
"""Entry program for make.fun bounty: The Product Photo Prompt Formula.

Writes the final entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
then reads it back and verifies it before exiting 0.
Stdlib only.
"""

import os
import sys
from pathlib import Path

ENTRY = """FORMULA: "Studio e-commerce photo of [PRODUCT: material, colour, finish, size], centred on [SURFACE: matte-white sweep], [BACKGROUND: pure white, no props], [LIGHT: softbox 45° left, bounce card right, soft shadow under base], [ANGLE: eye-level three-quarter, fills 85% of frame], [LENS: 85mm, f/8, label tack-sharp], [STYLE: catalogue realism, true colour]; no hands, no text, square crop."
EXAMPLE: "Studio e-commerce photo of a matte sage ceramic mug, 350ml, centred on a matte-white sweep, pure white background, no props, softbox 45° left, bounce card right, soft shadow under base, eye-level three-quarter, fills 85% of frame, 85mm, f/8, handle tack-sharp, catalogue realism, true sage colour; no hands, no text, square crop." Swap PRODUCT; pale product, grey SURFACE."""

REQUIRED_SLOTS = [
    "[PRODUCT",
    "[SURFACE",
    "[BACKGROUND",
    "[LIGHT",
    "[ANGLE",
    "[LENS",
    "[STYLE",
]


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    # Read-back verification: the file on disk must be exactly the entry.
    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the intended entry"

    char_count = len(written)
    assert 1 <= char_count <= 780, f"entry length {char_count} outside 1-780"

    word_count = len(written.split())
    assert word_count < 120, f"entry has {word_count} words, must be < 120"

    for slot in REQUIRED_SLOTS:
        assert slot in written, f"missing slot {slot}"

    assert "ceramic mug" in written, "example must mention the ceramic mug"

    # Slots must appear in formula order, and the example must mirror the
    # locked photographic values so the two lines can never drift apart.
    positions = [written.index(slot) for slot in REQUIRED_SLOTS]
    assert positions == sorted(positions), "slots out of order in formula"
    example_line = written.splitlines()[1]
    for mirrored in ("softbox 45° left", "85% of frame", "85mm", "f/8"):
        assert mirrored in example_line, f"example missing mirrored {mirrored}"

    print(f"OK: {entry_path} ({char_count} chars, {word_count} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
