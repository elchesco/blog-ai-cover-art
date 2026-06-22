# Code companion — AI cover art on a budget model


Each folder maps to one round of the post:

```
00-passthrough/    the off-brand starting point (raw prompt) → the shared wrapper
01-house-style/    a house style = positive wrapper + negative prompt
02-brand-overlay/  Pillow logo compositor with a feathered contrast backing
03-anti-fusion/    negative terms + known-archetype "motifs" Core stages reliably
04-variety/        theme-leads rebalance + palette × composition × setting rotation
05-rpg-style/      the same machinery, reframed as an RPG campaign
```

## Suggested reading order

1. `00-passthrough/` — the bug and the shape of the fix.
2. `01` → `04` in order — the narrative.
3. `05-rpg-style/` — a second style for free, reusing `04`.

## Notes

- All prompt builders are pure functions: `(theme, *random axes) -> str`. That's
  what makes the variety testable — assert the theme leads and an axis was
  injected, no network call.
- `02-brand-overlay/` is the only stateful piece (it reads a logo file). Keep the
  logo vendored next to the code so it ships in the image; don't fetch it at
  runtime.
- The `_soft_dark_ellipse` backing in `02` is what makes a gold logo legible on
  gold art. Without it the lockup vanishes — that was a real round, not a
  flourish.

## Pinned facts used in the post

| Thing | Value |
| --- | --- |
| Model id | `stability.stable-image-core-v1:1` |
| Bedrock region | `us-west-2` (model availability is per-region) |
| Output | base64 PNG, 2016×1152, ~3.5 MB |
| Stored as | WebP, 1200×630 |
| Unit price (list, at time of writing) | ~$0.04 / image |
| Variety space (epic) | 10 settings × 7 palettes × 8 compositions ≈ 560 |
| IAM | `bedrock:InvokeModel` on the foundation-model ARN (wildcard ok) |

> Prices and region availability drift — verify against the current Bedrock
> pricing and model-support pages before quoting them.
