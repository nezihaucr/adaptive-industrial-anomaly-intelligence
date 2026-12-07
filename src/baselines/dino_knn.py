"""Frozen DINOv2 + normal memory bank + kNN baseline.

Planned design (not yet implemented):
1. extract patch embeddings from normal training images with a frozen DINOv2 backbone;
2. store embeddings in a memory bank;
3. score test patches by distance to their nearest normal embeddings;
4. aggregate patch scores into image-level scores.

Status: placeholder only. No model, backbone, or training code is implemented here yet.
"""

from __future__ import annotations

__all__ = ["build_baseline"]


def build_baseline(*args, **kwargs):
    """Construct the DINOv2/kNN baseline.

    Raises:
        NotImplementedError: Baseline implementation is scheduled for Phase 2.
    """
    raise NotImplementedError(
        "Baseline implementation is intentionally deferred until Phase 2."
    )
