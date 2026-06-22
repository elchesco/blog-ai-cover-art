"""Round 6: a second style for free, reusing 04's machinery.

A gamified platform (roles, levels, quests) gives a natural lens: learning =
quests, roles = classes, growth = levelling up, community = the party. Same
palette/composition rotation as the epic style, just RPG scenes and an RPG/
video-game key-art treatment. We add a style; we don't replace the working one.
"""

import random

from epic_prompt import COMPOSITIONS, PALETTES  # reuse the rotation axes
from motifs import MOTIFS

RPG_SCENES = (
    "at a glowing quest board hung with scrolls and an unfurled campaign map",
    "with a party of diverse adventurer classes — a knight, a mage, a rogue and "
    "a healer — gathered for a quest",
    "before a great branching skill-tree of glowing light",
    "amid radiant level-up runes and rising motes of light",
    "poring over a campaign map by candlelight in the guild hall",
    "in a torch-lit dungeon with a chest of glowing loot nearby",
    "setting out on a quest along a winding mountain path",
    "earning a new rank before the guild masters",
)


def rpg_cover_prompt(raw, motif="champion", composition=None, palette=None, scene=None):
    motif_scene = MOTIFS.get(motif, "")
    if motif_scene:
        subject = f"{motif_scene}, evoking {raw.strip()}"
    else:
        sc = scene or random.choice(RPG_SCENES)
        subject = f"{raw.strip()}, as a scene from an epic fantasy RPG campaign — {sc}"
    comp = composition or random.choice(COMPOSITIONS)
    pal = palette or random.choice(PALETTES)
    return (
        f"{subject}. {comp}. "
        "Rendered as painterly fantasy RPG video-game key-art / cover-art style, "
        "cinematic dramatic lighting with high-contrast chiaroscuro, a rich "
        f"{pal} palette over a moody atmospheric background, glowing quest "
        "markers and arcane runes, embers and soft volumetric haze. No readable "
        "text anywhere. 16:9 hero composition."
    )
