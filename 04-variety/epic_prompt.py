"""Rounds 4–6: engineer variety, because the seed won't.

The bug: a heavy fixed style scaffold made every theme render the same image.
Three fixes, each a rotating axis chosen server-side per call:

  4a. Lead with the THEME; demote the style to a treatment.
  4b. Rotate the PALETTE (gold stays the brand through-line).
  4c. Rotate the SETTING (the strongest lever between near-synonymous themes).

Variety becomes a parameter space you own: 10 × 7 × 8 ≈ 560 framings before the
seed even enters. The function is pure and the random axes are injectable, so
it's testable without a network call.
"""

import random

from motifs import MOTIFS  # from 03-anti-fusion

COMPOSITIONS = (
    "Wide cinematic establishing shot",
    "Dramatic low-angle hero shot",
    "Atmospheric scene with deep volumetric haze",
    "Dynamic diagonal composition",
    "Symmetrical centered composition",
    "Moody close-up with shallow depth of field",
    "Extreme wide shot with the subject small in a vast scene",
    "High bird's-eye overhead view",
)

# Every palette names gold, so the brand stays coherent while colour/mood vary.
PALETTES = (
    "warm gold and amber tones",
    "deep teal and gold tones",
    "ember orange with gold highlights",
    "cold steel-blue with warm gold accents",
    "twilight violet with gold tones",
    "misty emerald and gold tones",
    "crimson and gold tones",
)

# Only the champion path uses these — motifs carry their own scene.
SETTINGS = (
    "set in a grand torch-lit guild hall",
    "set in an ancient library of glowing tomes",
    "set in a sparks-flying forge",
    "set on a windswept mountain peak at dawn",
    "set under a vast starlit observatory dome",
    "set in a misty enchanted forest clearing",
    "set in a bustling fantasy marketplace",
    "set on the ramparts of a high castle",
    "set in a cavern of glowing crystals",
    "set in a candle-lit hall of relics",
)


def epic_cover_prompt(raw, motif="champion", composition=None, palette=None, setting=None):
    scene = MOTIFS.get(motif, "")
    if scene:
        subject = f"{scene}, evoking {raw.strip()}"          # motif is the subject
    else:
        place = setting or random.choice(SETTINGS)
        subject = f"{raw.strip()}, {place}"                  # theme leads, in a setting
    comp = composition or random.choice(COMPOSITIONS)
    pal = palette or random.choice(PALETTES)
    return (
        f"{subject}. {comp}. "
        "Rendered as a painterly fantasy illustration in collectible-card-game "
        "key-art style, cinematic dramatic lighting with high-contrast "
        f"chiaroscuro, a rich {pal} palette over a moody atmospheric background, "
        "embers and soft volumetric haze. Subtle medieval-guild and circuit-tech "
        "motifs in the details. No readable text anywhere. 16:9 hero composition."
    )
