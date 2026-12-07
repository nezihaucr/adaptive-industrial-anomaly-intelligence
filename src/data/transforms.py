"""Image preprocessing and augmentation policies.

Planned responsibilities:
- resize/normalize inputs consistently for DINOv2-based baselines;
- keep train and evaluation transforms explicit and reproducible;
- record the exact transform version used by each experiment.

Status: interface placeholder. No transforms are implemented yet.
"""

from __future__ import annotations

__all__ = ["build_transforms"]


def build_transforms(*args, **kwargs):
    """Create train/evaluation transforms from configuration.

    Raises:
        NotImplementedError: Transform policy is scheduled for Phase 1/2.
    """
    raise NotImplementedError(
        "Transform construction will be implemented with the first baseline."
    )
