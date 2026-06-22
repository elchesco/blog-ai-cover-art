"""Round 0 → 1: the orchestrator.

The bug was passing the admin's raw text straight to the model, so hand-typed
covers looked nothing like agent-authored ones. The fix is a SHARED prompt
wrapper, applied here regardless of who typed the prompt.

Generic, framework-agnostic. Wire `generate_cover` into your own handler.
"""

import base64
import json
import random

import boto3

MODEL_ID = "stability.stable-image-core-v1:1"
BEDROCK_REGION = "us-west-2"  # the model gates the region — not your app's region


def _passthrough_DONT(raw: str) -> dict:
    # The off-brand starting point. Keep as a tombstone, not as code you ship.
    return {"prompt": raw, "mode": "text-to-image"}


def generate_cover(styled_prompt: str, negative_prompt: str) -> bytes:
    """Call Bedrock and return raw PNG bytes. Raises on content-filter / empty
    response so the caller can map them to 422/502."""
    client = boto3.client("bedrock-runtime", region_name=BEDROCK_REGION)
    body = json.dumps(
        {
            "prompt": styled_prompt,
            "negative_prompt": negative_prompt,
            "mode": "text-to-image",
            "output_format": "png",
            "aspect_ratio": "16:9",
            "seed": random.randint(0, 4294967295),
        }
    )
    resp = client.invoke_model(
        modelId=MODEL_ID,
        body=body,
        accept="application/json",
        contentType="application/json",
    )
    result = json.loads(resp["body"].read())

    reasons = result.get("finish_reasons", [])
    if any(r and "filter" in r.lower() for r in reasons):
        raise ValueError("blocked by content filter")
    images = result.get("images")
    if not images:
        raise RuntimeError(f"no image in response: {reasons}")
    return base64.b64decode(images[0])
