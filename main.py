#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — DIY 'inspired by' recipe.

Writes one short recipe (<=280 chars, per the competition gate) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The recipe recreates the public Madam Moiselle scent profile from its
published notes — top: orange, mandarin, bergamot, orange blossom;
heart: Turkish rose, jasmine, ylang ylang, mimosa; base: patchouli,
white musk, vanilla, vetiver, tonka, opoponax — with proportions,
maceration steps and safety notes. It is an original 'inspired by'
recreation, not the proprietary commercial formula.
"""

import os

ENTRY = (
    "Madam Moiselle: 30ml alcohol. "
    "Top orange 4, mandarin 3, bergamot 3, orange blossom 2; "
    "heart Turkish rose 3, jasmine 2, ylang ylang 2, mimosa 1; "
    "base patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, "
    "opoponax 1 drops. "
    "Rest 4 wks dark, shake weekly. Patch-test; flammable."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
