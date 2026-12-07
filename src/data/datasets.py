"""Dataset manifest parsing and sample access.

Planned responsibilities:
- parse normal-only training splits and labelled test splits;
- expose a uniform sample structure for MVTec AD, VisA, and MVTec AD 2;
- keep dataset-specific path conventions out of model and evaluation code.

Status: interface placeholder. No dataset parsing is implemented yet.
"""

from __future__ import annotations

__all__ = ["build_dataset"]


def build_dataset(*args, **kwargs):
    """Create a configured dataset object.

    Raises:
        NotImplementedError: Dataset loading is scheduled for Phase 1.
    """
    raise NotImplementedError(
        "Dataset loading will be implemented after dataset exploration is approved."
    )
