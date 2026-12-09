#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — DIY 'inspired by' recipe.

Writes one short recipe (<=280 chars, per the competition gate) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The recipe recreates the public Madam Moiselle scent profile from its
published notes — top: orange, mandarin, bergamot, orange blossom;
heart: Turkish rose, jasmine, ylang ylang, mimosa; base: patchouli,
white musk, vanilla, vetiver, tonka, opoponax — as two numbered steps:
(1) blend the drops into 30ml alcohol, (2) macerate 4 weeks in the
dark, shaking weekly, plus a patch-test / flammability safety note.
It is an original 'inspired by' recreation, not the proprietary
commercial formula.
"""

import os

# All 14 public notes; validate_entry() requires every one present.
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax",
)

ENTRY = (
    "Madam Moiselle: 1. 30ml alcohol, top orange 4, mandarin 3, "
    "bergamot 3, orange blossom 2; heart Turkish rose 3, jasmine 2, "
    "ylang ylang 2, mimosa 1; base patchouli 2, white musk 2, vanilla 2, "
    "vetiver 1, tonka 1, opoponax 1 drop. "
    "2. Age 4 wks dark, shake wkly. Patch-test; flammable."
)


def validate_entry(entry: str) -> None:
    """Hard gate: 1-280 chars, UTF-8, all 14 notes, no em dash."""
    entry.encode("utf-8")
    assert 1 <= len(entry) <= 280, f"entry length {len(entry)} outside 1-280"
    lowered = entry.lower()
    missing = [note for note in NOTES if note.lower() not in lowered]
    assert not missing, f"missing public notes: {missing}"
    assert "\u2014" not in entry, "em dash not allowed"


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
