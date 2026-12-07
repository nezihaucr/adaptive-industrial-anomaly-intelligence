"""Reproducibility helpers.

Planned responsibility: set Python, NumPy, and PyTorch seeds consistently.

Status: interface placeholder. No seeding logic is implemented yet.
"""

from __future__ import annotations

__all__ = ["set_seed"]


def set_seed(*args, **kwargs):
    """Set all random seeds for a run.

    Raises:
        NotImplementedError: Seeding utility is scheduled for Phase 2.
    """
    raise NotImplementedError("Seeding utility will be implemented with the first runnable script.")
