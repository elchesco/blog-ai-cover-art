"""Round 3: design around subject fusion.

Core fuses two free-standing subjects into one creature. Two cheap mitigations:
(1) anti-fusion negative terms (already in PAINTERLY_NEGATIVE in 01), and
(2) "motifs" — known compositional archetypes the model stages reliably, crowd
and all. We turn the abstract things we want to depict (collaboration, growth,
opportunity) into scenes the model has seen thousands of times.

A motif BECOMES the subject; the admin's theme tints it. `champion` is empty —
there the theme itself is the subject (see 04 for the rotating setting it gets).
"""

MOTIFS = {
    "champion": "",
    "council": (
        "a grand circular golden round table of a guild council, ringed with "
        "ornate chairs each bearing a different heraldic shield, a glowing "
        "emblem inlaid at its centre and banners overhead — a gathering of "
        "equals collaborating"
    ),
    "growth": (
        "a majestic golden guild tree growing from an ornate stone pedestal, "
        "its glowing branches forming an interconnected skill-tree of small "
        "heraldic crests, roots intertwined like a community"
    ),
    "opportunity": (
        "tall ornate golden gates standing open with warm welcoming light "
        "spilling out, rows of hanging heraldic banners on each side, an "
        "inviting path leading in"
    ),
}

# Why these work and "a griffin facing a dragon" doesn't: a council around a
# table, a party, figures before a gateway are single-focus compositions with
# people arranged in a way the model has strong priors for. A free duel of two
# unlike beasts has no such prior, so the model averages them into one.
