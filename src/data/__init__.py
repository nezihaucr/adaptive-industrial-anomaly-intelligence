"""Dataset interfaces for MVTec AD, VisA, and MVTec AD 2.

Status: Phase 1 inspection utilities are available. Model/data loaders remain unimplemented.
"""

from .inspection import (
    GOOD,
    IMAGE_EXTENSIONS,
    OPTIONAL_PACKAGES,
    CategoryLayout,
    build_manifest,
    count_all_categories,
    count_category,
    discover_categories,
    inspect_category,
    iter_image_files,
    list_defect_examples,
    list_mask_examples,
    optional_dependency_status,
    resolve_dataset_root,
    resolve_mask_path,
)

__all__ = [
    "GOOD",
    "IMAGE_EXTENSIONS",
    "OPTIONAL_PACKAGES",
    "CategoryLayout",
    "resolve_dataset_root",
    "discover_categories",
    "inspect_category",
    "iter_image_files",
    "resolve_mask_path",
    "count_category",
    "count_all_categories",
    "build_manifest",
    "list_defect_examples",
    "list_mask_examples",
    "optional_dependency_status",
]
