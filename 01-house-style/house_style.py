"""Round 1: a house style is a prompt wrapper + a negative prompt.

No fine-tune, no LoRA. For low-volume editorial art this is the entire
brand-consistency budget you need. Two styles shown — a flat editorial one and
a painterly one — to make the point that "style" is just a different wrapper.
"""

# The negative prompt does as much brand work as the positive one. `text, words`
# is the cheapest way to stop the model scrawling fake glyphs across the art.
FLAT_NEGATIVE = (
    "text, words, watermark, logo, signature, low quality, blurry, "
    "distorted, deformed, ugly, frame, border, brand logos"
)


def flat_cover_prompt(raw: str) -> str:
    return (
        "Wide editorial illustration for a community blog post. "
        f"Theme: {raw.strip()}. "
        "Modern flat-vector art style with subtle gradients, a warm "
        "purple and teal palette, optimistic mood. Abstract metaphor — "
        "no people in close-up, no readable text anywhere. "
        "Clean 16:9 hero composition."
    )


# A painterly second style. Note the EXTRA negative terms: text+logo are
# forbidden because we composite the real logo later (see 02), and the
# anti-fusion terms come from round 3 (see 03).
PAINTERLY_NEGATIVE = (
    "text, words, letters, watermark, signature, logo, brand logos, "
    "flat vector, cartoon, minimalist, pastel, washed-out, low quality, "
    "blurry, distorted, deformed, ugly, frame, border, modern UI, "
    "fused creature, merged animals, two-headed, hybrid, extra limbs, extra heads"
)
