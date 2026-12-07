"""Anomaly detection metrics.

Planned metrics:
- image-level AUROC;
- pixel-level AUROC;
- AUPRO-compatible region-based evaluation;
- per-category and macro-averaged reporting.

Status: interface placeholder. No metric computation is implemented yet.
"""

from __future__ import annotations

__all__ = ["image_auroc", "pixel_auroc", "aupro_compatible"]


def image_auroc(*args, **kwargs):
    """Compute image-level AUROC.

    Raises:
        NotImplementedError: Metric implementation is scheduled for Phase 2.
    """
    raise NotImplementedError("Image AUROC will be implemented in Phase 2.")


def pixel_auroc(*args, **kwargs):
    """Compute pixel-level AUROC.

    Raises:
        NotImplementedError: Metric implementation is scheduled for Phase 2.
    """
    raise NotImplementedError("Pixel AUROC will be implemented in Phase 2.")


def aupro_compatible(*args, **kwargs):
    """Compute an AUPRO-compatible region score.

    Raises:
        NotImplementedError: Metric implementation is scheduled for Phase 2.
    """
    raise NotImplementedError("AUPRO-compatible scoring will be implemented in Phase 2.")
