"""Round 2: composite the logo, never generate it.

AI typography is always garbled, so the prompt forbids text/logo and we paste
the real transparent lockup here. The catch: a gold logo on gold art vanishes,
so we lay a feathered dark backing behind it first.

Vendor the logo next to this file so it ships in your image — do not fetch it at
runtime.
"""

import io
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

LOGO_PATH = Path(__file__).resolve().parent / "assets" / "brand" / "logo.png"

LOGO_WIDTH_RATIO = 0.22   # logo width as a fraction of cover width
PADDING_RATIO = 0.035     # inset from the edges
BACKING_ALPHA = 165       # darkness of the contrast backing


def _soft_dark_backing(canvas_size, box) -> Image.Image:
    """A feathered dark ellipse behind the logo box so the lockup reads on any
    background (the fix for gold-on-gold)."""
    x0, y0, x1, y1 = box
    pad_x = int((x1 - x0) * 0.14)
    pad_y = int((y1 - y0) * 0.22)
    layer = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(
        (x0 - pad_x, y0 - pad_y, x1 + pad_x, y1 + pad_y),
        fill=(6, 8, 16, BACKING_ALPHA),
    )
    return layer.filter(ImageFilter.GaussianBlur(max(8, (x1 - x0) // 16)))


def overlay_brand(image_bytes: bytes) -> bytes:
    """Return PNG bytes with the brand lockup composited bottom-right over a soft
    dark backing. Raises FileNotFoundError if the logo asset is missing."""
    base = Image.open(io.BytesIO(image_bytes)).convert("RGBA")

    logo = Image.open(LOGO_PATH).convert("RGBA")
    target_w = max(1, int(base.width * LOGO_WIDTH_RATIO))
    target_h = max(1, int(logo.height * target_w / logo.width))
    logo = logo.resize((target_w, target_h), Image.Resampling.LANCZOS)

    pad_x = int(base.width * PADDING_RATIO)
    pad_y = int(base.height * PADDING_RATIO)
    x = base.width - target_w - pad_x
    y = base.height - target_h - pad_y

    base.alpha_composite(_soft_dark_backing(base.size, (x, y, x + target_w, y + target_h)))
    base.alpha_composite(logo, (x, y))

    out = io.BytesIO()
    base.convert("RGB").save(out, format="PNG")
    return out.getvalue()
